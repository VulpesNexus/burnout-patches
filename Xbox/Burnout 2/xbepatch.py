"""xbepatch: apply, revert, and verify selected byte patches ("toggles") on an Xbox default.xbe.

    python -B xbepatch.py list   INPUT.xbe
    python -B xbepatch.py apply  INPUT.xbe --out OUTPUT.xbe (--enable "Group\\Name" ... | --all-high)
    python -B xbepatch.py revert PATCHED.xbe --out RESTORED.xbe
    python -B xbepatch.py verify FILE.xbe

Toggles come from a JSON data file (default: toggles.json beside this script). Each toggle is a list
of {va, old, new} byte strings at virtual addresses, mapped to file offsets through the XBE section
headers of the file being patched. apply refuses when any original byte differs, when two selected
toggles touch the same bytes, and when the output would overwrite the input. It writes a sidecar
OUTPUT.xbe.xbepatch.json recording what it changed, so revert and verify work from the output alone.

Not handled: the XBE header's RSA signature and the per-section SHA-1 digests are left as they were
(see README). Standard library only.
"""
import argparse
import datetime
import hashlib
import json
import os
import struct
import sys
import tempfile
from pathlib import Path

TOOL = 'xbepatch'
SCHEMA = 1
SIDECAR_SUFFIX = '.xbepatch.json'
DEFAULT_DATA = Path(__file__).resolve().with_name('toggles.json')


class XbeError(Exception):
    """A refusal or a malformed input; the message says which."""


# ---------------------------------------------------------------------------------------------
# XBE reader


class Xbe:
    """Minimal XBE image header and section table reader (read-only)."""

    def __init__(self, data):
        self.data = bytes(data)
        d = self.data
        if len(d) < 0x178 or d[:4] != b'XBEH':
            raise XbeError('not an XBE image (no XBEH magic)')
        self.base, = struct.unpack_from('<I', d, 0x104)
        n, = struct.unpack_from('<I', d, 0x11C)
        sh, = struct.unpack_from('<I', d, 0x120)
        if n == 0 or n > 256:
            raise XbeError('implausible section count %d' % n)
        sho = sh - self.base
        if sho < 0 or sho + 0x38 * n > len(d):
            raise XbeError('section headers lie outside the file')
        self.sections = []
        for i in range(n):
            fl, va, vs, ra, rs, na = struct.unpack_from('<6I', d, sho + 0x38 * i)
            no = na - self.base
            name = '?'
            if 0 <= no < len(d):
                end = d.find(b'\0', no, min(len(d), no + 64))
                if end > no:
                    name = d[no:end].decode('latin-1')
            if ra + rs > len(d):
                raise XbeError('section %s raw data runs past the end of the file' % name)
            self.sections.append({'name': name, 'va': va, 'vsize': vs, 'raw': ra, 'rsize': rs, 'flags': fl})

    def section_of(self, va):
        for s in self.sections:
            if s['va'] <= va < s['va'] + max(s['vsize'], s['rsize']):
                return s
        return None

    def va2off(self, va, n=1):
        """File offset of n bytes at va; the whole range must lie in one section's raw data."""
        s = self.section_of(va)
        if s is None:
            raise XbeError('virtual address 0x%08X is in no section' % va)
        if va + n > s['va'] + s['rsize']:
            raise XbeError('0x%08X+%d runs past the file-backed part of section %s (raw size 0x%X)' % (va, n, s['name'], s['rsize']))
        return s['raw'] + (va - s['va'])

    def off2va(self, off):
        for s in self.sections:
            if s['raw'] <= off < s['raw'] + s['rsize']:
                return s['va'] + off - s['raw']
        return None

    def read(self, va, n):
        o = self.va2off(va, n)
        return self.data[o:o + n]

    def stale_digests(self):
        """Names of sections whose header digest is not SHA-1(LE32 raw size + raw data).

        That formula matches every section of the held retail PAL default.xbe; the held NTSC-U dump's
        .text digest is already stale (its media-check byte was changed without updating it)."""
        sho = struct.unpack_from('<I', self.data, 0x120)[0] - self.base
        stale = []
        for i, s in enumerate(self.sections):
            dig = self.data[sho + 0x38 * i + 0x24:sho + 0x38 * i + 0x38]
            body = self.data[s['raw']:s['raw'] + s['rsize']]
            if hashlib.sha1(struct.pack('<I', s['rsize']) + body).digest() != dig:
                stale.append(s['name'])
        return stale


# ---------------------------------------------------------------------------------------------
# data file


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def load_data(path):
    path = Path(path)
    try:
        doc = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        raise XbeError('cannot read toggle data %s: %s' % (path.name, e))
    if doc.get('schema') != SCHEMA:
        raise XbeError('toggle data %s has schema %r, expected %d' % (path.name, doc.get('schema'), SCHEMA))
    seen = set()
    for t in doc.get('toggles', []):
        for k in ('id', 'label', 'confidence', 'patches'):
            if k not in t:
                raise XbeError('toggle %r lacks %r' % (t.get('id') or t.get('label'), k))
        if t['id'] in seen or t['label'] in seen:
            raise XbeError('duplicate toggle %s' % t['id'])
        seen.update((t['id'], t['label']))
        if not t['patches']:
            raise XbeError('toggle %s has no patches' % t['id'])
        for p in t['patches']:
            p['_va'] = int(p['va'], 16)
            p['_old'] = bytes.fromhex(p['old'])
            p['_new'] = bytes.fromhex(p['new'])
            if not p['_old'] or len(p['_old']) != len(p['_new']):
                raise XbeError('toggle %s: patch at %s has old and new of different or zero length' % (t['id'], p['va']))
    return doc


def identify(doc, digest):
    for b in doc.get('builds', []):
        if b.get('sha256', '').lower() == digest:
            return b
    return None


#: Each known build's XBE certificate: (title id, game region bits). Observed 2026-11-27 in the held
#: executables: both 0x41430019; game region 0x1 (North America) in NTSC-U, 0x4 (rest of world) in PAL.
#: Their code and data sections differ only at 0x000E60B1, which only the disc-check toggle (X13, 2026-12-01, flagged may_hold_new) touches, so the other toggle sites
#: cannot tell the two apart and the certificate names the build. A data file may carry the same as
#: "certificate": [title id, region] in a build entry.
BUILD_CERTS = {'ntscu': (0x41430019, 0x1), 'pal': (0x41430019, 0x4)}
BUILD_SHORT = {'ntscu': 'Burnout 2 retail NTSC-U', 'pal': 'Burnout 2 retail PAL'}
SITES_NOTE = ("this disc's executable differs from the reference copy outside the patched bytes; "
              'every byte the toggles change matches %s')


def short_name(b):
    return BUILD_SHORT.get(b['id'], b.get('name', b['id']))


def certificate(img):
    """(title id, game region bits) from the XBE certificate, or (None, None) when it cannot be read."""
    d = img.data
    try:
        cert = struct.unpack_from('<I', d, 0x118)[0] - img.base
        if cert < 0 or cert + 0xA4 > len(d):
            return None, None
        return struct.unpack_from('<I', d, cert + 0x8)[0], struct.unpack_from('<I', d, cert + 0xA0)[0]
    except struct.error:
        return None, None


def site_mismatches(doc, img):
    """[(toggle, detail)] for every toggle of the data file whose original bytes are not all in img."""
    bad = []
    for t in doc['toggles']:
        for p in t['patches']:
            try:
                cur = img.read(p['_va'], len(p['_old']))
            except XbeError as e:
                bad.append((t, str(e)))
                break
            if cur != p['_old'] and not (cur == p['_new'] and p.get('may_hold_new')):
                bad.append((t, 'VA 0x%08X: found %s, expected %s' % (p['_va'], cur.hex().upper(), p['old'])))
                break
    return bad


def _count(n, one, many):
    return '%d %s' % (n, one if n == 1 else many)


def identify_by_sites(doc, img):
    """The known build an executable of unknown hash is taken for: every original byte of every toggle must
    be at its site, and the certificate must name exactly one known build. Raises XbeError otherwise,
    naming the toggles whose bytes differ."""
    bad = site_mismatches(doc, img)
    if bad:
        raise XbeError('the original bytes of %s differ from the known builds\': %s' % (
            _count(len(bad), 'toggle', 'toggles'), '; '.join('"%s" (%s)' % (t['label'], why) for t, why in bad)))
    cert = certificate(img)
    hits = [b for b in doc.get('builds', [])
            if tuple(b.get('certificate') or BUILD_CERTS.get(b['id'], ())) == cert]
    if len(hits) != 1:
        raise XbeError('every toggle\'s original bytes match, but its certificate (title %s, region %s) names %s '
                       'of the known builds' % (
                           '%08X' % cert[0] if cert[0] is not None else '?', '%X' % cert[1] if cert[1] is not None else '?',
                           'none' if not hits else 'more than one'))
    return hits[0]


#: Toggles --all-high never picks, whatever their confidence: they change what
#: a save made with them holds (the unlock writes its unlocks into the
#: profile). Decided on 2026-11-16; they stay available with --enable.
BY_NAME_ONLY = ('progression.unlock-all',)

#: Also never picked by --all-high (2026-11-30, X12): toggles that change how a race is played or shown rather
#: than fix or tidy it (the game's AI driving the player's car, the AI debug overlay, Hardcore).
NOT_ALL_HIGH = BY_NAME_ONLY + ('gameplay.ai-drives', 'debug.ai-rival-overlay', 'collisions.hardcore')


def select(doc, names, all_high):
    toggles = doc['toggles']
    chosen = []
    if all_high:
        for t in toggles:
            if t['confidence'] == 'high' and not t.get('exclusive') and t['id'] not in NOT_ALL_HIGH:
                chosen.append(t)
    for n in names or []:
        hit = find_toggle(toggles, n)
        if hit not in chosen:
            chosen.append(hit)
    return chosen


def find_toggle(toggles, text):
    """The one toggle a name means: its label or id, else its name without the
    group, else the only toggle whose label contains the text. Case does not
    matter. A text that fits several toggles is refused with their names, so
    a short name never picks one silently (asked for on 2026-11-16, for
    less typing)."""
    key = text.strip().lower()
    for rule in (lambda t: key in (t['label'].lower(), t['id'].lower()),
                 lambda t: key == t['name'].lower(),
                 lambda t: t['name'].lower().startswith(key),
                 lambda t: key in t['label'].lower()):
        hit = [t for t in toggles if rule(t)]
        if len(hit) == 1:
            return hit[0]
        if len(hit) > 1:
            raise XbeError('%r fits %d toggles; say which: %s' % (text, len(hit), '; '.join('"%s"' % t['label'] for t in hit)))
    raise XbeError('no toggle named %r; run "list" for the names' % text)


def placed(img, toggles):
    """(offset, length, toggle, patch) for every patch, mapped through img's section table."""
    out = []
    for t in toggles:
        for p in t['patches']:
            try:
                off = img.va2off(p['_va'], len(p['_old']))
            except XbeError as e:
                raise XbeError('toggle "%s": %s' % (t['label'], e))
            out.append((off, len(p['_old']), t, p))
    return out


def check_overlaps(items):
    items = sorted(items, key=lambda x: x[0])
    for a, b in zip(items, items[1:]):
        if b[0] < a[0] + a[1]:
            if a[2] is b[2]:
                raise XbeError('toggle "%s" patches overlapping bytes at 0x%X' % (a[2]['label'], b[0]))
            raise XbeError('toggles "%s" and "%s" both patch file offset 0x%X; enable only one' % (a[2]['label'], b[2]['label'], b[0]))


def state_of(img, t):
    """'original', 'applied', or 'mismatch' for one toggle in img."""
    states = set()
    for p in t['patches']:
        try:
            cur = img.read(p['_va'], len(p['_old']))
        except XbeError:
            return 'mismatch'
        states.add('original' if cur == p['_old'] else 'applied' if cur == p['_new'] else 'mismatch')
    if len(states) == 1:
        return states.pop()
    return 'mismatch' if 'mismatch' in states else 'mixed'


# ---------------------------------------------------------------------------------------------
# output safety


def same_file(a, b):
    a, b = Path(a), Path(b)
    try:
        if a.exists() and b.exists():
            return os.path.samefile(a, b)
    except OSError:
        pass
    return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b))


def check_out(src, out, force):
    if out is None:
        raise XbeError('--out is required: this tool never writes over its input')
    if same_file(src, out):
        raise XbeError('refusing to overwrite the input file; choose another --out')
    side = Path(str(out) + SIDECAR_SUFFIX)
    if same_file(src, side):
        raise XbeError('refusing: the sidecar of --out would overwrite the input file')
    if not force and (Path(out).exists() or side.exists()):
        raise XbeError('%s or its sidecar already exists; pass --force to replace them' % Path(out).name)


def write_atomic(path, data):
    path = Path(path)
    fd, tmp = tempfile.mkstemp(prefix='.' + path.name + '.', dir=str(path.parent or '.'))
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


# ---------------------------------------------------------------------------------------------
# commands


def cmd_list(a, doc):
    data = Path(a.input).read_bytes()
    img = Xbe(data)
    d = sha256(data)
    b = identify(doc, d)
    print('input: %s' % Path(a.input).name)
    print('sha256: %s' % d)
    if b:
        print('build: %s' % b['name'])
    else:
        try:
            b2 = identify_by_sites(doc, img)
            print('build: %s, by its toggle sites (the hash is not the reference copy\'s)' % short_name(b2))
        except XbeError as e:
            print('build: UNKNOWN (%s)' % e)
    stale = img.stale_digests()
    print('section digests not matching their data: %s' % (', '.join(stale) if stale else 'none'))
    for t in doc['toggles']:
        excl = ' [enable one]' if t.get('exclusive') else ''
        print('  %-9s %-6s %-60s %2d site%s%s' % (state_of(img, t), t['confidence'], t['label'], len(t['patches']),
                                                    '' if len(t['patches']) == 1 else 's', excl))
    return 0


def cmd_apply(a, doc):
    src = Path(a.input)
    data = src.read_bytes()
    img = Xbe(data)
    d = sha256(data)
    b = identify(doc, d)
    by = 'sha256'
    if b is None:
        try:
            b = identify_by_sites(doc, img)
            by = 'sites'
        except XbeError as e:
            if not a.allow_unknown:
                raise XbeError('input sha256 %s is not a known build, and %s. --allow-unknown patches it anyway '
                               '(the chosen toggles\' original bytes are still checked)' % (d, e))
            by = None
    chosen = select(doc, a.enable, a.all_high)
    if not chosen:
        raise XbeError('nothing selected; use --enable "Group\\Name" or --all-high')
    if a.all_high:
        skipped = [t['label'] for t in doc['toggles'] if t['confidence'] == 'high' and t.get('exclusive') and t not in chosen]
        if skipped:
            print('--all-high leaves out the enable-one toggles (pick them with --enable): %s' % '; '.join(skipped))
        named = [t['label'] for t in doc['toggles'] if t['id'] in BY_NAME_ONLY and t not in chosen]
        if named:
            print('--all-high leaves out toggles that change a save (pick them with --enable): %s' % '; '.join(named))
    items = placed(img, chosen)
    check_overlaps(items)
    already = []   # (2026-12-01, X13) sites flagged may_hold_new that already hold the new bytes: left as found
    for off, n, t, p in list(items):
        cur = data[off:off + n]
        if cur == p['_new'] and cur != p['_old'] and p.get('may_hold_new'):
            already.append((off, n, t, p))
            items.remove((off, n, t, p))
            continue
        if cur != p['_old']:
            what = 'already patched by this toggle' if cur == p['_new'] else 'unexpected bytes'
            raise XbeError('toggle "%s": %s at VA 0x%08X (file 0x%X): found %s, expected %s' % (
                t['label'], what, p['_va'], off, cur.hex().upper(), p['old']))
    check_out(src, a.out, a.force)
    buf = bytearray(data)
    for off, n, t, p in items:
        buf[off:off + n] = p['_new']
    out = bytes(buf)
    rec = {
        'tool': TOOL, 'schema': SCHEMA,
        'created': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'data_sha256': sha256(Path(a.data).read_bytes()),
        'input': {'name': src.name, 'sha256': d, 'build': b['id'] if b else None, 'build_by': by},
        'output': {'name': Path(a.out).name, 'sha256': sha256(out)},
        'toggles': [{'id': t['id'], 'label': t['label'], 'confidence': t['confidence'],
                     'patches': [{'va': '0x%08X' % p['_va'], 'offset': '0x%X' % off, 'old': p['old'], 'new': p['new']}
                                 for off, n, t2, p in items if t2 is t]} |
                    ({'already_set': [{'va': '0x%08X' % p['_va'], 'offset': '0x%X' % off, 'bytes': p['new']}
                                      for off, n, t2, p in already if t2 is t]} if any(t2 is t for _o, _n, t2, _p in already) else {})
                    for t in chosen],
        'not_updated': 'XBE header signature and section digests were left as they were',
    }
    write_atomic(a.out, out)
    write_atomic(str(a.out) + SIDECAR_SUFFIX, (json.dumps(rec, indent=1) + '\n').encode('utf-8'))
    print('input  %s (%s)' % (src.name, b['id'] if b else 'unknown build'))
    if by == 'sites':
        print('note: ' + SITES_NOTE % short_name(b))
    for t in chosen:
        k = sum(1 for _o, _n, t2, _p in already if t2 is t)
        print('  applied [%s] %s (%d site%s)%s' % (t['confidence'], t['label'], len(t['patches']), '' if len(t['patches']) == 1 else 's',
                                                    ', %d already set, left as found' % k if k else ''))
    print('output %s sha256 %s' % (Path(a.out).name, rec['output']['sha256']))
    print('sidecar %s' % (Path(a.out).name + SIDECAR_SUFFIX))
    stale = Xbe(out).stale_digests()
    print('note: the XBE signature and section digests were not updated (see README); stale digests now: %s' % (', '.join(stale) or 'none'))
    return 0


def load_sidecar(path):
    side = Path(str(path) + SIDECAR_SUFFIX)
    if not side.exists():
        return None
    try:
        rec = json.loads(side.read_text(encoding='utf-8'))
    except ValueError as e:
        raise XbeError('sidecar %s is not valid JSON: %s' % (side.name, e))
    if rec.get('tool') != TOOL or rec.get('schema') != SCHEMA:
        raise XbeError('sidecar %s was not written by this tool version' % side.name)
    return rec


def sidecar_patches(rec):
    for t in rec['toggles']:
        for p in t['patches']:
            yield t, int(p['offset'], 16), bytes.fromhex(p['old']), bytes.fromhex(p['new'])


def cmd_revert(a, doc):
    src = Path(a.input)
    rec = load_sidecar(src)
    if rec is None:
        raise XbeError('no sidecar %s beside the input; revert works only on files written by apply' % (src.name + SIDECAR_SUFFIX))
    data = src.read_bytes()
    if sha256(data) != rec['output']['sha256'] and not a.force:
        raise XbeError('%s no longer matches its sidecar (sha256 differs); pass --force to revert the recorded sites anyway' % src.name)
    buf = bytearray(data)
    for t, off, old, new in sidecar_patches(rec):
        if bytes(buf[off:off + len(new)]) != new:
            raise XbeError('toggle "%s": bytes at file 0x%X are not the ones apply wrote' % (t['label'], off))
        buf[off:off + len(old)] = old
    out = bytes(buf)
    if sha256(out) != rec['input']['sha256']:
        raise XbeError('reverting does not reproduce the recorded input (sha256 differs); nothing written')
    if a.out is None:
        raise XbeError('--out is required')
    if same_file(src, a.out):
        raise XbeError('refusing to overwrite the patched file; choose another --out')
    if Path(a.out).exists() and not a.force:
        raise XbeError('%s already exists; pass --force to replace it' % Path(a.out).name)
    write_atomic(a.out, out)
    print('restored %s sha256 %s (matches the recorded input %s)' % (Path(a.out).name, sha256(out), rec['input']['name']))
    return 0


def cmd_verify(a, doc):
    src = Path(a.input)
    data = src.read_bytes()
    img = Xbe(data)
    d = sha256(data)
    rec = load_sidecar(src)
    if rec is not None:
        ok = True
        print('sidecar: %s' % (src.name + SIDECAR_SUFFIX))
        if d != rec['output']['sha256']:
            print('  FAIL sha256 %s differs from the recorded output %s' % (d, rec['output']['sha256']))
            ok = False
        for t in rec['toggles']:
            good = all(data[off:off + len(new)] == new for t2, off, old, new in sidecar_patches({'toggles': [t]}))
            good &= all(data[int(s['offset'], 16):int(s['offset'], 16) + len(bytes.fromhex(s['bytes']))] == bytes.fromhex(s['bytes'])
                        for s in t.get('already_set', []))
            print('  %s %s' % ('ok  ' if good else 'FAIL', t['label']))
            ok &= good
        print('input was %s (%s), sha256 %s' % (rec['input']['name'], rec['input']['build'] or 'unknown build', rec['input']['sha256']))
        print('verify: %s' % ('OK' if ok else 'FAILED'))
        return 0 if ok else 1
    b = identify(doc, d)
    print('input: %s' % src.name)
    if b is None:
        try:
            b = identify_by_sites(doc, img)
            print('build: %s, by its toggle sites (the hash is not the reference copy\'s)' % short_name(b))
        except XbeError:
            print('build: UNKNOWN')
    else:
        print('build: %s' % b['name'])
    toggles = select(doc, a.enable, False) if a.enable else doc['toggles']
    bad = 0
    for t in toggles:
        s = state_of(img, t)
        bad += s in ('mismatch', 'mixed')
        print('  %-9s %s' % (s, t['label']))
    print('verify: %s' % ('OK' if b and not bad else 'FAILED'))
    return 0 if b and not bad else 1


def build_parser():
    ap = argparse.ArgumentParser(prog='xbepatch.py', description='Apply, revert, and verify toggles on an Xbox default.xbe.')
    ap.add_argument('command', choices=['list', 'apply', 'revert', 'verify'])
    ap.add_argument('input', help='the XBE to read (never written)')
    ap.add_argument('--out', help='output file for apply and revert (must differ from the input)')
    ap.add_argument('--enable', action='extend', nargs='+', metavar='"Name"',
                    help='one or more toggles: the label ("Group\\Name"), the id, the name alone, or any part of the label that fits one toggle only')
    ap.add_argument('--all-high', action='store_true', help='every high-confidence toggle outside the enable-one groups, except those that change a save')
    ap.add_argument('--data', default=str(DEFAULT_DATA), help='toggle data file (default: toggles.json beside this script)')
    ap.add_argument('--force', action='store_true', help='replace an existing --out and sidecar (never the input)')
    ap.add_argument('--allow-unknown', action='store_true',
                    help='patch an input that neither its hash nor its toggle sites and certificate identify as a '
                         'known build (the chosen toggles\' original bytes are still checked)')
    return ap


def main(argv=None):
    a = build_parser().parse_args(argv)
    try:
        doc = load_data(a.data)
        return {'list': cmd_list, 'apply': cmd_apply, 'revert': cmd_revert, 'verify': cmd_verify}[a.command](a, doc)
    except XbeError as e:
        print('refused: %s' % e)
        return 2
    except OSError as e:
        print('error: %s' % e)
        return 2


if __name__ == '__main__':
    sys.exit(main())

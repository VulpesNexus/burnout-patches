"""List or remove Burnout 2 profile saves on an xemu hard-disk image (.qcow2), working on a copy.

    python -B clear_profiles.py list HDD.qcow2 [--xemu-toml xemu.toml (--disc GAME.iso | --xbe default.xbe)]
    python -B clear_profiles.py clear HDD.qcow2 --out HDD-cleared.qcow2 [--folder 57BD267AFF59 ...]
    python -B clear_profiles.py clear HDD.qcow2 --in-place [--backup HDD-backup.qcow2] [--folder ...]

The game refuses to overwrite a profile slot it reads as "unusable", and the dashboard of xemu's pre-built
hard-disk image cannot delete saves, so this removes them from the outside. *list* reads the image and shows
each save folder of Burnout 2 (title 41430019) with what the game's own load checks would make of its
profile (complete, or cut short). With --xemu-toml and the game's disc or executable it also checks each
complete profile's signature, which binds a profile to one console: the keys come from the boot ROM, BIOS,
and EEPROM that xemu's settings name, and from the disc's certificate, are only held in memory, and are
never shown or written (see console_keys). A complete profile whose console signature does not match is shown as
unusable; when the keys cannot be read, the verdict says why and the signature is left unchecked. *clear* copies the image to --out
and, in the copy only, marks the chosen save folders deleted (all of them unless --folder names some), the
same mark FATX itself uses. The original image is never written. Then point xemu's hard-disk path at the
copy (Settings, System) with xemu closed, or replace the original with it once you have kept a backup.

*clear --in-place* edits the image itself instead, with xemu closed: it first copies the whole image to
--backup (default: NAME.backup-DATE-TIME.qcow2 beside it), checks that the backup reads back with the same
save folders, and only then marks the chosen folders deleted in the image. If the image does not read back
without them, the marks are undone.

What it does not do: free the folders' clusters (a few hundred kilobytes stay allocated), or touch anything
outside Burnout 2's save folder. If the image holds an xemu snapshot, that snapshot shares the edited cluster
and sees the folders as deleted too; load no snapshot taken before the cleanup. Needs Python 3, no packages.
"""
import argparse
import datetime
import hashlib
import hmac
import os
import shutil
import struct
import sys
from pathlib import Path

TITLE = '41430019'                 # Burnout 2: Point of Impact (AC-025)
E_PART = (0xABE80000, 0x1312D6000)   # Xbox hard disk partition 1 (E:), offset and size

# The profile record's signature (decoded from the retail NTSC-U default.xbe, 2026-11-30): the load check
# 0x000D6420 calls XCalculateSignatureBegin(1) (0x000E1A84: flag 1, non-roamable), updates it with the first
# 0x7AB8 bytes of the record (0x000D6436), ends it (0x000E1A27) and compares the 20 bytes with record + 0x7AB8.
# XCalculateSignatureBeginEx (0x000E1990) keys an HMAC-SHA1 (0x000E1842/0x000E18A9: 64-byte pads 0x36, 0x5C)
# with the kernel's XboxSignatureKey for the certificate's own title id (an alternate title id would use
# XboxAlternateSignatureKeys); the non-roamable end (0x000E191B) takes an HMAC-SHA1 of that digest under the
# kernel's XboxHDKey. Observed 2026-11-16: three profiles' signatures matched this form with keys read from
# the guest (harness README, "Results, November 16").
SIGNED_LEN = 0x7AB8
SIGNATURE_AT = 0x7AB8


class KeysUnavailable(Exception):
    """The console's signing keys cannot be read from the given files; the message says why, for a verdict."""


class Unchecked:
    """No signature check: `reason` says why (shown in each complete profile's verdict)."""

    def __init__(self, reason):
        self.reason = reason


class Signing:
    """One console's profile signature for one title, keys held in memory only (repr never shows them)."""

    def __init__(self, hd_key, title_key):
        self._hd = bytes(hd_key)
        self._title = bytes(title_key)

    def __repr__(self):
        return 'Signing(<keys not shown>)'

    def roaming_signature(self, signed):
        """Xbox flag-0 signature: title key only, portable between consoles."""
        return hmac.new(self._title, signed, hashlib.sha1).digest()

    def signature(self, signed):
        inner = self.roaming_signature(signed)
        return hmac.new(self._hd, inner, hashlib.sha1).digest()

    def verify(self, data):
        return hmac.compare_digest(self.signature(data[:SIGNED_LEN]), data[SIGNATURE_AT:SIGNATURE_AT + 20])


def _rc4(key, data):
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s[i] + key[i % len(key)]) & 255
        s[i], s[j] = s[j], s[i]
    i = j = 0
    out = bytearray(len(data))
    for n, b in enumerate(data):
        i = (i + 1) & 255
        j = (j + s[i]) & 255
        s[i], s[j] = s[j], s[i]
        out[n] = b ^ s[(s[i] + s[j]) & 255]
    return bytes(out)


# The second-stage boot loader (2BL) of an MCPX 1.0 BIOS (background, the Xbox boot process as documented by
# the homebrew community; checked on the local media 2026-11-30, observed): RC4 under the 16 bytes at 0x1A5 of
# the 512-byte boot ROM, over the 0x6000 bytes that start 0x6200 below the top of the flash image, with the
# dword 0x7854794A at 0x5FE4 of the result. The 2BL runs at 0x400000 and hands the kernel a pointer to a key
# block: on the local BIOS, `push 0x40006C` before its jump into the kernel (decoded), and the 16 bytes there
# are the EEPROM key (observed: the only window of that 2BL under which the EEPROM's own HMAC checks). The
# next 16 bytes of that block are taken as the kernel's certificate key (inferred: the kernel takes its two
# boot keys, EEPROM and certificate, from that block; not yet checked against a profile signed here).
MCPX_KEY_AT = 0x1A5
BL_FROM_TOP, BL_SIZE, BL_MAGIC_AT, BL_MAGIC, BL_BASE = 0x6200, 0x6000, 0x5FE4, 0x7854794A, 0x400000


def boot_loader(mcpx, flash):
    """The decrypted 2BL of an MCPX 1.0 BIOS, or KeysUnavailable."""
    if len(mcpx) != 512:
        raise KeysUnavailable('the boot ROM is not a 512-byte MCPX image')
    if len(flash) < 0x40000:
        raise KeysUnavailable('the BIOS image is shorter than 256 KB')
    top = len(flash)
    bl = _rc4(mcpx[MCPX_KEY_AT:MCPX_KEY_AT + 16], flash[top - BL_FROM_TOP:top - BL_FROM_TOP + BL_SIZE])
    if struct.unpack_from('<I', bl, BL_MAGIC_AT)[0] != BL_MAGIC:
        raise KeysUnavailable("the BIOS's boot loader does not open with this boot ROM (only the MCPX 1.0 route "
                              'is known here)')
    return bl


def eeprom_hd_key(eeprom, eeprom_key):
    """The hard-disk key of an EEPROM image under `eeprom_key`, or None when its security section does not
    check (background, the kernel's EEPROM decoding: RC4 under HMAC-SHA1(key, bytes 0..0x13) over bytes
    0x14..0x2F, which must give back that HMAC; then 8 bytes of confounder, the 16-byte hard-disk key, and the
    game region)."""
    stored = eeprom[:20]
    plain = _rc4(hmac.new(eeprom_key, stored, hashlib.sha1).digest(), eeprom[0x14:0x30])
    if not hmac.compare_digest(hmac.new(eeprom_key, plain, hashlib.sha1).digest(), stored):
        return None
    return plain[8:24]


def console_keys(mcpx, flash, eeprom):
    """(hard-disk key, certificate key) of the console xemu is set up as, from its boot ROM, BIOS, and EEPROM
    images; KeysUnavailable with the reason otherwise. Nothing is written or shown."""
    if len(eeprom) != 256:
        raise KeysUnavailable('the EEPROM image is not 256 bytes')
    bl = boot_loader(mcpx, flash)
    found = {}
    for i in range(len(bl) - 4):
        if bl[i] != 0x68:                                    # push imm32
            continue
        o = struct.unpack_from('<I', bl, i + 1)[0] - BL_BASE
        if 0 <= o <= len(bl) - 32 and o not in found:
            hd = eeprom_hd_key(eeprom, bl[o:o + 16])
            if hd is not None:
                found[o] = hd
    if not found:
        raise KeysUnavailable('the EEPROM does not open with the keys of this BIOS (it was made for another '
                              'BIOS or console)')
    if len(found) > 1:
        raise KeysUnavailable("this BIOS's boot loader holds more than one key that opens the EEPROM")
    (o, hd), = found.items()
    return hd, bl[o + 16:o + 32]


def title_signature_key(cert_key, xbe, title_id=int(TITLE, 16)):
    """The kernel's XboxSignatureKey for the executable `xbe` (background: the kernel's HMAC-SHA1 of the
    certificate's signature key, at certificate + 0xC0, under its certificate key, first 16 bytes)."""
    try:
        base, cert = struct.unpack_from('<I', xbe, 0x104)[0], struct.unpack_from('<I', xbe, 0x118)[0]
        c = cert - base
        size, tid = struct.unpack_from('<I', xbe, c)[0], struct.unpack_from('<I', xbe, c + 8)[0]
    except struct.error:
        raise KeysUnavailable("the game's executable has no readable certificate")
    if xbe[:4] != b'XBEH' or c < 0 or size < 0xD0 or c + 0xD0 > len(xbe):
        raise KeysUnavailable("the game's executable has no readable certificate")
    if title_id is not None and tid != title_id:
        raise KeysUnavailable("the disc's executable is title %08X, not this game's" % tid)
    return hmac.new(cert_key, xbe[c + 0xC0:c + 0xD0], hashlib.sha1).digest()[:16]


def console_signing(mcpx, flash, eeprom, xbe, title_id=int(TITLE, 16)):
    """Signing for the console of these boot ROM, BIOS, and EEPROM images and the game of `xbe`, or
    KeysUnavailable."""
    hd, cert = console_keys(mcpx, flash, eeprom)
    return Signing(hd, title_signature_key(cert, xbe, title_id))


def _toml_media(toml):
    """{bootrom_path, flashrom_path, eeprom_path: Path or None} from xemu.toml (relative to its folder)."""
    out = dict.fromkeys(('bootrom_path', 'flashrom_path', 'eeprom_path'))
    for line in Path(toml).read_text(encoding='utf-8').splitlines():
        key, eq, v = line.strip().partition('=')
        key, v = key.strip(), v.strip()
        if eq and key in out and len(v) >= 2 and v[0] == v[-1] and v[0] in '\'"':
            p = Path(v[1:-1])
            out[key] = p if p.is_absolute() else Path(toml).parent / p
    return out


def signing_from_files(bootrom, flashrom, eeprom, xbe, title_id=int(TITLE, 16)):
    """Signing, or Unchecked(why) when a file is missing or the keys cannot be read from them."""
    for p, what in ((bootrom, 'boot ROM'), (flashrom, 'BIOS'), (eeprom, 'EEPROM')):
        if p is None:
            return Unchecked("xemu's settings name no %s" % what)
    try:
        data = [Path(p).read_bytes() for p in (bootrom, flashrom, eeprom)]
    except OSError:
        return Unchecked("the boot ROM, BIOS, or EEPROM named in xemu's settings cannot be read")
    try:
        return console_signing(data[0], data[1], data[2], xbe, title_id)
    except KeysUnavailable as e:
        return Unchecked(str(e))


class Qcow2:
    """qcow2 version 2 or 3, no backing file, no compression, no encryption: read, and write in place
    into clusters already allocated."""

    def __init__(self, path, write=False):
        self.f = open(path, 'r+b' if write else 'rb')
        h = self.f.read(72)
        magic, ver, bfo, _bfs, cbits, _size, crypt, l1n, l1o = struct.unpack('>4sIQIIQIIQ', h[:48])
        if magic != b'QFI\xfb':
            raise SystemExit('not a qcow2 image')
        if bfo or crypt:
            raise SystemExit('images with a backing file or encryption are not supported')
        self.cs = 1 << cbits
        self.f.seek(l1o)
        self.l1 = struct.unpack('>%dQ' % l1n, self.f.read(8 * l1n))
        self.l2n = self.cs // 8
        self._l2 = {}

    def host(self, off):
        """Host file offset of guest byte `off`, or None when that cluster reads as zeros."""
        idx, inner = divmod(off, self.cs)
        l1i, l2i = divmod(idx, self.l2n)
        if l1i >= len(self.l1):
            return None
        l2o = self.l1[l1i] & 0x00FFFFFFFFFFFE00
        if not l2o:
            return None
        if l2o not in self._l2:
            self.f.seek(l2o)
            self._l2[l2o] = struct.unpack('>%dQ' % self.l2n, self.f.read(self.cs))
        e = self._l2[l2o][l2i]
        if e & (1 << 62):
            raise SystemExit('compressed clusters are not supported')
        c = e & 0x00FFFFFFFFFFFE00
        return c + inner if c else None

    def read(self, off, n):
        out = bytearray()
        while n:
            take = min(n, self.cs - off % self.cs)
            h = self.host(off)
            if h is None:
                out += bytes(take)
            else:
                self.f.seek(h)
                out += self.f.read(take)
            off += take
            n -= take
        return bytes(out)

    def write_byte(self, off, value):
        h = self.host(off)
        if h is None:
            raise SystemExit('refused: the byte to change lies in an unallocated cluster')
        self.f.seek(h)
        self.f.write(bytes([value]))

    def flush(self):
        self.f.flush()
        os.fsync(self.f.fileno())


class Fatx:
    def __init__(self, disk):
        self.d = disk
        self.base, size = E_PART
        sb = disk.read(self.base, 4096)
        if sb[:4] != b'FATX':
            raise SystemExit('no FATX file system on the data partition (E:)')
        self.cs = struct.unpack_from('<I', sb, 8)[0] * 512
        n = size // self.cs
        self.fat32 = n >= 0xFFF0
        esz = 4 if self.fat32 else 2
        self.fatoff = self.base + 0x1000
        self.dataoff = self.fatoff + (((n + 1) * esz + 4095) & ~4095)
        self.esz = esz

    def next(self, c):
        b = self.d.read(self.fatoff + c * self.esz, self.esz)
        return struct.unpack('<I' if self.fat32 else '<H', b)[0]

    def chain(self, c):
        end = 0xFFFFFFF0 if self.fat32 else 0xFFF0
        out = []
        while 0 < c < end and len(out) < 4096:
            out.append(c)
            c = self.next(c)
        return out

    def coff(self, c):
        return self.dataoff + (c - 1) * self.cs

    def entries(self, first):
        """[(guest offset of the entry, entry dict)] of a directory, live entries only."""
        out = []
        for c in self.chain(first):
            data = self.d.read(self.coff(c), self.cs)
            for i in range(0, self.cs, 64):
                nl = data[i]
                if nl in (0x00, 0xFF):
                    return out
                if nl == 0xE5:
                    continue
                attr = data[i + 1]
                name = data[i + 2:i + 2 + nl].decode('latin-1')
                first_c, size = struct.unpack_from('<II', data, i + 44)
                out.append((self.coff(c) + i, {'name': name, 'dir': bool(attr & 0x10), 'first': first_c, 'size': size}))
        return out

    def find(self, path):
        first = 1
        for part in path.split('/'):
            hit = [e for _, e in self.entries(first) if e['name'].lower() == part.lower()]
            if not hit:
                return None
            first = hit[0]['first']
        return first

    def read_file(self, e):
        return b''.join(self.d.read(self.coff(c), self.cs) for c in self.chain(e['first']))[:e['size']]


FOREIGN = "unusable: console signature mismatch (signed on another console, or under a different BIOS or EEPROM than xemu is set up with, or the signature is damaged)"


def judge(data, signing=None):
    """What Burnout 2's load checks (0x000D6420) make of a profile file. The signature is checked when
    `signing` is a Signing; with Unchecked, the verdict of a complete profile says why it was not; with None,
    it is not mentioned beyond "the signature decides"."""
    if len(data) < 0x7ACC:
        return 'cut short (%d bytes): unusable' % len(data)
    words = struct.unpack_from('<%dI' % 0x1EAD, data, 0)
    x = 0
    for w in words:
        x ^= w
    version, stored = struct.unpack_from('<II', data, 0x7AB0)
    if version == 0 and stored == 0 and not any(data[0x7AB8:0x7ACC]):
        last = max((i for i, b in enumerate(data) if b), default=-1)
        return 'unusable: written only up to byte 0x%X, the rest is zero (an interrupted save)' % (last + 1)
    if x != stored or version != 1:
        return 'unusable: checksum or version wrong'
    if isinstance(signing, Signing):
        if signing.verify(data):
            return 'complete (checksum, version, and signature right)'
        return FOREIGN
    if isinstance(signing, Unchecked):
        return 'complete (checksum and version right; the signature was not checked: %s)' % signing.reason
    return 'complete (checksum and version right; the signature decides)'


def saves(fs, signing=None):
    root = fs.find('UDATA/' + TITLE)
    if root is None:
        return None, []
    out = []
    for off, e in fs.entries(root):
        if not e['dir']:
            continue
        files = [f for _, f in fs.entries(e['first'])]
        prof = [f for f in files if f['name'].lower().startswith('profile')]
        verdict = judge(fs.read_file(prof[0]), signing) if prof else 'no profile file in the folder: unusable'
        out.append((off, e, [f['name'] for f in files], verdict))
    return root, out


def read_saves(path, signing=None):
    """The save folders of Burnout 2 on the image at `path`: [(entry offset, entry, file names, verdict)];
    `signing` as for judge()."""
    q = Qcow2(path)
    try:
        return saves(Fatx(q), signing)[1]
    finally:
        q.f.close()


def default_backup(image, now=None):
    """NAME.backup-YYYY-MM-DD-HHMMSS.EXT beside the image."""
    image = Path(image)
    stamp = (now or datetime.datetime.now()).strftime('%Y-%m-%d-%H%M%S')
    return image.with_name('%s.backup-%s%s' % (image.stem, stamp, image.suffix))


def _count(n, one, many):
    return '%d %s' % (n, one if n == 1 else many)


def _file_hash(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(4 << 20), b''):
            h.update(block)
    return h.digest()


def clear_in_place(image, folders=(), backup=None, copy=None, say=print, *,
                   reader=None, game_name='Burnout 2'):
    """Delete selected title folders after a byte-verified whole-image backup.

    A title-specific reader returns the same raw rows as read_saves. With no reader,
    the existing B2 API and CLI retain their scope. Any write/readback failure undoes
    every attempted directory mark; a rollback failure names the retained backup.
    """
    image = Path(image)
    reader = reader or read_saves
    found = reader(image)
    names = [e['name'] for _o, e, _f, _v in found]
    if len(names) != len(set(names)):
        raise SystemExit('duplicate save folder names; nothing written')
    missing = sorted(set(folders) - set(names))
    if missing:
        raise SystemExit('no such save folder: %s' % ', '.join(missing))
    chosen = [f for f in found if not folders or f[1]['name'] in folders]
    if not chosen:
        raise SystemExit('no %s save folder on this image; nothing written' % game_name)
    backup = Path(backup) if backup else default_backup(image)
    if backup.exists() or backup.resolve() == image.resolve():
        raise SystemExit('refused: %s exists; name a new file for the backup' % backup.name)
    part = backup.with_name(backup.name + '.part')
    if part.exists():
        raise SystemExit('refused: unfinished backup %s already exists' % part.name)
    before_hash = _file_hash(image)
    try:
        (copy or shutil.copyfile)(str(image), str(part))
        if part.stat().st_size != image.stat().st_size or _file_hash(part) != before_hash:
            raise SystemExit('the backup copy is incomplete or differs; nothing written')
        if _file_hash(image) != before_hash or reader(image) != found:
            raise SystemExit('the image changed during backup; nothing written')
        if reader(part) != found:
            raise SystemExit('the backup copy does not read back like the image; nothing written')
    except BaseException:
        try:
            part.unlink()
        except OSError:
            pass
        raise
    part.replace(backup)
    say('backup kept: %s' % backup.name)
    disk = Qcow2(image, write=True)
    undo = []
    chosen_names = {e['name'] for _o, e, _f, _v in chosen}
    expected = [row for row in found if row[1]['name'] not in chosen_names]
    try:
        try:
            for off, e, _files, _v in chosen:
                old = disk.read(off, 1)[0]
                if old != len(e['name']):
                    raise RuntimeError('save directory changed before deletion')
                undo.append((off, old))
                disk.write_byte(off, 0xE5)
            disk.flush()
            remaining = reader(image)
            if remaining != expected:
                raise SystemExit('the image did not read back with exactly the remaining folders')
        except BaseException as error:
            try:
                for off, old in reversed(undo):
                    disk.write_byte(off, old)
                disk.flush()
                if _file_hash(image) != before_hash:
                    raise OSError('image differs after restoring directory marks')
            except BaseException as rollback_error:
                raise SystemExit('deletion failed and rollback could not be verified; restore the backup %s: %s'
                                 % (backup, rollback_error)) from error
            raise SystemExit('%s; the marks were undone' % error) from error
    finally:
        disk.f.close()
    left = [e['name'] for _o, e, _f, _v in remaining]
    say('%s: %s removed, %s left' % (image.name, _count(len(chosen), 'save folder', 'save folders'),
                                     _count(len(left), 'save folder', 'save folders')))
    return [e['name'] for _o, e, _f, _v in chosen], backup


def _cli_signing(a):
    if not a.xemu_toml or bool(a.disc) == bool(a.xbe):
        raise SystemExit('the signature check needs --xemu-toml and one of --disc or --xbe')
    try:
        media = _toml_media(a.xemu_toml)
    except (OSError, UnicodeDecodeError) as e:
        return Unchecked("xemu's settings file cannot be read (%s)" % e)
    try:
        if a.xbe:
            xbe = Path(a.xbe).read_bytes()
        else:
            here = Path(__file__).resolve().parent
            for p in (here, here / 'harness'):          # the kit holds isotool.py beside this file
                if (p / 'isotool.py').is_file() and str(p) not in sys.path:
                    sys.path.insert(0, str(p))
            import tempfile
            import isotool
            with tempfile.TemporaryDirectory(prefix='b2cp-') as tmp:
                isotool.get(str(a.disc), str(Path(tmp) / 'default.xbe'))
                xbe = (Path(tmp) / 'default.xbe').read_bytes()
    except (OSError, SystemExit) as e:
        return Unchecked("the game's executable cannot be read (%s)" % e)
    return signing_from_files(media['bootrom_path'], media['flashrom_path'], media['eeprom_path'], xbe)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('cmd', choices=['list', 'clear'])
    ap.add_argument('image')
    ap.add_argument('--out', help='clear: the copy to write (the original is never written)')
    ap.add_argument('--in-place', action='store_true',
                    help='clear: edit the image itself, after a backup copy (xemu must be closed)')
    ap.add_argument('--backup', help='clear --in-place: the backup copy (default: NAME.backup-DATE-TIME beside it)')
    ap.add_argument('--folder', action='append', default=[], help='clear: only these save folders')
    ap.add_argument('--xemu-toml', help="xemu's settings file: its boot ROM, BIOS, and EEPROM give the console's "
                                        'signing keys (with --disc or --xbe)')
    ap.add_argument('--disc', help='the game\'s disc image (its executable\'s certificate holds the title\'s key)')
    ap.add_argument('--xbe', help='the game\'s default.xbe, instead of --disc')
    a = ap.parse_args(argv)
    src = Path(a.image)
    if a.in_place and a.out:
        raise SystemExit('--out and --in-place exclude each other')
    signing = None
    if a.xemu_toml or a.disc or a.xbe:
        signing = _cli_signing(a)
    q = Qcow2(src)
    try:
        _root, found = saves(Fatx(q), signing)
    finally:
        q.f.close()
    if not found:
        print('no Burnout 2 save folder on this image')
        return 0
    for _off, e, files, verdict in found:
        print('%s  %s  %s' % (e['name'], ', '.join(files) or '(empty)', verdict))
    if a.cmd == 'list':
        return 0
    if a.in_place:
        clear_in_place(src, a.folder, a.backup)
        return 0
    if not a.out:
        raise SystemExit('clear needs --out (a new file; the original is never written) or --in-place')
    out = Path(a.out)
    if out.exists() or out.resolve() == src.resolve():
        raise SystemExit('refused: %s exists; name a new file' % out.name)
    chosen = [f for f in found if not a.folder or f[1]['name'] in a.folder]
    missing = set(a.folder) - {f[1]['name'] for f in found}
    if missing:
        raise SystemExit('no such save folder: %s' % ', '.join(sorted(missing)))
    part = out.with_name(out.name + '.part')
    shutil.copyfile(str(src), str(part))
    disk = Qcow2(part, write=True)
    try:
        for off, e, _files, _v in chosen:
            disk.write_byte(off, 0xE5)
    finally:
        disk.f.close()
    q = Qcow2(part)
    try:
        _r, after = saves(Fatx(q))
    finally:
        q.f.close()
    left = {e['name'] for _o, e, _f, _v in after}
    if left & {e['name'] for _o, e, _f, _v in chosen}:
        raise SystemExit('the copy still shows a cleared folder; nothing kept')
    part.replace(out)
    print('wrote %s: %d save folder(s) removed, %d left' % (out.name, len(chosen), len(after)))
    return 0


if __name__ == '__main__':
    sys.exit(main())

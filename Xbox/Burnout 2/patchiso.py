"""Patch a Burnout 2 Xbox disc image in one step.

    python -B patchiso.py list
    python -B patchiso.py GAME.iso "Unlock everything" "Hide the HUD" "Top-down"
    python -B patchiso.py GAME.iso --from my-toggles.txt
    python -B patchiso.py GAME.iso --out other.iso "Rain on every track"

The original image is never written. The first run copies it to
GAME.patched.iso beside it (or to --out); later runs reuse that copy and only
rewrite default.xbe inside it, always starting again from the original's
default.xbe, so the copy holds exactly the toggles of the last run. Run it with
no toggle names to put the original default.xbe back in the copy.

A toggle is named by its label ("Group\\Name"), its id, its name alone, or any
part of its label that fits one toggle only; case does not matter. A file given
with --from holds one name per line (blank lines and lines starting with # are
skipped). Toggles of an "enable one" group, and two toggles that touch the same
bytes, are refused by name, as xbepatch.py does.
"""
import argparse
import contextlib
import io
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / 'harness'))
import isotool  # noqa: E402
import xbepatch  # noqa: E402


def names_from(path):
    out = []
    for line in Path(path).read_text(encoding='utf-8-sig').splitlines():
        line = line.strip()
        if line and not line.startswith('#'):
            out.append(line)
    return out


def patch(iso, out, names, data=None, say=print, copy=None, existing_only=False):
    """Write `names` into `out`'s default.xbe, from `iso`'s. Returns an exit code.

    `copy(src, dst)` makes the first copy of the image (default shutil.copyfile); the
    desktop app passes one that reports progress. It writes `dst`, a .part file that
    is renamed to `out` only once the copy is whole."""
    iso, out = Path(iso), Path(out)
    if not iso.is_file():
        say('refused: no such image: %s' % iso.name)
        return 2
    if out.resolve() == iso.resolve():
        say('refused: the output is the original image; it is never written')
        return 2
    data = str(data or xbepatch.DEFAULT_DATA)
    with tempfile.TemporaryDirectory(prefix='b2x-') as tmp:
        src = Path(tmp) / 'default.xbe'
        new = Path(tmp) / 'default.patched.xbe'
        isotool.get(str(iso), str(src))
        if names:
            argv = ['apply', str(src), '--out', str(new), '--data', data, '--enable'] + list(names)
            text = io.StringIO()
            with contextlib.redirect_stdout(text):
                rc = xbepatch.main(argv)
            for line in text.getvalue().splitlines():
                say(line.replace(str(src), 'default.xbe').replace(str(new), 'default.xbe (patched)'))
            if rc != 0:
                say('nothing written')
                return rc
        else:
            new = src
        if not out.exists():
            if existing_only:
                say('refused: the patched copy disappeared; nothing was restored or recreated')
                return 2
            say('copying the image to %s (once; later runs reuse it)' % out.name)
            part = out.with_name(out.name + '.part')
            try:
                (copy or shutil.copyfile)(str(iso), str(part))
            except BaseException:
                with contextlib.suppress(OSError):
                    part.unlink()
                raise
            part.replace(out)
        elif out.stat().st_size != iso.stat().st_size:
            say('refused: %s exists and is not a copy of this image (sizes differ)' % out.name)
            return 2
        digest = isotool.put(str(out), str(new))
        say('%s: default.xbe written (%s), sha256 %s' % (
            out.name, ('1 toggle' if len(names) == 1 else '%d toggles' % len(names)) if names else 'the original', digest[:16]))
        if names:
            say('boot %s in xemu with HRTF off and real-time DSP processing on (in xemu.toml, with xemu closed: '
                '[audio] hrtf = false, use_dsp = true)' % out.name)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog='patchiso.py', description=__doc__.splitlines()[0])
    ap.add_argument('iso', help='the original disc image, or the word "list" for the toggle names')
    ap.add_argument('names', nargs='*', help='toggles to enable')
    ap.add_argument('--from', dest='listfile', help='a text file with one toggle name per line')
    ap.add_argument('--out', help='the patched copy (default: NAME.patched.iso beside the original)')
    ap.add_argument('--data', help='toggle data file (default: toggles.json beside this script)')
    a = ap.parse_args(argv)
    doc = xbepatch.load_data(a.data or xbepatch.DEFAULT_DATA)
    if a.iso == 'list':
        for t in doc['toggles']:
            print('%s%s' % (t['label'], '   [enable one]' if t.get('exclusive') else ''))
        return 0
    names = list(a.names) + (names_from(a.listfile) if a.listfile else [])
    iso = Path(a.iso)
    out = Path(a.out) if a.out else iso.with_name(iso.stem + '.patched' + iso.suffix)
    try:
        return patch(iso, out, names, a.data)
    except SystemExit as e:
        print('refused: %s' % e)
        return 2


if __name__ == '__main__':
    sys.exit(main())

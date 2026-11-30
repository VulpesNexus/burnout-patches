"""default.xbe inside an XISO: locate, read, and overwrite in place (same size only).

Uses the project's XDVDFS reader (Software/srcsdk/codecs/xdvdfs.py), loaded by file path so that no
package __init__ runs.

    python -B isotool.py info ISO
    python -B isotool.py get ISO OUT
    python -B isotool.py put ISO XBE
"""
import hashlib
import importlib.util
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
# A copy of xdvdfs.py beside this file wins (the portable kit, make_kit.py);
# otherwise the project's own, five folders up.
_beside = Path(__file__).resolve().with_name('xdvdfs.py')
if _beside.is_file():
    _xdvdfs_path = _beside
else:
    REPO = Path(__file__).resolve().parents[5]
    _xdvdfs_path = REPO / 'Software' / 'srcsdk' / 'codecs' / 'xdvdfs.py'
_spec = importlib.util.spec_from_file_location('xdvdfs', _xdvdfs_path)
xdvdfs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(xdvdfs)


def locate(fh):
    base = xdvdfs.find_base(fh)
    if base is None:
        raise SystemExit('no XDVDFS volume')
    root_lba, root_size, _ = xdvdfs.read_descriptor(fh, base)
    for e in xdvdfs.read_directory(fh, base, root_lba, root_size):
        if e.name.lower() == 'default.xbe':
            return base + e.lba * xdvdfs.SECTOR, e.size
    raise SystemExit('no default.xbe in the root')


def info(iso):
    with open(iso, 'rb') as fh:
        off, size = locate(fh)
        fh.seek(off)
        return off, size, hashlib.sha256(fh.read(size)).hexdigest()


def get(iso, out):
    with open(iso, 'rb') as fh:
        off, size = locate(fh)
        fh.seek(off)
        Path(out).write_bytes(fh.read(size))


def put(iso, xbe):
    """Overwrite default.xbe in place; refuses a different size; reads back. Returns the sha256."""
    new = Path(xbe).read_bytes()
    with open(iso, 'r+b') as fh:
        off, size = locate(fh)
        if len(new) != size:
            raise SystemExit('size differs: %d vs %d; refusing' % (len(new), size))
        fh.seek(off)
        fh.write(new)
        fh.flush()
        os.fsync(fh.fileno())
        fh.seek(off)
        if fh.read(size) != new:
            raise SystemExit('read-back differs')
    return hashlib.sha256(new).hexdigest()


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'info':
        print('offset 0x%X size %d sha256 %s' % info(a[1]))
    elif a[0] == 'get':
        get(a[1], a[2])
    elif a[0] == 'put':
        print(put(a[1], a[2]))

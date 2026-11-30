"""
srcsdk.codecs.xdvdfs — the Xbox disc filesystem, read **and written**.

    xdvdfs.read_tree(fh, base)          every entry, from an image
    xdvdfs.descriptor(root_lba, ...)    the 2,048-byte volume descriptor
    xdvdfs.pack_directory(children)     one directory's binary tree

`bin.discwalk` has read XDVDFS for months; nothing has ever written one, and
`model.discbuild.XBOX.measured` has said `False` for exactly that reason --
*"what remains unmeasured is everything XDVDFS: the boot record, the directory
structure and the volume fields."* This module is that measurement, taken from
the discs themselves rather than from a specification nobody here can check.

WHAT WAS MEASURED, AND ON WHAT
------------------------------
Read out of `Burnout Revenge (Demo) (RF) (EA-129)` (a pressed XGD1) and
`Burnout 2 - Point of Impact (USA)` (a rebuilt base-0 image), 2026-08-19:

* the volume descriptor is at **partition base + 32 sectors**, carries the
  magic at offset 0 *and again* at 0x7EC, a little-endian root LBA at 20 and
  root byte size at 24, a Windows `FILETIME` at 28, and is zero everywhere
  else — verified byte for byte on both discs;
* every LBA in the filesystem, including the root's, is **relative to the
  partition base**, never absolute;
* a directory is a **binary search tree** keyed on the upper-cased name.
  `left`/`right` are offsets in 4-byte units from the start of the directory's
  own extent, and **0 means "no child"** — which is unambiguous only because
  the tree's root node is itself at offset 0;
* the nine root entries of the EA-129 demo are laid out in exactly the
  pre-order of a balanced BST built from the sorted name list, so that is what
  `pack_directory` writes. The reader does not care about balance, but writing
  what a shipped disc writes is cheaper than arguing about what a reader
  tolerates;
* free space inside a directory extent is `0xFF`, and an all-`0xFF` header
  (`left == right == 0xFFFF`) is what a linear scanner stops on;
* **a directory with no children is encoded two different ways on shipping
  discs**, and both were found in one afternoon: `Burnout 1 (Prototype)
  (2002-03-21)` writes `/trafcars/models/minibus` as `lba=0, size=0` with no
  extent at all, and `Burnout 1 (Retail) (PAL)` gives the same directory a real
  extent of 2,048 bytes filled entirely with `0xFF`. `EMPTY_LBA`/`EMPTY_SIZE`
  name the first, because it costs no sector and one shipped disc does it.

Round-tripped against the corpus on 2026-08-19: **127 of 127 directory extents
on original discs re-encode byte for byte** (`Burnout Revenge (Demo)` RF and
PAL, `Burnout 3 (Retail) (NTSC-U)`, `Burnout 3 (Prototype) (2004-06-22)`). The
one image that differs is `Burnout 2 - Point of Impact (USA)`, itself a
third-party *rebuild*: 84 of its 110 extents match and the other 26 re-read
with an identical entry set, so they are a different tree of the same content
and not a defect — **0 broken**.

WHAT IS DELIBERATELY NOT HERE
-----------------------------
**No security sectors, no `.ss`/`.dmi`/`.pfi`, no XGD padding, no signing.**
An image this module writes is an *authored* artifact and could never be a
pressed disc; `model.dualdisc` is what stamps it as one, and nothing here
should ever make an authored image harder to tell from a dump.

Layer 0. Stdlib-only, reads and writes bytes, knows no title.
"""
import collections
import struct

SECTOR = 2048

#: The volume descriptor announces itself twice in its own sector: at offset 0
#: and at 0x7EC, i.e. `SECTOR - len(MAGIC)`. Both were confirmed present on
#: every Xbox image in this corpus.
MAGIC = b"MICROSOFT*XBOX*MEDIA"
DESCRIPTOR_SECTOR = 32
MAGIC_TAIL = SECTOR - len(MAGIC)

#: Partition bases, per disc generation. `0` is a bare "xiso" — a rebuilt or
#: dev image; `0x18300000` is where a pressed XGD1 puts the game partition.
BASE_XISO = 0x00000000
BASE_XGD1 = 0x18300000
BASE_XGD2 = 0x0FD90000
BASE_XGD3 = 0x02080000
BASES = (BASE_XISO, BASE_XGD1, BASE_XGD2, BASE_XGD3)

ATTR_READONLY = 0x01
ATTR_DIRECTORY = 0x10
ATTR_NORMAL = 0x80

#: An entry is `left, right, sector, size, attributes, name length, name`,
#: padded so the next entry starts on a 4-byte boundary.
ENTRY_HEAD = struct.Struct("<HHIIBB")
NO_CHILD = 0
FREE = 0xFF

#: How this writer records a directory with no children — no extent at all.
#: Measured on `Burnout 1 (Prototype) (2002-03-21)`; the PAL retail disc spends
#: a sector of `0xFF` on the same directory instead, and both are read alike.
EMPTY_LBA = 0
EMPTY_SIZE = 0

Entry = collections.namedtuple("Entry", "name lba size attributes")


class XdvdError(Exception):
    """The filesystem cannot be read or written as specified. Never silent."""


def entry_size(name):
    """Bytes one directory entry occupies, including its 4-byte padding."""
    return (ENTRY_HEAD.size + len(name) + 3) & ~3


def compare_key(name):
    """The sort key a reader's search uses: the name, upper-cased, as bytes.

    Measured, not assumed: on the EA-129 demo's root, `default.xbe` is the left
    child of `Language` and `ovid` is the left child of `PVEH`, which only
    orders correctly if case is folded before comparing.
    """
    if isinstance(name, bytes):
        return name.upper()
    return name.upper().encode("latin-1")


# ------------------------------------------------------------------ reading --
def find_base(fh, bases=BASES):
    """The partition base of an open image, or `None`."""
    for base in bases:
        fh.seek(base + DESCRIPTOR_SECTOR * SECTOR)
        if fh.read(len(MAGIC)) == MAGIC:
            return base
    return None


def read_descriptor(fh, base):
    """`(root_lba, root_size, filetime)` — and refuses a malformed sector."""
    fh.seek(base + DESCRIPTOR_SECTOR * SECTOR)
    blob = fh.read(SECTOR)
    if len(blob) != SECTOR or blob[:len(MAGIC)] != MAGIC:
        raise XdvdError("no XDVDFS volume descriptor at base 0x%08X" % base)
    if blob[MAGIC_TAIL:MAGIC_TAIL + len(MAGIC)] != MAGIC:
        raise XdvdError("the descriptor at base 0x%08X has no tail magic; it "
                        "is not a volume descriptor, whatever else it is"
                        % base)
    root_lba, root_size = struct.unpack_from("<II", blob, 20)
    filetime = struct.unpack_from("<Q", blob, 28)[0]
    return root_lba, root_size, filetime


def read_directory(fh, base, lba, size):
    """Every entry of one directory, in tree order. Cycles are refused."""
    if size <= 0:
        return []
    fh.seek(base + lba * SECTOR)
    blob = fh.read(size)
    out = []
    seen = set()

    def node(off):
        if off in seen:
            raise XdvdError("directory at LBA %d has a cycle at offset %d"
                            % (lba, off))
        seen.add(off)
        if off + ENTRY_HEAD.size > len(blob):
            return
        left, right, sec, ln, attr, nl = ENTRY_HEAD.unpack_from(blob, off)
        if left == 0xFFFF and right == 0xFFFF:
            return
        name = blob[off + ENTRY_HEAD.size:off + ENTRY_HEAD.size + nl]
        if left != NO_CHILD:
            node(left * 4)
        if nl:
            out.append(Entry(name.decode("latin-1"), sec, ln, attr))
        if right != NO_CHILD:
            node(right * 4)

    node(0)
    return out


def read_tree(fh, base, lba=None, size=None, prefix="", depth=0, limit=32):
    """`[(path, Entry)]` for the whole filesystem, files and directories."""
    if depth > limit:
        raise XdvdError("directory nesting deeper than %d at %r"
                        % (limit, prefix))
    if lba is None:
        lba, size, _ft = read_descriptor(fh, base)
    out = []
    for e in read_directory(fh, base, lba, size):
        path = "%s/%s" % (prefix, e.name)
        out.append((path, e))
        if e.attributes & ATTR_DIRECTORY:
            out.extend(read_tree(fh, base, e.lba, e.size, path, depth + 1,
                                 limit))
    return out


# ------------------------------------------------------------------ writing --
def descriptor(root_lba, root_size, filetime):
    """The 2,048-byte volume descriptor.

    `filetime` is **never invented**: the caller passes the value measured from
    the disc the payload came from. A volume stamped "now" claims a build date
    that is not the build's, which is the same defect `model.isoemit` refuses
    one layer up.
    """
    blob = bytearray(SECTOR)
    blob[0:len(MAGIC)] = MAGIC
    struct.pack_into("<II", blob, 20, root_lba, root_size)
    struct.pack_into("<Q", blob, 28, filetime)
    blob[MAGIC_TAIL:MAGIC_TAIL + len(MAGIC)] = MAGIC
    return bytes(blob)


def _preorder(lo, hi):
    """Indices of a balanced BST over `sorted[lo:hi+1]`, root first.

    This reproduces the layout measured on the EA-129 demo's root directory:
    nine entries whose file order is 4, 1, 0, 2, 3, 6, 5, 7, 8 — the pre-order
    walk of the balanced tree over the sorted names.
    """
    if lo > hi:
        return []
    mid = (lo + hi) // 2
    return [mid] + _preorder(lo, mid - 1) + _preorder(mid + 1, hi)


def pack_directory(children):
    """One directory extent: `(bytes, sectors)`.

    `children` is an iterable of `Entry`. Sorted by `compare_key`, laid out in
    balanced-BST pre-order, padded so **no entry straddles a sector boundary**
    -- a reader that assumes otherwise is not wrong, the writer is — and
    filled with `0xFF` everywhere an entry is not.
    """
    kids = sorted(children, key=lambda e: compare_key(e.name))
    if not kids:
        raise XdvdError("a directory with no children has no extent: record "
                        "it as lba=EMPTY_LBA, size=EMPTY_SIZE in its parent, "
                        "which is what a shipped disc does")
    seen = set()
    for e in kids:
        k = compare_key(e.name)
        if k in seen:
            raise XdvdError("two entries named %r after case folding; XDVDFS "
                            "searches case-insensitively and could reach only "
                            "one of them" % k)
        seen.add(k)

    order = _preorder(0, len(kids) - 1)          # file position → sorted index
    names = [e.name.encode("latin-1") if not isinstance(e.name, bytes)
             else e.name for e in kids]

    # pass 1 — byte offsets, honoring the sector boundary
    offset_of = {}
    cursor = 0
    for pos, idx in enumerate(order):
        need = entry_size(names[idx])
        if need > SECTOR:
            raise XdvdError("%r needs %d bytes and a sector is %d"
                            % (names[idx], need, SECTOR))
        if cursor % SECTOR + need > SECTOR:
            cursor = (cursor // SECTOR + 1) * SECTOR
        offset_of[idx] = cursor
        cursor += need
    total = ((cursor + SECTOR - 1) // SECTOR) * SECTOR

    # pass 2 — the tree links, now that every offset is known
    blob = bytearray(b"\xff" * total)

    def link(lo, hi):
        if lo > hi:
            return NO_CHILD
        mid = (lo + hi) // 2
        left = link(lo, mid - 1)
        right = link(mid + 1, hi)
        off = offset_of[mid]
        e, nm = kids[mid], names[mid]
        if off % 4:
            raise XdvdError("entry offset %d is not 4-byte aligned" % off)
        ENTRY_HEAD.pack_into(blob, off, left // 4, right // 4,
                             e.lba, e.size, e.attributes, len(nm))
        blob[off + ENTRY_HEAD.size:off + ENTRY_HEAD.size + len(nm)] = nm
        return off

    root_off = link(0, len(kids) - 1)
    if root_off != 0:
        raise XdvdError("the tree root landed at offset %d; a reader starts "
                        "at 0 and `0` is also the no-child sentinel"
                        % root_off)
    return bytes(blob), total // SECTOR


def sectors_for(size):
    """Whole sectors a payload of `size` bytes occupies."""
    return (size + SECTOR - 1) // SECTOR

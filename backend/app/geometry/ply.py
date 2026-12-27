"""PLY point-cloud reader (vertex positions and optional intensity).

Covers what scanners and point-cloud tools write: ASCII and binary (little- or big-endian) PLY 1.0, with the
vertex element anywhere in the file. Elements before the vertices are skipped (binary skipping needs fixed-size
rows, i.e. no list properties before the vertices — the usual layout puts faces after them). Faces and other
elements after the vertices are ignored. Kept in-house so that the application has no copyleft dependency.
"""
from __future__ import annotations

import numpy as np

_TYPES = {
    "char": "i1", "int8": "i1", "uchar": "u1", "uint8": "u1",
    "short": "i2", "int16": "i2", "ushort": "u2", "uint16": "u2",
    "int": "i4", "int32": "i4", "uint": "u4", "uint32": "u4",
    "float": "f4", "float32": "f4", "double": "f8", "float64": "f8",
}


class PlyError(ValueError):
    pass


def _header(raw: bytes):
    if not raw.startswith(b"ply"):
        raise PlyError("not a PLY file")
    end = raw.find(b"end_header")
    if end < 0:
        raise PlyError("PLY header has no end_header")
    nl = raw.find(b"\n", end)
    body_start = len(raw) if nl < 0 else nl + 1
    fmt, elements = None, []
    for line in raw[:end].decode("ascii", "replace").splitlines()[1:]:
        p = line.split()
        if not p or p[0] in ("comment", "obj_info"):
            continue
        if p[0] == "format" and len(p) >= 2:
            fmt = p[1]
        elif p[0] == "element" and len(p) >= 3:
            elements.append({"name": p[1], "count": int(p[2]), "props": []})
        elif p[0] == "property" and elements:
            if p[1] == "list":
                if len(p) < 5 or p[2] not in _TYPES or p[3] not in _TYPES:
                    raise PlyError(f"unsupported PLY property: {line.strip()}")
                elements[-1]["props"].append((p[4], "list", _TYPES[p[2]], _TYPES[p[3]]))
            else:
                if len(p) < 3 or p[1] not in _TYPES:
                    raise PlyError(f"unsupported PLY property: {line.strip()}")
                elements[-1]["props"].append((p[2], _TYPES[p[1]]))
    if fmt not in ("ascii", "binary_little_endian", "binary_big_endian"):
        raise PlyError(f"unsupported PLY format: {fmt}")
    return fmt, elements, body_start


def read_vertices(raw: bytes) -> dict[str, np.ndarray]:
    """Returns the vertex properties as arrays keyed by name (x, y, z, and any other scalar property)."""
    fmt, elements, pos = _header(raw)
    names = [e["name"] for e in elements]
    if "vertex" not in names:
        raise PlyError("PLY file has no vertex element")
    if fmt == "ascii":
        lines = raw[pos:].decode("ascii", "replace").splitlines()
        i = 0
        for e in elements:
            if e["name"] == "vertex":
                if any(len(p) != 2 for p in e["props"]):
                    raise PlyError("list properties on vertices are not supported")
                rows = lines[i:i + e["count"]]
                if len(rows) < e["count"]:
                    raise PlyError("PLY file is shorter than its header says")
                a = np.loadtxt(rows, dtype=float, ndmin=2)
                return {p[0]: a[:, k] for k, p in enumerate(e["props"])}
            i += e["count"]
    order = "<" if fmt == "binary_little_endian" else ">"
    for e in elements:
        if any(len(p) != 2 for p in e["props"]):
            if e["name"] == "vertex":
                raise PlyError("list properties on vertices are not supported")
            raise PlyError(f"PLY element '{e['name']}' with list properties before the vertices is not supported")
        dt = np.dtype([(p[0], order + p[1]) for p in e["props"]])
        size = dt.itemsize * e["count"]
        if e["name"] == "vertex":
            if pos + size > len(raw):
                raise PlyError("PLY file is shorter than its header says")
            a = np.frombuffer(raw, dtype=dt, count=e["count"], offset=pos)
            return {n: a[n].astype(float) for n in dt.names}
        pos += size
    raise PlyError("PLY file has no vertex element")  # pragma: no cover

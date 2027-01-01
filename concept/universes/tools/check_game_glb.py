#!/usr/bin/env python3
"""Check a game building GLB against the game's contract, from the file alone (no code shared with the writer).

python3 check_game_glb.py model.glb [--half 1.171875 1.171875] [--offset 0 0] [--max-triangles 2700]
"""

import argparse
import json
import math
from pathlib import Path
import struct
import sys

NAMES = ["Clay", "Wood", "Timber", "Thatch", "ThatchShade", "Stone", "Dark", "Tribe", "Linen", "Ember"]
ALLOWANCE = .12


def read(raw):
    magic, version, length = struct.unpack_from("<III", raw)
    size, kind = struct.unpack_from("<II", raw, 12)
    if (magic, version, length, kind) != (0x46546C67, 2, len(raw), 0x4E4F534A):
        raise ValueError("not a glTF 2.0 binary file")
    return json.loads(raw[20:20 + size]), raw[28 + size:]


def rows(doc, blob, index):
    a = doc["accessors"][index]
    if a["componentType"] != 5126:
        raise ValueError("vertex data must be floats")
    n = int(a["type"][-1])
    start = doc["bufferViews"][a["bufferView"]].get("byteOffset", 0) + a.get("byteOffset", 0)
    flat = struct.unpack_from(f"<{n * a['count']}f", blob, start)
    return [flat[i:i + n] for i in range(0, len(flat), n)]


def triangle_faults(p, n, uv, tile):
    a, b = ([p[k][i] - p[0][i] for i in range(3)] for k in (1, 2))
    c = (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])
    if not all(math.isfinite(v) for row in (*p, *n, *uv) for v in row):
        yield "a value is not finite"
    if any(abs(math.hypot(*k) - 1) > 1e-5 for k in n):
        yield "a normal is not of length 1"
    if any(sum(x * y for x, y in zip(c, k)) <= 1e-8 for k in n):
        yield "a triangle is degenerate or reversed"
    for u, v in uv:
        if not all(8.49 <= t * 512 - o * 128 <= 119.51 for t, o in ((u, tile % 4), (v, tile // 4))):
            yield "a UV is outside its material's tile"
            break
    (u0, v0), (u1, v1), (u2, v2) = uv
    if abs((u1 - u0) * (v2 - v0) - (v1 - v0) * (u2 - u0)) <= 1e-10:
        yield "a UV triangle is collapsed"


def check(raw, half=(600 / 512, 600 / 512), offset=(0, 0), max_triangles=2700):
    """(faults, facts) of a GLB's bytes."""
    doc, blob = read(raw)
    faults, facts = {}, {"triangles": {}}

    def fault(text):
        faults[text] = faults.get(text, 0) + 1

    if [m.get("name") for m in doc["materials"]] != NAMES:
        fault("the materials are not the ten of the game's atlas, in order")
    if any(set(n) - {"name", "mesh"} for n in doc["nodes"] if n.get("name") not in ("Door", "Chimney")):
        fault("a node has a transform or children")
    door = next((n for n in doc["nodes"] if n.get("name") == "Door"), None)
    if door:
        x, _, z = facts["door"] = door.get("translation", [0, 0, 0])
        if abs(x - offset[0]) >= half[0] or not 0 <= offset[1] - z <= half[1] + .12:
            fault("the door's marker is not on the door side of the footprint")
    if [(i.get("uri"), i.get("mimeType")) for i in doc.get("images", [])] != [("surfaces.png", "image/png")]:
        fault("the atlas must be linked as surfaces.png")
    meshes = {m["name"]: m for m in doc["meshes"]}
    for name in ("Body", "Scaffold"):
        if name not in meshes:
            fault(f"no mesh named {name}")
            continue
        points, count = [], {}
        for prim in meshes[name]["primitives"]:
            tile = prim["material"]
            if prim.get("mode", 4) != 4 or "indices" in prim:
                fault("a primitive is not a plain list of triangles")
            p, n, uv = (rows(doc, blob, prim["attributes"][k]) for k in ("POSITION", "NORMAL", "TEXCOORD_0"))
            if not len(p) == len(n) == len(uv) or len(p) % 3:
                fault("positions, normals and UVs do not match")
                continue
            for i in range(0, len(p), 3):
                for text in triangle_faults(p[i:i + 3], n[i:i + 3], uv[i:i + 3], tile):
                    fault(f"{name}: {text}")
            points += p
            count[NAMES[tile]] = count.get(NAMES[tile], 0) + len(p) // 3
        lo, hi = ([f(c) for c in zip(*points)] for f in (min, max))
        facts["triangles"][name] = count
        facts[name] = [[round(v, 3) for v in lo], [round(v, 3) for v in hi]]
        if lo[1] < -.04 or hi[1] >= 3:
            fault(f"{name}: height out of bounds")
        for axis, h, o in ((0, half[0], offset[0]), (2, half[1], offset[1])):
            if max(hi[axis] - o, o - lo[axis]) > h + ALLOWANCE:
                fault(f"{name}: outside the footprint on {'xyz'[axis]}")
    body = facts["triangles"].get("Body", {})
    if not 0 < body.get("Tribe", 0) < sum(body.values()):
        fault("Body needs some Tribe triangles, and not only them")
    if sum(body.values()) > max_triangles:
        fault(f"Body has more than {max_triangles} triangles")
    return faults, facts


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("glb", type=Path)
    parser.add_argument("--half", type=float, nargs=2, default=(600 / 512, 600 / 512))
    parser.add_argument("--offset", type=float, nargs=2, default=(0, 0))
    parser.add_argument("--max-triangles", type=int, default=2700)
    args = parser.parse_args()
    faults, facts = check(args.glb.read_bytes(), args.half, args.offset, args.max_triangles)
    print(json.dumps(facts))
    for text, n in faults.items():
        print(f"FAULT ({n}x) {text}")
    if faults:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()

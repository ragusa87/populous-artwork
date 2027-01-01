"""Game building files without Blender: placement, UVs, triangle order, scaffold beams, GLB writing.

A triangle is ((p, p, p), material), points in cells in the file's frame: X right, Y up, entry on -Z.
The palette and tile layout are those of the game's surface atlas (`surfaces.png`).
"""

import json
import math
import struct

PALETTE = {
    "Clay": "c89162", "Wood": "68452e", "Timber": "aa7847", "Thatch": "d7b66d", "ThatchShade": "b58b4e",
    "Stone": "8d9694", "Dark": "302b30", "Tribe": "2659f2", "Linen": "eee0b5", "Ember": "ef8135",
}
MATERIALS = tuple(PALETTE)
SIDE, TILE, GUTTER = 512, 128, 8
INNER = TILE - 2 * GUTTER - 1
CELLS_PER_TILE = 1.5
# Tiles are repeated this much more often on these materials, for finer straw.
FINER = {"Thatch": 1.6, "ThatchShade": 1.6}
# Repeat of a tile's pattern, in tiles: moving a UV by whole repeats keeps the straw aligned.
REPEAT = {"Thatch": (9 / INNER, 28 / INNER), "ThatchShade": (9 / INNER, 28 / INNER)}


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def scaled(a, f):
    return tuple(x * f for x in a)


def unit(a):
    return scaled(a, 1 / math.sqrt(dot(a, a)))


def centre(points):
    return tuple(sum(c) / len(points) for c in zip(*points))


def double_area(points):
    n = cross(sub(points[1], points[0]), sub(points[2], points[0]))
    return math.sqrt(dot(n, n))


def normal(points):
    return unit(cross(sub(points[1], points[0]), sub(points[2], points[0])))


# Placement ---------------------------------------------------------------------------------------

def turned(p, degrees):
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    return (p[0]*c - p[1]*s, p[0]*s + p[1]*c, p[2])


def fit(points, door_x, scale, turn, half, front):
    """Shift (x, y) after turning and scaling: the door as near x = 0 as the walls allow, the front at `front`."""
    placed = [scaled(turned(p, turn), scale) for p in points]
    door = scaled(turned(door_x, turn), scale)[0]
    room = half - max(p[0] for p in placed), -half - min(p[0] for p in placed)
    return max(room[1], min(room[0], -door)), front - min(p[1] for p in placed)


def to_file(p, scale, turn, shift):
    """Blender point (Z up, entry -Y) to the file: a mirror, as the game mirrors Z back when it draws."""
    x, y, z = scaled(turned(p, turn), scale)
    return (x + shift[0], z, y + shift[1])


def file_triangle(points, *placement):
    a, b, c = (to_file(p, *placement) for p in points)
    return (a, c, b)


# UVs ---------------------------------------------------------------------------------------------

def into_tile(uvs, repeat):
    """Move a triangle's UVs into 0..1, by whole repeats of the pattern when there is one; shrink if too large."""
    out = []
    for axis in (0, 1):
        v = [uv[axis] for uv in uvs]
        lo, span = min(v), max(v) - min(v)
        step = repeat[axis] if repeat else 0
        if span + step > 1:
            f = (1 - step) / span
            v, lo, span = [x * f for x in v], lo * f, 1 - step
        start = lo % step if step else min(lo % 1, 1 - span)
        if step:
            start += step * int((lo % 1) / step)
            while start + span > 1:
                start -= step
        out.append([min(1, max(0, x - lo + start)) for x in v])
    return list(zip(*out))


def face_uvs(points, up=(0, 1, 0)):
    """Flat projection on the face, V towards `up`."""
    n = normal(points)
    along = sub(up, scaled(n, dot(up, n)))
    if dot(along, along) < 1e-4:
        along = sub(points[1], points[0])
    v = unit(along)
    u = unit(cross(v, n))
    return [(dot(p, u) / CELLS_PER_TILE, dot(p, v) / CELLS_PER_TILE) for p in points]


def round_uvs(points, axis, radius, top=None):
    """Around a vertical axis (x, z): U by angle, V by height, or towards `top` (a roof's peak height)."""
    angles = [math.atan2(p[0] - axis[0], p[2] - axis[1]) for p in points]
    angles = [angles[0] + (a - angles[0] + math.pi) % math.tau - math.pi for a in angles]
    if top is None:
        rows = [p[1] for p in points]
    else:
        rows = [-math.dist(p, (axis[0], top, axis[1])) for p in points]
    return [(a * radius / CELLS_PER_TILE, r / CELLS_PER_TILE) for a, r in zip(angles, rows)]


def uv_double_area(uvs):
    (a, b), (c, d), (e, f) = uvs
    return abs((c - a) * (f - b) - (d - b) * (e - a))


def nearest_drum(drums, p):
    """The drum a point belongs to: the closest axis, among those of its height."""
    return min(drums, key=lambda d: math.dist((p[0], p[2]), d["axis"])
               + 3 * max(0, d["base"] - p[1], p[1] - d["peak"]))


def material_uvs(points, material, drums, radius_scale=.75):
    """0..1 tile coordinates of a triangle: wrapped round its nearest drum for clay, straw and band, else flat."""
    uvs = face_uvs(points)
    if drums and material in ("Clay", "Tribe", "Thatch", "ThatchShade"):
        c = centre(points)
        drum = nearest_drum(drums, c)
        straw = material.startswith("Thatch")
        axis, top = (drum.get("tip", drum["axis"]), drum["peak"]) if straw else (drum["axis"], None)
        wrapped = round_uvs(points, axis, drum["radius"] * radius_scale, top)
        true = double_area(points) / CELLS_PER_TILE**2
        if .05 * true < uv_double_area(wrapped) < 40 * true:
            uvs = wrapped
    finer = FINER.get(material, 1)
    return into_tile([scaled(uv, finer) for uv in uvs], REPEAT.get(material))


def atlas_uv(material, u, v):
    tile = MATERIALS.index(material)
    return ((tile % 4 * TILE + GUTTER + .5 + u * INNER) / SIDE, (tile // 4 * TILE + GUTTER + .5 + v * INNER) / SIDE)


# Order -------------------------------------------------------------------------------------------

def neighbours_together(triangles, size):
    """Same triangles, stored patch by patch (`size` each): the game cuts its flying pieces in file order."""
    key = lambda p: tuple(round(x, 5) for x in p)
    at = {}
    for i, t in enumerate(triangles):
        for p in t[0]:
            at.setdefault(key(p), []).append(i)
    middles = [centre(t[0]) for t in triangles]
    left, order = set(range(len(triangles))), []
    while left:
        near = order[-1] if order else 0
        seed = min(left, key=lambda i: (math.dist(middles[i], middles[near]), i))
        patch, edge = [], {seed}
        while edge and len(patch) < size:
            i = min(edge, key=lambda i: (math.dist(middles[i], middles[seed]), i))
            edge.discard(i)
            left.discard(i)
            patch.append(i)
            edge.update(j for p in triangles[i][0] for j in at[key(p)] if j in left)
        order += patch
    return [triangles[i] for i in order]


# Scaffold ----------------------------------------------------------------------------------------

def beam(a, b, width, material="Timber"):
    d = unit(sub(b, a))
    u = unit(cross(d, (1, 0, 0) if abs(d[1]) > .9 else (0, 1, 0)))
    v = cross(d, u)
    ring = lambda p: [tuple(p[k] + width / 2 * (i * u[k] + j * v[k]) for k in range(3))
                      for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    lo, hi = ring(a), ring(b)
    quads = [(lo[i], lo[(i + 1) % 4], hi[(i + 1) % 4], hi[i]) for i in range(4)] + [tuple(lo[::-1]), tuple(hi)]
    return [((q[0], q[i], q[i + 1]), material) for q in quads for i in (1, 2)]


def drum_frame(drum, others, door=None, posts=8, width=.045, inset=.86):
    """Posts, a wall plate and rafters inside a drum, none within another drum or across the door."""
    x, z = drum["axis"]
    spot = lambda i, r, y: (x + r * math.sin(i * math.tau / posts), y, z + r * math.cos(i * math.tau / posts))
    foot, head = drum["radius"] * inset, drum["head"] * inset
    inside = lambda p: any(math.dist((p[0], p[2]), o["axis"]) < o["radius"] * inset * .95 for o in others)
    out = []
    for i in range(posts):
        a, b = spot(i, foot, drum["base"]), spot(i, head, drum["wall"])
        if not inside(a) and not (door and math.dist((a[0], a[2]), door["at"]) < door["half"]):
            out += beam(a, b, width)
        out += beam(b, (x, drum["peak"] - width, z), width * .8)
        out += beam(b, spot(i + 1, head, drum["wall"]), width * .8)
    return out


# File --------------------------------------------------------------------------------------------

def linear(hex_colour):
    s = [int(hex_colour[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [v / 12.92 if v <= .04045 else ((v + .055) / 1.055)**2.4 for v in s] + [1]


def corners(triangles, drums):
    """Flat-shaded, unshared corners per material: {material: (positions, normals, uvs)}."""
    out = {}
    for points, material in triangles:
        p, n, t = out.setdefault(material, ([], [], []))
        p += points
        n += [normal(points)] * 3
        t += [atlas_uv(material, *uv) for uv in material_uvs(points, material, drums)]
    return out


def glb(body, scaffold, drums, generator="populous-artwork to_game.py"):
    data = bytearray()
    doc = {
        "asset": {"version": "2.0", "generator": generator},
        "scene": 0,
        "scenes": [{"name": "Built", "nodes": [0]}, {"name": "Construction", "nodes": [1]}],
        "nodes": [{"name": "Body", "mesh": 0}, {"name": "Scaffold", "mesh": 1}],
        "materials": [{"name": k, "pbrMetallicRoughness": {
            "baseColorFactor": linear(v), "baseColorTexture": {"index": 0}, "metallicFactor": 0, "roughnessFactor": .9}}
            for k, v in PALETTE.items()],
        "textures": [{"source": 0, "sampler": 0}],
        "samplers": [{"magFilter": 9729, "minFilter": 9987, "wrapS": 33071, "wrapT": 33071}],
        "images": [{"name": "Building surfaces", "uri": "surfaces.png", "mimeType": "image/png"}],
        "meshes": [], "accessors": [], "bufferViews": [],
    }

    def accessor(rows):
        n = len(rows[0])
        raw = b"".join(struct.pack(f"<{n}f", *r) for r in rows)
        stored = [struct.unpack_from(f"<{n}f", raw, i * n * 4) for i in range(len(rows))]
        doc["bufferViews"].append({"buffer": 0, "byteOffset": len(data), "byteLength": len(raw), "target": 34962})
        data.extend(raw)
        doc["accessors"].append({"bufferView": len(doc["bufferViews"]) - 1, "componentType": 5126, "count": len(rows),
                                 "type": f"VEC{n}", "min": [min(c) for c in zip(*stored)],
                                 "max": [max(c) for c in zip(*stored)]})
        return len(doc["accessors"]) - 1

    for name, triangles, axes in (("Body", body, drums), ("Scaffold", scaffold, None)):
        primitives = [{"attributes": {"POSITION": accessor(p), "NORMAL": accessor(n), "TEXCOORD_0": accessor(t)},
                       "mode": 4, "material": MATERIALS.index(m)} for m, (p, n, t) in corners(triangles, axes).items()]
        doc["meshes"].append({"name": name, "primitives": primitives})
    doc["buffers"] = [{"byteLength": len(data)}]
    text = json.dumps(doc, separators=(",", ":")).encode()
    text += b" " * (-len(text) % 4)
    return (struct.pack("<III", 0x46546C67, 2, 28 + len(text) + len(data)) + struct.pack("<II", len(text), 0x4E4F534A)
            + text + struct.pack("<II", len(data), 0x004E4942) + bytes(data))


def marked(raw, door, drums):
    """The file's bytes with two empty nodes: `Door` on the threshold (x, z), where the game sends people in, and
    `Chimney` at the top of the highest roof, where smoke should come out (the game does not read it yet)."""
    size = struct.unpack_from("<I", raw, 12)[0]
    doc = json.loads(raw[20:20 + size])
    roof = max(drums, key=lambda d: d["peak"])
    tip = roof.get("tip", roof["axis"])
    places = {"Door": (door[0], 0, door[1]), "Chimney": (tip[0], roof["peak"], tip[1])}
    doc["nodes"] = doc["nodes"][:2] + [{"name": k, "translation": [round(v, 4) for v in p]} for k, p in places.items()]
    doc["scenes"][0]["nodes"] = [0, 2, 3]
    text = json.dumps(doc, separators=(",", ":")).encode()
    text += b" " * (-len(text) % 4)
    rest = raw[20 + size:]
    return struct.pack("<IIIII", 0x46546C67, 2, 20 + len(text) + len(rest), len(text), 0x4E4F534A) + text + rest

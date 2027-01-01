"""Turn a Tripo3D building made by parts into the game's file, from its settings (see specifications/tripo-to-game.md).

blender -b --factory-startup --python-exit-code 1 -P to_game.py -- settings.json
"""

import json
import math
from pathlib import Path
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit


def load(path):
    """The parts of a GLB as welded meshes in Blender's frame: {name: bmesh}."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path))
    parts = {}
    for o in (o for o in bpy.data.objects if o.type == "MESH"):
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bm.transform(o.matrix_world)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
        parts[o.name] = bm
    return parts


def part(parts, names, weld):
    """One part, or several made one by joining the borders closer than `weld`."""
    if isinstance(names, str):
        return parts[names]
    out = bmesh.new()
    for name in names:
        me = bpy.data.meshes.new(name)
        parts[name].to_mesh(me)
        out.from_mesh(me)
    border = [v for v in out.verts if v.is_boundary]
    bmesh.ops.remove_doubles(out, verts=border, dist=weld)
    return out


def reduced(bm, triangles, smooth=0):
    """A copy smoothed `smooth` times, then collapsed to `triangles`."""
    me = bpy.data.meshes.new("part")
    bm.to_mesh(me)
    o = bpy.data.objects.new("part", me)
    bpy.context.scene.collection.objects.link(o)
    if smooth:
        m = o.modifiers.new("smooth", "SMOOTH")
        m.iterations, m.factor = smooth, .5
    m = o.modifiers.new("reduce", "DECIMATE")
    m.ratio, m.use_collapse_triangulate = min(1, triangles / len(me.polygons)), True
    out = bmesh.new()
    out.from_object(o, bpy.context.evaluated_depsgraph_get())
    bpy.data.objects.remove(o)
    return out


def turned_in(bm, gap):
    """The part seen from inside, `gap` within it. Tripo's walls are a single skin, whose back the game paints in
    the plain tribe colour."""
    bm.normal_update()
    moves = [(v, v.normal * gap) for v in bm.verts]
    for v, d in moves:
        v.co -= d
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return bm


def cut(bm, planes, where=lambda c: True):
    for point, direction in planes:
        faces = [f for f in bm.faces if where(f.calc_center_median())]
        geom = list({*faces, *(e for f in faces for e in f.edges), *(v for f in faces for v in f.verts)})
        bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-5, plane_co=Vector(point), plane_no=Vector(direction))


def inside(outline, x, z):
    """Is (x, z) in a convex outline listed anticlockwise seen from the front?"""
    pairs = zip(outline, outline[1:] + outline[:1])
    return all((bx - ax) * (z - az) - (bz - az) * (x - ax) >= -1e-6 for (ax, az), (bx, bz) in pairs)


def outline_planes(outline):
    return [((ax, 0, az), (bz - az, 0, ax - bx)) for (ax, az), (bx, bz) in zip(outline, outline[1:] + outline[:1])]


def zones(bm, rules):
    """Cut a part along its colour zones and return a function giving each face's material."""
    tests = []
    for r in rules:
        if r["zone"] == "band":
            cut(bm, [((0, 0, h), (0, 0, 1)) for h in r["heights"]])
            lo, hi = r["heights"]
            axes = r["axes"]

            def test(f, c, lo=lo, hi=hi, axes=axes):
                near = min(axes, key=lambda a: math.dist(a, c.xy))
                return lo < c.z < hi and f.normal.xy.dot(c.xy - Vector(near)) > 0
        elif r["zone"] == "outline":
            shape = [tuple(p) for p in r["points"]]
            lo, hi = ([f(k) for k in zip(*shape)] for f in (min, max))
            near = lambda c: lo[0] - .03 < c.x < hi[0] + .03 and lo[1] - .03 < c.z < hi[1] + .03
            cut(bm, outline_planes(shape), near)
            test = lambda f, c, s=shape: inside(s, c.x, c.z)
        elif r["zone"] == "beyond":
            axis = "xyz".index(r["axis"])
            direction = [0, 0, 0]
            direction[axis] = 1
            point = [r["at"] * d for d in direction]
            cut(bm, [(point, direction)], lambda c: c.z > r["above"])
            test = lambda f, c, a=axis, at=r["at"], z=r["above"]: c[a] > at and c.z > z
        else:
            raise ValueError(r["zone"])
        tests.append((test, r["material"]))

    def material(f, default):
        c = f.calc_center_median()
        return next((m for test, m in tests if test(f, c)), default)
    return material


def triangles(bm, rules, default):
    """[(three points, material)] of a part, without slivers."""
    bmesh.ops.triangulate(bm, faces=bm.faces)
    material = zones(bm, rules)
    layer = bm.faces.layers.int.new("material")
    for f in bm.faces:
        f[layer] = kit.MATERIALS.index(material(f, default))
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bmesh.ops.dissolve_degenerate(bm, dist=2e-4, edges=bm.edges)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    return [([tuple(v.co) for v in f.verts], kit.MATERIALS[f[layer]]) for f in bm.faces]


def placed_drums(drums, scale, turn, shift):
    out = []
    for d in drums:
        x, _, z = kit.to_file((*d["axis"], 0), scale, turn, shift)
        tx, _, tz = kit.to_file((*d.get("tip", d["axis"]), 0), scale, turn, shift)
        out.append({"axis": (x, z), "tip": (tx, tz),
                    **{k: d[k] * scale for k in ("radius", "head", "base", "wall", "peak")}})
    return out


def build(settings, folder):
    parts = load(folder / settings["source"])
    place = settings["place"]
    pieces = [part(parts, p["part"], p.get("weld", 0)) for p in settings["parts"]]
    walls = [tuple(v.co) for v in parts[settings["walls"]].verts]
    front = [tuple(v.co) for bm in pieces for v in bm.verts]
    shift = kit.fit(walls, (*settings["door"], 0), place["scale"], place["turn"], place["half"], 0)
    lowest = min(kit.scaled(kit.turned(p, place["turn"]), place["scale"])[1] for p in front)
    shift = (shift[0], place["front"] - lowest)
    where = (place["scale"], place["turn"], shift)
    body = []
    for p, piece in zip(settings["parts"], pieces):
        bm = reduced(piece, p["triangles"], p.get("smooth", 0))
        found = triangles(bm, p.get("zones", []), p["material"])
        if "lining" in p:
            found += triangles(turned_in(reduced(piece, p["lining"]["triangles"]), p["lining"]["gap"]), [],
                               p["material"])
        body += [(kit.file_triangle(t, *where), m) for t, m in found]
    ground = min(q[1] for t, _ in body for q in t)
    body = [(tuple((x, y - ground, z) for x, y, z in t), m) for t, m in body]
    drums = placed_drums(settings["drums"], *where)
    same_floor = [[o for o in drums if o is not d and o["base"] == d["base"]] for d in drums]
    body = [t for t in body if kit.double_area(t[0]) > 1e-6]
    body = kit.neighbours_together(body, max(1, math.ceil(len(body) / 200)))
    at = kit.to_file((*settings["door"], 0), *where)
    door = {"at": (at[0], at[2]), "half": settings["door_half"] * place["scale"]}
    frame = []
    for d, others in zip(drums, same_floor):
        frame += kit.drum_frame(d, others, door if d["base"] == 0 else None)
    print("DOOR", json.dumps({"x": round(at[0], 3), "z": round(at[2], 3), "turn": place["turn"]}))
    return kit.marked(kit.glb(body, frame, drums), door["at"], drums)


def main():
    path = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
    settings = json.loads(path.read_text())
    (path.parent / settings["output"]).write_bytes(build(settings, path.parent))


if __name__ == "__main__":
    main()

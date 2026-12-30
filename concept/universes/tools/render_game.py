"""Render a game building GLB as the game draws it: finished, part built, scaffold, and at its size on screen.

blender -b --factory-startup --python-exit-code 1 -P render_game.py -- model_game.glb output_folder [pieces of wood]
"""

import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector


def load(path):
    """Body and Scaffold as {name: [((three points), (three uvs), material)]}, Z up, seen as in the game."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path))
    out = {}
    for o in (o for o in bpy.data.objects if o.type == "MESH"):
        uv = o.data.uv_layers.active.data
        out[o.data.name] = [(
            [Vector((v.x, -v.y, v.z)) for v in (o.data.vertices[i].co for i in p.vertices)][::-1],
            [uv[i].uv.copy() for i in p.loop_indices][::-1], o.data.materials[p.material_index]) for p in o.data.polygons]
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    return out


def lowest(faces, used, of):
    """The game's construction and damage rule: the lowest `used / of` of the triangles."""
    order = sorted(faces, key=lambda f: sum(p.z for p in f[0]))
    return order[:-(-len(faces) * used // of)]


def show(faces, at=0):
    me = bpy.data.meshes.new("m")
    me.from_pydata([p for f in faces for p in f[0]], [], [(3*i, 3*i + 1, 3*i + 2) for i in range(len(faces))])
    names = list(dict.fromkeys(f[2] for f in faces))
    for m in names:
        me.materials.append(m)
    layer = me.uv_layers.new()
    for i, f in enumerate(faces):
        me.polygons[i].material_index = names.index(f[2])
        for k in range(3):
            layer.data[3*i + k].uv = f[1][k]
    o = bpy.data.objects.new("m", me)
    o.location.x = at
    bpy.context.scene.collection.objects.link(o)
    return o


def blue_backs():
    """The game shows the back of a missing wall in the plain tribe colour."""
    for m in bpy.data.materials:
        if not m.use_nodes or "Principled BSDF" not in m.node_tree.nodes:
            continue
        n, link = m.node_tree.nodes, m.node_tree.links.new
        back, side, mix = (n.new(f"ShaderNode{k}") for k in ("BsdfDiffuse", "NewGeometry", "MixShader"))
        back.inputs[0].default_value = (.02, .1, .89, 1)
        link(side.outputs["Backfacing"], mix.inputs[0])
        link(n["Principled BSDF"].outputs[0], mix.inputs[1])
        link(back.outputs[0], mix.inputs[2])
        link(mix.outputs[0], n["Material Output"].inputs["Surface"])


def studio():
    s = bpy.context.scene
    s.world = bpy.data.worlds.new("w")
    s.world.use_nodes = True
    sky = s.world.node_tree.nodes["Background"].inputs
    sky[0].default_value, sky[1].default_value = (.8, .8, .8, 1), .7
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    sun.data.energy, sun.rotation_euler = 2.5, (math.radians(45), 0, math.radians(-35))
    s.collection.objects.link(sun)
    s.camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    s.camera.data.type = "ORTHO"
    s.collection.objects.link(s.camera)
    s.render.engine, s.cycles.device, s.cycles.samples = "CYCLES", "CPU", 24
    s.view_settings.view_transform = "Standard"


def shoot(path, size, width, turn=0, down=30, centre=(0, 0, .6)):
    s, (e, a) = bpy.context.scene, (math.radians(down), math.radians(turn))
    away = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    s.camera.location, s.camera.rotation_euler = Vector(centre) + away * 20, (math.pi / 2 - e, 0, a)
    s.camera.data.ortho_scale = width
    s.render.resolution_x, s.render.resolution_y = size
    s.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def main():
    source, out = (Path(p).resolve() for p in sys.argv[sys.argv.index("--") + 1:][:2])
    pieces = int((sys.argv[sys.argv.index("--") + 3:] or [3])[0])
    model, stem = load(source), source.stem
    body, frame = model["Body"], model["Scaffold"]
    blue_backs()
    studio()
    finished = show(body)
    width = max(3.4, 1.9 * max(p.z for f in body for p in f[0]))
    middle = [(min(c) + max(c)) / 2 for c in zip(*(p for f in body for p in f[0]))]
    shoot(out / f"{stem}_front.png", (1000, 750), width, 0, 30, middle)
    shoot(out / f"{stem}_back.png", (1000, 750), width, 160, 30, middle)
    # The game's default view on a 1080 px high screen: 20.4 degrees down, 35 degrees wide, 25.4 cells away.
    shoot(out / f"{stem}_size.png", (320, 200), 320 / (1080 / (2 * 25.4 * math.tan(math.radians(17.5)))), 0, 20.4)
    bpy.data.objects.remove(finished)
    stages = [frame] + [lowest(body, k, pieces) + frame for k in range(1, pieces)]
    stages.append([f for f in body if not f[2].name.startswith("Thatch") and max(p.z for p in f[0]) < .75])
    for i, faces in enumerate(stages):
        show(faces, (i - (len(stages) - 1) / 2) * 2.9)
    shoot(out / f"{stem}_stages.png", (1600, 420), 2.9 * len(stages), 0, 40, (0, 0, .5))


if __name__ == "__main__":
    main()

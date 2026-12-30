"""Rig Universe A's Shaman and her staff: python3 rig_shaman.py <shaman.glb> <staff.glb> <witch.gltf> <out.glb> [<review.json>]

witch.gltf is one of the game's CC0 characters (Quaternius): its 17 clips are moved onto our skeleton.
review.json is the text copied from the motion page (universe-a/motion): its corrections are applied.
"""
import io
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import unit_poses as poses
import unit_rig as rig
from unit_poses import BODY, GRIP, JOINTS, STAFF_HOLD, STAFF_SIZE, grip, grounded, hold

FPS = poses.FPS
SAME = {"Hips": "Body", "Spine": "Abdomen", "Chest": "Torso", "Neck": "Neck", "Head": "Head"}
LIMBS = {}
for side in "LR":
    for ours, theirs, child, their_child in (("UpperArm", "UpperArm", "LowerArm", "LowerArm"),
                                             ("LowerArm", "LowerArm", "Hand", "Fist"), ("Hand", "Fist", None, None),
                                             ("UpperLeg", "UpperLeg", "LowerLeg", "LowerLeg"),
                                             ("LowerLeg", "LowerLeg", "Foot", "Foot"), ("Foot", "Foot", None, None)):
        SAME[f"{ours}.{side}"] = f"{theirs}.{side}"
        if child:
            LIMBS[f"{ours}.{side}"] = (f"{child}.{side}", f"{their_child}.{side}")

ARMS = {13, 14, 15, 27, 33, 38, 45, 46, 47, 49, 50, 52}
LEGS = {9, 10, 11, 12, 18, 34, 36, 37}
HAIR = {0, 1, 19, 44}
HEAD = {5, 16, 17, 20, 23, 24, 25, 28, 29, 30, 31, 39, 40, 41, 42, 43, 53, 54, 57, 59, 61, 64, 66, 67}

CALM = .72


def weights(part, points):
    """Joint weights of a part's points: they depend on the place alone, so that neighbouring parts stay together."""
    x, y, z = points.T
    out = {n: np.zeros(len(points)) for n in JOINTS}
    left = rig.smooth(-.03, .03, x)
    if part in HEAD:
        out["Head"][:] = 1
    elif part in HAIR:
        out["Head"] = .3 + .7 * rig.smooth(.55, .71, y)
        out["Chest"] = 1 - out["Head"]
    elif part in ARMS:
        for side, on in (("L", x > 0), ("R", x <= 0)):
            a = np.abs(x)
            steps = [rig.smooth(.052, .088, a), rig.smooth(.13, .166, a), rig.smooth(.215, .229, a), rig.smooth(.249, .263, a)]
            chain = ["Chest", f"UpperArm.{side}", f"LowerArm.{side}", f"Hand.{side}", f"Fingers.{side}"]
            for n, w in zip(chain, spread(steps)):
                out[n] += w * on
    elif part in LEGS:
        for side, on in (("L", x > 0), ("R", x <= 0)):
            steps = [rig.smooth(.46, .40, y), rig.smooth(.25, .2, y), rig.smooth(.066, .046, y)]
            for n, w in zip(["Hips", f"UpperLeg.{side}", f"LowerLeg.{side}", f"Foot.{side}"], spread(steps)):
                out[n] += w * on
    else:
        steps = [rig.smooth(.485, .53, y), rig.smooth(.54, .6, y), rig.smooth(.668, .69, y), rig.smooth(.695, .722, y)]
        for n, w in zip(["Hips", "Spine", "Chest", "Neck", "Head"], spread(steps)):
            out[n] += w
        skirt = .85 * rig.smooth(.45, .33, y)
        out["Hips"] -= skirt
        out["UpperLeg.L"] += skirt * left
        out["UpperLeg.R"] += skirt * (1 - left)
    return np.stack([out[n] for n in JOINTS], 1)


def spread(steps):
    """Weights along a chain, from how far each point has passed every joint."""
    passed = [1, *steps, 0]
    return [a * (1 - b) if b is not passed[-1] else a for a, b in zip(np.cumprod(np.broadcast_arrays(*passed[:-1]), 0), passed[1:])]


def parts(glb):
    """Each mesh: its number, points, normals, UVs, triangles and picture."""
    doc = glb.doc
    for node in doc["nodes"]:
        if "mesh" not in node:
            continue
        r = rig.to_matrix(node.get("rotation", (0, 0, 0, 1)))
        p = doc["meshes"][node["mesh"]]["primitives"][0]
        a = p["attributes"]
        look = doc["materials"][p["material"]]["pbrMetallicRoughness"]["baseColorTexture"]["index"]
        image = doc["images"][doc["textures"][look]["source"]]
        number = node["name"].rsplit("_", 1)[-1]
        yield (int(number) if number.isdigit() else 0, glb.array(a["POSITION"]) @ r.T, glb.array(a["NORMAL"]) @ r.T,
               glb.array(a["TEXCOORD_0"]), glb.array(p["indices"]).ravel().astype(int),
               Image.open(io.BytesIO(glb.view(image["bufferView"]))).convert("RGB"))


def atlas(pictures, width=2048, height=1024):
    """All the pictures at half size in one, and where each went."""
    sheet, spots, x, y, row = Image.new("RGB", (width, height)), {}, 0, 0, 0
    for k in sorted(range(len(pictures)), key=lambda k: -pictures[k].width):
        n = pictures[k].width // 2
        if x + n > width:
            x, y, row = 0, y + row, 0
        if y + n > height:
            raise ValueError("the atlas is too small")
        sheet.paste(pictures[k].resize((n, n), Image.LANCZOS), (x, y))
        spots[k], x, row = (x, y, n), x + n, max(row, n)
    return sheet, spots


def calmer(pose, amount):
    """The same pose, closer to the T-pose for all but the arms."""
    local = BODY.local(pose)
    out = {}
    for n in BODY.names:
        m = local[n]
        if "Arm" not in n and "Hand" not in n and n != "Staff":
            m = rig.part_of(m, amount)
        parent = BODY.parent[n]
        out[n] = m if parent is None else out[parent] @ m
    return out


def ground_speed(frames):
    """How fast the ground passes under the feet that are down."""
    places = [BODY.place(pose, root) for _, pose, root, _ in frames]
    step = frames[1][0] - frames[0][0]
    down = []
    for s in "LR":
        z, y = np.array([[p[f"Foot.{s}"][2], p[f"Foot.{s}"][1]] for p in places]).T
        down += list(-np.diff(z)[y[:-1] < y.min() + .02] / step)
    return float(np.median(down))


def staff_walk(pose, root, t, length, speed):
    """Their walk, our right arm: the staff is planted for half a stride, then swung forward."""
    f = (t / length + .5) % 1
    stay = .4
    travel = speed * stay * length
    front = .06 + travel / 2
    if f < stay:
        foot = np.array([-.17, 0, front - travel * f / stay])
    else:
        g = float(rig.smooth(stay, 1, f))
        foot = np.array([-.17 - .02 * np.sin(np.pi * g), .06 * np.sin(np.pi * g), front - travel * (1 - g)])
    hand = np.array([-.15, .55, .09 + .04 * np.cos(2 * np.pi * (f - .02))])
    up = rig.unit(hand - foot)
    hold(pose, root, foot + up * STAFF_HOLD * STAFF_SIZE, up)


def clips(theirs):
    """Every clip: name, where it comes from, and its frames (time, pose, hips' place, staff's place in the hand)."""
    scale = BODY.rest["Hips"][1] / 1.01
    for name in theirs.names:
        tracks, length = theirs.tracks(name), theirs.length(name)
        frames = []
        for t in np.linspace(0, length, round(length * FPS) + 1):
            pose, now = rig.retarget(BODY, theirs, tracks, t, SAME, LIMBS)
            off = max(0, min(now[f"Foot.{s}"][1, 3] for s in "LR") - .1) * scale * .5 if name == "Jump" else 0
            grip(pose)
            root = grounded(pose, .47, off)
            frames.append((t, pose, root + [now["Body"][0, 3] * scale, 0, (now["Body"][2, 3] - .02) * scale], None))
        yield name, "Quaternius, CC0", frames
        if name == "Walk":
            calm = [(t, calmer(pose, CALM)) for t, pose, *_ in frames]
            frames = [(t, pose, grounded(pose, .47), None) for t, pose in calm]
            speed = ground_speed(frames)
        if name in ("Walk", "Idle"):
            ours = []
            for t, pose, root, _ in frames:
                pose = dict(pose)
                if name == "Walk":
                    staff_walk(pose, root, t, length, speed)
                else:
                    hold(pose, root, np.array([-.155, STAFF_HOLD * STAFF_SIZE, .085]))
                ours.append((t, pose, root, None))
            yield f"{name}_Staff", "body from Quaternius, CC0; arm and staff ours", ours
            yield f"Carry_{name}", "body from Quaternius, CC0; arms ours", [(t, *poses.carry(p, r)) for t, p, r, _ in frames]
        if name == "Run":
            yield "Panic", "body from Quaternius, CC0; arms ours", [(t, *poses.flail(p, r, t, length)) for t, p, r, _ in frames]
    for name, make, length in (("Cast_Staff", poses.cast, 1.3), ("Pray_Staff", poses.pray, 2)):
        yield name, "ours", [(t, *make(t), None) for t in np.linspace(0, length, round(length * FPS) + 1)]
    yield "Pedal_Staff", "ours", [(t, *poses.seated(t)) for t in np.linspace(0, .4, 11)]
    for name, (keys, how) in poses.MOTIONS.items():
        yield name, "ours", poses.act(keys, **how)


def picture(w, image):
    data = io.BytesIO()
    image.save(data, "JPEG", quality=88)
    i = w.add("images", {"mimeType": "image/jpeg", "bufferView": w.view(data.getvalue())})
    t = w.add("textures", {"source": i})
    return w.add("materials", {"pbrMetallicRoughness": {"baseColorTexture": {"index": t}, "metallicFactor": 0,
                                                       "roughnessFactor": .75}, "doubleSided": True})


def mesh(w, name, points, normals, uvs, triangles, material, skin=None):
    a = {"POSITION": w.array(points, "<f4", "VEC3", bounds=True), "NORMAL": w.array(normals, "<f4", "VEC3"),
         "TEXCOORD_0": w.array(uvs, "<f4", "VEC2")}
    if skin is not None:
        top = np.argsort(-skin, 1)[:, :4]
        value = np.take_along_axis(skin, top, 1)
        value = value / value.sum(1, keepdims=True)
        a["JOINTS_0"] = w.array(np.where(value > 0, top, 0), "u1", "VEC4")
        a["WEIGHTS_0"] = w.array(value, "<f4", "VEC4")
    return w.add("meshes", {"name": name, "primitives": [{"attributes": a, "indices": w.array(triangles, "<u4", "SCALAR"),
                                                          "material": material}]})


def main(shaman, staff, witch, out, review=None):
    review = json.loads(Path(review).read_text())["poses"] if review else {}
    w = rig.Writer()
    body = list(parts(rig.Glb(shaman)))
    sheet, spots = atlas([p[5] for p in body])
    uvs, triangles, count = [], [], 0
    for k, (_, points, _, uv, tris, _) in enumerate(body):
        x, y, n = spots[k]
        uvs.append((np.array([x, y]) + .5 + np.clip(uv, 0, 1) * (n - 1)) / sheet.size)
        triangles.append(tris + count)
        count += len(points)
    skin = np.concatenate([weights(p[0], p[1]) for p in body])
    names = BODY.names
    person = mesh(w, "Shaman", np.concatenate([p[1] for p in body]), np.concatenate([p[2] for p in body]),
                  np.concatenate(uvs), np.concatenate(triangles), picture(w, sheet), skin)
    _, points, normals, uv, tris, look = next(parts(rig.Glb(staff)))
    near = points[np.abs(points[:, 1] - STAFF_HOLD) < .015]
    middle = (near.min(0) + near.max(0)) / 2
    stick = mesh(w, "Staff", (points - [middle[0], STAFF_HOLD, middle[2]]) * STAFF_SIZE, normals, uv, tris,
                 picture(w, look.resize((512, 512), Image.LANCZOS)))
    for n in names:
        p = BODY.parent[n]
        w.add("nodes", {"name": n, "translation": (BODY.rest[n] - (BODY.rest[p] if p else 0)).tolist()})
    for i, n in enumerate(names):
        kids = [k for k, c in enumerate(names) if BODY.parent[c] == n]
        if kids:
            w.doc["nodes"][i]["children"] = kids
    w.doc["nodes"][names.index("Staff")]["rotation"] = rig.to_quaternion(rig.turn((1, 0, 0), 90)).tolist()
    w.doc["nodes"][names.index("Staff")]["mesh"] = stick
    binds = np.tile(np.eye(4), (len(names), 1, 1))
    binds[:, :3, 3] = [-BODY.rest[n] for n in names]
    s = w.add("skins", {"joints": list(range(len(names))), "skeleton": 0,
                        "inverseBindMatrices": w.array(binds.transpose(0, 2, 1).reshape(-1, 16), "<f4", "MAT4")})
    w.doc["scenes"][0]["nodes"] = [0, w.add("nodes", {"name": "Shaman", "mesh": person, "skin": s})]
    for name, origin, frames in clips(rig.Clips(rig.Glb(witch))):
        frames = poses.corrected(frames, review.get(name, {}).get("keys"), name in poses.LOOPS)
        times = w.array([f[0] for f in frames], "<f4", "SCALAR", bounds=True)
        extras = {"origin": origin, "speed": round(ground_speed(frames), 3) if name.startswith(("Walk", "Run", "Carry_Walk", "Panic")) else 0}
        if name in poses.LIST:
            extras.update(zip(("title", "game", "who", "what", "once", "look"), poses.LIST[name]))
            extras.update(keys=poses.key_times(name, frames), loop=name in poses.LOOPS)
        clip = {"name": name, "extras": extras, "samplers": [], "channels": []}

        def track(joint, path, values, shape):
            clip["samplers"].append({"input": times, "output": w.array(values, "<f4", shape)})
            clip["channels"].append({"sampler": len(clip["samplers"]) - 1, "target": {"node": names.index(joint), "path": path}})

        track("Hips", "translation", [f[2] for f in frames], "VEC3")
        if any(f[3] is not None for f in frames):
            track("Staff", "translation", [GRIP - BODY.rest["Hand.R"] if f[3] is None else f[3] for f in frames], "VEC3")
        turns = {n: [] for n in names}
        for _, pose, *_ in frames:
            for n, m in BODY.local(pose).items():
                q = rig.to_quaternion(m)
                turns[n].append(-q if turns[n] and turns[n][-1] @ q < 0 else q)
        for n in names:
            track(n, "rotation", turns[n], "VEC4")
        w.add("animations", clip)
        print(name, origin, f"{frames[-1][0]:.2f}s", "hips", np.round(frames[0][2], 3))
    w.save(out)


if __name__ == "__main__":
    main(*sys.argv[1:])

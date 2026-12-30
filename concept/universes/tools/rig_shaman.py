"""Rig Universe A's Shaman and her staff: python3 rig_shaman.py <shaman.glb> <staff.glb> <witch.gltf> <out.glb>

witch.gltf is one of the game's CC0 characters (Quaternius): its 17 clips are moved onto our skeleton.
"""
import io
import sys

import numpy as np
from PIL import Image

import unit_rig as rig

FPS = 24
JOINTS = {"Hips": (None, (0, .47, 0)), "Spine": ("Hips", (0, .52, 0)), "Chest": ("Spine", (0, .585, 0)),
          "Neck": ("Chest", (0, .675, 0)), "Head": ("Neck", (0, .715, 0))}
for side, x in (("L", 1), ("R", -1)):
    JOINTS.update({
        f"UpperArm.{side}": ("Chest", (.068*x, .648, -.004)), f"LowerArm.{side}": (f"UpperArm.{side}", (.148*x, .646, -.008)),
        f"Hand.{side}": (f"LowerArm.{side}", (.222*x, .643, .002)), f"Fingers.{side}": (f"Hand.{side}", (.256*x, .641, .012)),
        f"UpperLeg.{side}": ("Hips", (.047*x, .45, .008)), f"LowerLeg.{side}": (f"UpperLeg.{side}", (.05*x, .225, .004)),
        f"Foot.{side}": (f"LowerLeg.{side}", (.052*x, .05, -.012))})
GRIP = np.array([-.246, .622, .01])
JOINTS["Staff"] = ("Hand.R", GRIP)
BODY = rig.Skeleton(JOINTS)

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

STAFF_SIZE, STAFF_HOLD = 1.02, .56
CALM = .72
SOLES = {"Foot": .05, "LowerLeg": .035, "Hips": .075, "Head": .09, "Chest": .07, "Hand": .015, "LowerArm": .02}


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


def grounded(pose, height, off=0):
    """The hips' place that puts the lowest point of the body `off` above the ground."""
    at = BODY.place(pose, (0, height, 0))
    low = min(p[1] - SOLES[n.split(".")[0]] for n, p in at.items() if n.split(".")[0] in SOLES)
    toes = min((at[f"Foot.{s}"] + pose[f"Foot.{s}"] @ np.array([0, -.045, .08]))[1] for s in "LR")
    return np.array([0, height - min(low, toes) + off, 0])


def grip(pose):
    for s, x in (("L", 1), ("R", -1)):
        pose[f"Fingers.{s}"] = pose[f"Hand.{s}"] @ rig.turn((0, 0, 1), -x * (95 if s == "R" else 15))
    pose["Staff"] = pose["Hand.R"] @ rig.turn((1, 0, 0), 90)


def hold(pose, root, at, up=(0, 1, 0), elbow=(-.6, -.6, -.6)):
    """Put the staff's grip at a place, the staff along `up`, the right arm following."""
    up = rig.unit(up)
    shoulder = BODY.place(pose, root)["UpperArm.R"]
    ahead = rig.unit((at - shoulder) - up * ((at - shoulder) @ up))
    hand = rig.frame(ahead, up) @ rig.frame((-1, 0, 0), (0, 0, 1)).T
    BODY.reach(pose, root, ("UpperArm.R", "LowerArm.R", "Hand.R"), at - hand @ (GRIP - BODY.rest["Hand.R"]), np.array(elbow))
    pose["Hand.R"] = hand
    grip(pose)


def touch(pose, root, at, palm, elbow=(.6, -.6, -.6)):
    """Bring the left hand to a place."""
    BODY.reach(pose, root, ("UpperArm.L", "LowerArm.L", "Hand.L"), np.array(at), np.array(elbow))
    pose["Hand.L"] = pose["LowerArm.L"] @ rig.turn((0, 0, 1), palm)
    grip(pose)


def stand(pose, root, feet, pitch=(0, 0)):
    """Bend the legs so that the ankles are at `feet` (left, right)."""
    for s, foot, p in zip("LR", feet, pitch):
        BODY.reach(pose, root, (f"UpperLeg.{s}", f"LowerLeg.{s}", f"Foot.{s}"), np.array(foot), np.array([.15 if s == "L" else -.15, 0, 1]))
        pose[f"Foot.{s}"] = rig.turn((1, 0, 0), p)


def lean(hips=0, chest=0, head=0, twist=0):
    pose = {n: np.eye(3) for n in BODY.names}
    pose["Hips"] = rig.turn((1, 0, 0), hips)
    pose["Spine"] = rig.turn((1, 0, 0), hips + chest / 2) @ rig.turn((0, 1, 0), twist / 2)
    pose["Chest"] = rig.turn((1, 0, 0), hips + chest) @ rig.turn((0, 1, 0), twist)
    pose["Neck"] = rig.turn((1, 0, 0), hips + chest + head / 2) @ rig.turn((0, 1, 0), twist / 2)
    pose["Head"] = rig.turn((1, 0, 0), hips + chest + head)
    return pose


def keyed(keys, t):
    """Values between keys {time: [numbers]}, easing in and out."""
    times = sorted(keys)
    k = int(np.clip(np.searchsorted(times, t) - 1, 0, len(times) - 2))
    f = float(rig.smooth(times[k], times[k + 1], t))
    return np.array(keys[times[k]], float) * (1 - f) + np.array(keys[times[k + 1]], float) * f


FEET = [(.055, .05, .0), (-.055, .05, -.01)]


def pray(t):
    breath = np.sin(t * np.pi) * .5 + .5
    pose, root = lean(6, 12 + 3*breath, 24 + 4*breath), np.array([0, .285, 0])
    stand(pose, root, [(.06, .05, .15), (-.055, .05, -.15)], (0, 75))
    hold(pose, root, np.array([-.09, .43, .16]))
    touch(pose, root, (.02, .40, .165), 0)
    return pose, root


def cast(t):
    #      time  hips   jump  lean head  staff x, y, z      up x, y, z     left hand x, y, z
    keys = {0:   [.462, 0,    0,  0,    -.15, .55, .09,     0, 1, .05,     .13, .47, .04],
            .28: [.385, 0,    14, 6,    -.13, .47, .12,     .1, 1, .25,    .10, .46, .13],
            .55: [.470, .13,  -9, -16,  -.12, .97, .05,     .1, 1, -.35,   .13, .97, .05],
            .72: [.470, .09,  -6, -12,  -.12, .95, .08,     .1, 1, -.15,   .13, .95, .08],
            .92: [.400, 0,    16, -6,   -.09, .56, .17,     .05, .55, .9,  .09, .60, .17],
            1.05: [.410, 0,   14, -4,   -.09, .56, .17,     .05, .6, .85,  .09, .60, .17],
            1.3: [.462, 0,    0,  0,    -.15, .55, .09,     0, 1, .05,     .13, .47, .04]}
    v = keyed(keys, t)
    drop = v[0] - .47
    pose, root = lean(v[2] / 3, v[2], v[3]), np.array([0, v[0] + v[1], 0])
    toes = 45 * min(v[1] / .1, 1)
    stand(pose, root, [np.add(f, (0, v[1] * 1.0 + .02 * (toes > 0), 0)) for f in FEET], (toes, toes))
    up = np.array([0, drop + v[1] if v[5] < .8 else 0, 0])
    hold(pose, root, v[4:7] + up * .5, v[7:10])
    touch(pose, root, v[10:13] + up * .5, 0)
    return pose, root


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
    places = [BODY.place(pose, root) for _, pose, root in frames]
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
    """Every clip: name, where it comes from, and its poses."""
    scale = BODY.rest["Hips"][1] / 1.01
    for name in theirs.names:
        tracks, length = theirs.tracks(name), theirs.length(name)
        frames = []
        for t in np.linspace(0, length, round(length * FPS) + 1):
            pose, now = rig.retarget(BODY, theirs, tracks, t, SAME, LIMBS)
            off = max(0, min(now[f"Foot.{s}"][1, 3] for s in "LR") - .1) * scale * .5 if name == "Jump" else 0
            grip(pose)
            root = grounded(pose, .47, off)
            frames.append((t, pose, root + [now["Body"][0, 3] * scale, 0, (now["Body"][2, 3] - .02) * scale]))
        yield name, "Quaternius, CC0", frames
        if name == "Walk":
            calm = [(t, calmer(pose, CALM)) for t, pose, _ in frames]
            frames = [(t, pose, grounded(pose, .47)) for t, pose in calm]
            speed = ground_speed(frames)
        if name in ("Walk", "Idle"):
            ours = []
            for t, pose, root in frames:
                pose = dict(pose)
                if name == "Walk":
                    staff_walk(pose, root, t, length, speed)
                else:
                    hold(pose, root, np.array([-.155, STAFF_HOLD * STAFF_SIZE, .085]))
                ours.append((t, pose, root))
            yield f"{name}_Staff", "body from Quaternius, CC0; arm and staff ours", ours
    for name, make, length in (("Cast_Staff", cast, 1.3), ("Pray_Staff", pray, 2)):
        yield name, "ours", [(t, *make(t)) for t in np.linspace(0, length, round(length * FPS) + 1)]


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


def main(shaman, staff, witch, out):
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
        times = w.array([f[0] for f in frames], "<f4", "SCALAR", bounds=True)
        clip = {"name": name, "extras": {"origin": origin, "speed": round(ground_speed(frames), 3) if name.startswith(("Walk", "Run")) else 0}, "samplers": [], "channels": []}

        def track(joint, path, values, shape):
            clip["samplers"].append({"input": times, "output": w.array(values, "<f4", shape)})
            clip["channels"].append({"sampler": len(clip["samplers"]) - 1, "target": {"node": names.index(joint), "path": path}})

        track("Hips", "translation", [f[2] for f in frames], "VEC3")
        turns = {n: [] for n in names}
        for _, pose, _ in frames:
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

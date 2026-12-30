"""Rig a unit in a T-pose: read and write GLB, move another skeleton's clips onto ours, solve arms and legs.

Every joint rests with its axes along the world's (Y up, facing +Z), so a pose is one world rotation per joint.
"""
import base64
import json
import struct
from pathlib import Path

import numpy as np

TYPES = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}
WIDTH = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def unit(v):
    return np.asarray(v, float) / np.linalg.norm(v)


def turn(axis, degrees):
    """Rotation matrix about an axis."""
    x, y, z = unit(axis)
    k = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    a = np.radians(degrees)
    return np.eye(3) + np.sin(a) * k + (1 - np.cos(a)) * k @ k


def between(a, b):
    """The smallest rotation that takes direction a to direction b."""
    a, b = unit(a), unit(b)
    axis = np.cross(a, b)
    if np.linalg.norm(axis) < 1e-9:
        return np.eye(3) if a @ b > 0 else turn(np.cross(a, [0.3, 0.5, 0.8]), 180)
    return turn(axis, np.degrees(np.arctan2(np.linalg.norm(axis), a @ b)))


def frame(along, side):
    """Axes built on a direction and a rough side direction."""
    x = unit(along)
    z = unit(np.cross(x, side))
    return np.stack([x, np.cross(z, x), z], 1)


def to_matrix(q):
    x, y, z, w = unit(q)
    return np.array([[1 - 2*(y*y + z*z), 2*(x*y - z*w), 2*(x*z + y*w)],
                     [2*(x*y + z*w), 1 - 2*(x*x + z*z), 2*(y*z - x*w)],
                     [2*(x*z - y*w), 2*(y*z + x*w), 1 - 2*(x*x + y*y)]])


def to_quaternion(m):
    k = np.array([[m[0, 0] - m[1, 1] - m[2, 2], 0, 0, 0],
                  [m[0, 1] + m[1, 0], m[1, 1] - m[0, 0] - m[2, 2], 0, 0],
                  [m[0, 2] + m[2, 0], m[1, 2] + m[2, 1], m[2, 2] - m[0, 0] - m[1, 1], 0],
                  [m[2, 1] - m[1, 2], m[0, 2] - m[2, 0], m[1, 0] - m[0, 1], np.trace(m)]])
    return np.linalg.eigh(k)[1][:, -1]


def part_of(m, amount):
    """A share of a rotation."""
    x, y, z, w = to_quaternion(m)
    if w < 0:
        x, y, z, w = -x, -y, -z, -w
    size = np.linalg.norm([x, y, z])
    return np.eye(3) if size < 1e-9 else turn((x, y, z), np.degrees(2 * np.arctan2(size, w)) * amount)


def smooth(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


class Skeleton:
    """Joints as {name: (parent, position)}, parents first."""

    def __init__(self, joints):
        self.names = list(joints)
        self.parent = {n: p for n, (p, _) in joints.items()}
        self.rest = {n: np.array(at, float) for n, (_, at) in joints.items()}

    def place(self, pose, root):
        """World position of every joint, for a pose {joint: world rotation}."""
        at = {}
        for n in self.names:
            p = self.parent[n]
            at[n] = np.array(root, float) if p is None else at[p] + pose[p] @ (self.rest[n] - self.rest[p])
        return at

    def local(self, pose):
        return {n: pose[n] if self.parent[n] is None else pose[self.parent[n]].T @ pose[n] for n in self.names}

    def reach(self, pose, root, joints, target, towards):
        """Bend an arm or a leg (three joints) so that the last one is at target, the middle one going `towards`."""
        a, b, c = joints
        rest_bend = {"Arm": (0, 0, -1), "Leg": (0, 0, 1)}[b[5:8]]
        start = self.place(pose, root)[a]
        l1, l2 = np.linalg.norm(self.rest[b] - self.rest[a]), np.linalg.norm(self.rest[c] - self.rest[b])
        way = np.asarray(target, float) - start
        far = np.clip(np.linalg.norm(way), abs(l1 - l2) + 1e-4, (l1 + l2) * .999)
        way = unit(way)
        out = unit(np.asarray(towards, float) - way * (way @ towards))
        along = (l1*l1 - l2*l2 + far*far) / (2 * far)
        middle = start + way * along + out * np.sqrt(max(l1*l1 - along*along, 0))
        end = start + way * far
        for joint, p, q in ((a, start, middle), (b, middle, end)):
            child = b if joint == a else c
            pose[joint] = frame(q - p, out) @ frame(self.rest[child] - self.rest[joint], rest_bend).T


class Glb:
    """A glTF file, .glb or .gltf with its data inside."""

    def __init__(self, path):
        raw = Path(path).read_bytes()
        if raw[:4] == b"glTF":
            n = struct.unpack("<I", raw[12:16])[0]
            self.doc, self.data = json.loads(raw[20:20 + n]), [raw[28 + n:]]
        else:
            self.doc = json.loads(raw)
            self.data = [base64.b64decode(b["uri"].split(",", 1)[1]) for b in self.doc["buffers"]]

    def view(self, i):
        v = self.doc["bufferViews"][i]
        o = v.get("byteOffset", 0)
        return self.data[v["buffer"]][o:o + v["byteLength"]]

    def array(self, i):
        a = self.doc["accessors"][i]
        kind, width = np.dtype(TYPES[a["componentType"]]), WIDTH[a["type"]]
        step = self.doc["bufferViews"][a["bufferView"]].get("byteStride", kind.itemsize * width)
        raw = np.frombuffer(self.view(a["bufferView"]), "u1")
        at = a.get("byteOffset", 0) + step * np.arange(a["count"])[:, None] + np.arange(kind.itemsize * width)
        return raw[at].copy().view(kind).reshape(a["count"], width)


class Clips:
    """The animations of a rigged file, as world rotations and positions."""

    def __init__(self, glb):
        doc = glb.doc
        self.glb, self.nodes = glb, doc["nodes"]
        self.up = {c: i for i, n in enumerate(self.nodes) for c in n.get("children", [])}
        skin = doc["skins"][0]
        binds = glb.array(skin["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1)
        self.joints = {self.nodes[j]["name"]: j for j in skin["joints"]}
        self.rest = {self.nodes[j]["name"]: np.linalg.inv(b) for j, b in zip(skin["joints"], binds)}
        self.names = [a["name"] for a in doc["animations"]]

    def tracks(self, name):
        a = self.glb.doc["animations"][self.names.index(name)]
        read = lambda s: (self.glb.array(s["input"])[:, 0], self.glb.array(s["output"]))
        return {(c["target"]["node"], c["target"]["path"]): read(a["samplers"][c["sampler"]]) for c in a["channels"]}

    def length(self, name):
        return max(t[-1] for t, _ in self.tracks(name).values())

    def world(self, tracks, t):
        done = {}

        def value(i, path, default):
            if (i, path) not in tracks:
                return np.array(self.nodes[i].get(path, default), float)
            times, values = tracks[i, path]
            k = int(np.clip(np.searchsorted(times, t) - 1, 0, max(len(times) - 2, 0)))
            if len(times) == 1:
                return values[0]
            f = np.clip((t - times[k]) / (times[k + 1] - times[k]), 0, 1)
            b = -values[k + 1] if path == "rotation" and values[k] @ values[k + 1] < 0 else values[k + 1]
            return values[k] * (1 - f) + b * f

        def matrix(i):
            if i not in done:
                m = np.eye(4)
                m[:3, :3] = to_matrix(value(i, "rotation", (0, 0, 0, 1))) * value(i, "scale", (1, 1, 1))
                m[:3, 3] = value(i, "translation", (0, 0, 0))
                done[i] = matrix(self.up[i]) @ m if i in self.up else m
            return done[i]

        return {n: matrix(j) for n, j in self.joints.items()}


def straight(m):
    """The rotation of a matrix, its scale removed."""
    u, _, v = np.linalg.svd(m[:3, :3])
    return u @ v


def retarget(ours, clips, tracks, t, same, limbs):
    """Our pose at a time of their clip. `same`: {our joint: theirs}; `limbs`: {our joint: (our child, their child)}."""
    now, pose = clips.world(tracks, t), {}
    for n in ours.names:
        if n not in same:
            pose[n] = pose[ours.parent[n]]
            continue
        s = same[n]
        pose[n] = straight(now[s]) @ straight(clips.rest[s]).T
        if n in limbs:
            child, theirs = limbs[n]
            pose[n] = pose[n] @ between(ours.rest[child] - ours.rest[n],
                                        clips.rest[theirs][:3, 3] - clips.rest[s][:3, 3])
    return pose, now


class Writer:
    """Collects a GLB's arrays."""

    def __init__(self):
        self.doc = {"asset": {"version": "2.0", "generator": "unit_rig.py"}, "scene": 0, "scenes": [{"nodes": []}],
                    "nodes": [], "meshes": [], "accessors": [], "bufferViews": []}
        self.raw = b""

    def view(self, data):
        self.raw += b"\0" * (-len(self.raw) % 4)
        self.doc["bufferViews"].append({"buffer": 0, "byteOffset": len(self.raw), "byteLength": len(data)})
        self.raw += data
        return len(self.doc["bufferViews"]) - 1

    def array(self, values, kind, shape, bounds=False, normalized=False):
        code = {v: k for k, v in TYPES.items()}[kind]
        values = np.asarray(values).astype(kind)
        a = {"bufferView": self.view(values.tobytes()), "componentType": code, "count": len(values), "type": shape}
        if bounds:
            flat = values.reshape(len(values), -1)
            a.update(min=flat.min(0).tolist(), max=flat.max(0).tolist())
        if normalized:
            a["normalized"] = True
        self.doc["accessors"].append(a)
        return len(self.doc["accessors"]) - 1

    def add(self, key, item):
        self.doc.setdefault(key, []).append(item)
        return len(self.doc[key]) - 1

    def save(self, path):
        self.raw += b"\0" * (-len(self.raw) % 4)
        self.doc["buffers"] = [{"byteLength": len(self.raw)}]
        head = json.dumps(self.doc, separators=(",", ":")).encode()
        head += b" " * (-len(head) % 4)
        with open(path, "wb") as f:
            f.write(struct.pack("<4sIII4s", b"glTF", 2, 28 + len(head) + len(self.raw), len(head), b"JSON") + head
                    + struct.pack("<I4s", len(self.raw), b"BIN\0") + self.raw)

"""python3 -m unittest discover concept/universes/tools"""

import json
import math
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_game_glb
import kit

DRUM = {"axis": (0, 0), "radius": .5, "head": .4, "base": 0, "wall": .6, "peak": 1}
SLOPE = ((0, 0, -.5), (0, .5, -.3), (.3, 0, -.5))


def box(size=.5, material="Clay"):
    """A closed box standing on the ground, outward triangles."""
    p = [(x * size, y * size, z * size) for y in (0, 1) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    quads = ((0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0))
    return [((p[q[0]], p[q[i]], p[q[i + 1]]), material) for q in quads for i in (1, 2)]


def valid():
    return box() + box(.2, "Tribe")


class Placement(unittest.TestCase):
    def test_file_is_a_mirror_and_keeps_triangles_facing_out(self):
        facing_viewer = ((0, 0, 0), (1, 0, 0), (0, 0, 1))
        self.assertEqual(kit.normal(facing_viewer), (0, -1, 0))
        self.assertEqual(kit.normal(kit.file_triangle(facing_viewer, 1, 0, (0, 0))), (0, 0, -1))

    def test_door_goes_to_the_middle_only_as_far_as_the_walls_allow(self):
        walls = [(-1, -1, 0), (1, 1, 0)]
        self.assertEqual(kit.fit(walls, (-.3, -1, 0), 1, 0, 1.5, -1.2), (.3, -.19999999999999996))
        self.assertAlmostEqual(kit.fit(walls, (-.3, -1, 0), 1, 0, 1.1, 0)[0], .1)

    def test_turning_brings_a_front_left_door_towards_the_middle(self):
        self.assertGreater(kit.turned((-.2, -.3, 0), 15)[0], -.2)


class Texture(unittest.TestCase):
    def test_uvs_stay_in_the_tile_and_keep_the_pattern(self):
        for shift in (0, .37, -5.2):
            uvs = [(shift, shift), (shift + .4, shift), (shift, shift + .4)]
            out = kit.into_tile(uvs, kit.REPEAT["Thatch"])
            self.assertTrue(all(0 <= v <= 1 for uv in out for v in uv))
            for axis, step in enumerate(kit.REPEAT["Thatch"]):
                moved = (out[0][axis] - uvs[0][axis]) / step
                self.assertAlmostEqual(moved, round(moved), 6)

    def test_a_triangle_larger_than_a_tile_is_shrunk(self):
        out = kit.into_tile([(0, 0), (3, 0), (0, 3)], None)
        self.assertAlmostEqual(kit.uv_double_area(out), 1)

    def test_straw_runs_down_the_slope(self):
        top, low = (0, .9, -.1), (0, .6, -.4)
        (u0, v0), (u1, v1), _ = kit.round_uvs((top, low, (.1, .6, -.4)), (0, 0), .5, 1)
        self.assertAlmostEqual(u0, u1)
        self.assertGreater(v0, v1)

    def test_a_room_upstairs_keeps_its_own_drum(self):
        low = {"axis": (-.5, 0), "base": 0, "peak": 1}
        high = {"axis": (0, 0), "base": .9, "peak": 1.8}
        self.assertIs(kit.nearest_drum([low, high], (-.4, 1.6, 0)), high)
        self.assertIs(kit.nearest_drum([low, high], (-.4, .5, 0)), low)

    def test_no_material_collapses_a_triangle(self):
        for material in kit.MATERIALS:
            for t in (SLOPE, ((0, 1, 0), (0, 1, .2), (.2, 1, 0))):
                self.assertGreater(kit.uv_double_area(kit.material_uvs(t, material, [DRUM])), 1e-4)


class Order(unittest.TestCase):
    def test_keeps_every_triangle_and_groups_neighbours(self):
        near, far = box(), [(tuple((x + 9, y, z) for x, y, z in t), m) for t, m in box()]
        mixed = [t for pair in zip(near, far) for t in pair]
        out = kit.neighbours_together(mixed, 12)
        self.assertCountEqual(out, mixed)
        self.assertEqual(len({t[0][0][0] > 4 for t in out[:12]}), 1)


class Scaffold(unittest.TestCase):
    def test_stays_in_the_drum_and_off_the_door(self):
        whole = kit.drum_frame(DRUM, [])
        self.assertTrue(all(math.hypot(p[0], p[2]) < DRUM["radius"] and p[1] < DRUM["peak"] for t, _ in whole for p in t))
        self.assertEqual(len(whole) - len(kit.drum_frame(DRUM, [], {"at": (0, -.5), "half": .2})), 12)

    def test_no_post_stands_in_the_next_drum(self):
        other = {**DRUM, "axis": (.6, 0)}
        self.assertLess(len(kit.drum_frame(DRUM, [other])), len(kit.drum_frame(DRUM, [])))


class File(unittest.TestCase):
    def faults(self, body, edit=lambda doc: None, **limits):
        raw = kit.glb(body, kit.drum_frame(DRUM, []), [DRUM])
        size = struct.unpack_from("<I", raw, 12)[0]
        doc = json.loads(raw[20:20 + size])
        edit(doc)
        text = json.dumps(doc).encode()
        text += b" " * (-len(text) % 4)
        blob = raw[20 + size:]
        raw = struct.pack("<IIIII", 0x46546C67, 2, 20 + len(text) + len(blob), len(text), 0x4E4F534A) + text + blob
        return " / ".join(check_game_glb.check(raw, **limits)[0])

    def test_what_is_written_passes(self):
        self.assertEqual(self.faults(valid()), "")

    def test_each_broken_rule_is_reported(self):
        reversed_one = [(valid()[0][0][::-1], "Clay")]
        flat = [(((0, 0, 0), (1e-5, 0, 0), (0, 1e-5, 0)), "Clay")]
        self.assertIn("outside the footprint", self.faults(box(1.4) + box(.2, "Tribe")))
        self.assertIn("height", self.faults(valid() + [(tuple((x, y + 3, z) for x, y, z in SLOPE), "Clay")]))
        self.assertIn("Tribe", self.faults(box()))
        self.assertIn("more than 10", self.faults(valid(), max_triangles=10))
        self.assertIn("degenerate", self.faults(valid() + flat))
        self.assertEqual(self.faults(valid() + reversed_one), "", "a flipped face is valid alone: look at the renders")

    def test_door_and_chimney_are_marked_once_and_checked(self):
        raw = kit.glb(valid(), kit.drum_frame(DRUM, []), [DRUM])
        once = kit.marked(raw, (.1, -.9), [DRUM])
        faults, facts = check_game_glb.check(once)
        self.assertEqual((list(faults), facts["door"]), ([], [.1, 0, -.9]))
        self.assertEqual(kit.marked(kit.marked(raw, (.5, -.5), [DRUM]), (.1, -.9), [DRUM]), once)
        self.assertIn("door side", " / ".join(check_game_glb.check(kit.marked(raw, (0, .5), [DRUM]))[0]))

    def test_document_rules(self):
        self.assertIn("no mesh named Body", self.faults(valid(), lambda d: d["meshes"][0].update(name="Other")))
        self.assertIn("atlas", self.faults(valid(), lambda d: d["images"][0].update(uri="other.png")))
        self.assertIn("materials", self.faults(valid(), lambda d: d["materials"].reverse()))
        self.assertIn("transform", self.faults(valid(), lambda d: d["nodes"][0].update(scale=[2, 2, 2])))
        self.assertIn("tile", self.faults(valid(), lambda d: d["meshes"][0]["primitives"][0].update(material=5)))


if __name__ == "__main__":
    unittest.main()

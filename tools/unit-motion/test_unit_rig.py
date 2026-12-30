import tempfile
import unittest
from pathlib import Path

import numpy as np

import unit_rig as rig

ARM = rig.Skeleton({"Chest": (None, (0, 1, 0)), "UpperArm.R": ("Chest", (-.1, 1, 0)),
                    "LowerArm.R": ("UpperArm.R", (-.3, 1, 0)), "Hand.R": ("LowerArm.R", (-.5, 1, 0))})
JOINTS = ("UpperArm.R", "LowerArm.R", "Hand.R")


def still():
    return {n: np.eye(3) for n in ARM.names}


class Rotations(unittest.TestCase):
    def test_quaternions_come_back(self):
        for axis, angle in (((1, 0, 0), 30), ((1, 2, 3), 170), ((0, 0, 1), 180)):
            m = rig.turn(axis, angle)
            np.testing.assert_allclose(rig.to_matrix(rig.to_quaternion(m)), m, atol=1e-9)

    def test_part_of_a_rotation(self):
        for angle in (80, -80, 0):
            np.testing.assert_allclose(rig.part_of(rig.turn((0, 1, 0), angle), .5), rig.turn((0, 1, 0), angle / 2), atol=1e-9)

    def test_between_takes_one_direction_to_the_other(self):
        for a, b in (((1, 0, 0), (0, 1, 0)), ((0, 0, 1), (0, 0, -1)), ((1, 1, 0), (2, 2, 0))):
            np.testing.assert_allclose(rig.between(a, b) @ rig.unit(a), rig.unit(b), atol=1e-9)


class Reach(unittest.TestCase):
    def test_hand_gets_to_the_target_with_the_elbow_on_its_side(self):
        pose, target = still(), np.array([-.2, .8, .15])
        ARM.reach(pose, (0, 1, 0), JOINTS, target, (-1, -1, 0))
        at = ARM.place(pose, (0, 1, 0))
        np.testing.assert_allclose(at["Hand.R"], target, atol=1e-6)
        self.assertLess(at["LowerArm.R"][0], (at["UpperArm.R"][0] + target[0]) / 2)

    def test_bones_keep_their_length_when_the_target_is_too_far(self):
        pose = still()
        ARM.reach(pose, (0, 1, 0), JOINTS, (-3, 1, 0), (0, 0, -1))
        at = ARM.place(pose, (0, 1, 0))
        self.assertAlmostEqual(np.linalg.norm(at["Hand.R"] - at["LowerArm.R"]), .2)
        self.assertAlmostEqual(np.linalg.norm(at["LowerArm.R"] - at["UpperArm.R"]), .2)

    def test_the_rest_pose_is_no_rotation(self):
        pose = still()
        ARM.reach(pose, (0, 1, 0), JOINTS, (-.4999, 1, 0), (0, 0, -1))
        np.testing.assert_allclose(pose["UpperArm.R"], np.eye(3), atol=.05)


class Files(unittest.TestCase):
    def test_arrays_come_back_from_a_written_file(self):
        w = rig.Writer()
        a = w.array([[1, 2, 3], [4, 5, 6]], "<f4", "VEC3", bounds=True)
        b = w.array([1, 2, 3], "u1", "SCALAR")
        c = w.array([7, 8], "<u2", "SCALAR")
        with tempfile.TemporaryDirectory() as d:
            w.save(Path(d) / "x.glb")
            g = rig.Glb(Path(d) / "x.glb")
        self.assertEqual(g.array(a).tolist(), [[1, 2, 3], [4, 5, 6]])
        self.assertEqual(g.array(b).ravel().tolist() + g.array(c).ravel().tolist(), [1, 2, 3, 7, 8])
        self.assertEqual(g.doc["accessors"][a]["max"], [4, 5, 6])


if __name__ == "__main__":
    unittest.main()

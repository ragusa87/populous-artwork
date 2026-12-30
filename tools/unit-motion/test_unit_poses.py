import unittest

import numpy as np

import unit_poses as poses
import unit_rig as rig


class Motions(unittest.TestCase):
    def test_every_motion_is_listed_and_every_loop_closes(self):
        self.assertLessEqual(set(poses.MOTIONS), set(poses.LIST))
        for name, (keys, how) in poses.MOTIONS.items():
            frames = poses.act(keys, **how)
            self.assertAlmostEqual(frames[-1][0], max(keys), msg=name)
            self.assertTrue(all(np.isfinite(f[2]).all() and np.isfinite(f[1]["Hand.R"]).all() for f in frames), name)
            if name in poses.LOOPS:
                for joint in poses.BODY.names:
                    np.testing.assert_allclose(frames[0][1][joint], frames[-1][1][joint], atol=1e-6, err_msg=name)

    def test_no_foot_goes_through_the_ground(self):
        for name, (keys, how) in poses.MOTIONS.items():
            for t, pose, root, _ in poses.act(keys, **how):
                at = poses.BODY.place(pose, root)
                self.assertGreater(min(at["Foot.L"][1], at["Foot.R"][1]), .02, f"{name} at {t:.2f}")

    def test_an_unknown_number_is_refused(self):
        with self.assertRaises(ValueError):
            poses.fill({0: dict(hop=1)})

    def test_flow_passes_through_its_values_and_not_beyond(self):
        y = [poses.flow([0, 1, 2], [[0], [1], [1]], t, False)[0] for t in np.linspace(0, 2, 41)]
        self.assertAlmostEqual(y[20], 1)
        self.assertLessEqual(max(y), 1 + 1e-9)


class Corrections(unittest.TestCase):
    def setUp(self):
        keys, how = poses.MOTIONS["Kick_Staff"]
        self.frames = poses.act(keys, **how)

    def test_none_changes_nothing(self):
        same = poses.corrected(self.frames, [dict(t=0), dict(t=.8)], False)
        for a, b in zip(self.frames, same):
            np.testing.assert_allclose(a[1]["Head"], b[1]["Head"], atol=1e-9)
            np.testing.assert_allclose(a[2], b[2], atol=1e-9)

    def test_a_key_is_met_and_fades_away(self):
        middle = self.frames[8][0]
        new = poses.corrected(self.frames, [dict(t=0), dict(t=middle, turn={"Head": [0, 40, 0]}, hips=[0, .5, 0]), dict(t=.8)], False)
        np.testing.assert_allclose(poses.BODY.local(new[8][1])["Head"], rig.turn((0, 1, 0), 40), atol=1e-6)
        np.testing.assert_allclose(new[8][2], [0, .5, 0], atol=1e-6)
        np.testing.assert_allclose(new[-1][1]["Head"], self.frames[-1][1]["Head"], atol=1e-6)

    def test_a_loop_stays_closed(self):
        keys, how = poses.MOTIONS["Drown"]
        new = poses.corrected(poses.act(keys, **how), [dict(t=0, turn={"Head": [30, 0, 0]}), dict(t=.25)], True)
        np.testing.assert_allclose(new[0][1]["Head"], new[-1][1]["Head"], atol=1e-6)


if __name__ == "__main__":
    unittest.main()

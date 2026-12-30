"""The poses a unit needs, written for our skeleton: numbers at a few times, arms and legs solved from them.

Places are in the T-pose's space (feet on 0, head top near 1, facing +Z). Hands follow the chest as it leans.
"""
import numpy as np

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

STAFF_SIZE, STAFF_HOLD = 1.02, .56
SOLES = {"Foot": .05, "LowerLeg": .035, "Hips": .075, "Head": .09, "Chest": .07, "Hand": .015, "LowerArm": .02}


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


STAND = dict(x=0, y=.462, z=0, turn=(0, 0, 0), hips=0, chest=0, head=0, twist=0, look=0, free=0, air=0,
             lf=(.055, .05, 0), rf=(-.055, .05, -.01), lp=0, rp=0, lh=(.13, .5, .03), rh=(-.13, .5, .03),
             tool=(-.15, .55, .09), up=(0, 1, .05), loose=0, lie=(-.3, .025, 0), along=(0, 0, 1), two=-.1)


def flow(times, values, t, loop):
    """A smooth curve through values at times, that never goes past them."""
    times, values = np.array(times, float), np.array(values, float)
    if loop:
        span = times[-1] - times[0]
        times = np.concatenate([[times[-2] - span], times, [times[1] + span]])
        values = np.concatenate([values[-2:-1], values, values[1:2]])
    step = np.diff(times)[:, None]
    rise = np.diff(values, axis=0) / step
    slope = np.zeros_like(values)
    same = rise[:-1] * rise[1:] > 0
    slope[1:-1][same] = (2 * rise[:-1] * rise[1:])[same] / (rise[:-1] + rise[1:])[same]
    k = int(np.clip(np.searchsorted(times, t, "right") - 1, 0, len(times) - 2))
    h, f = step[k], (t - times[k]) / step[k]
    return ((1 + 2*f) * (1 - f)**2 * values[k] + f * (1 - f)**2 * h * slope[k]
            + f*f * (3 - 2*f) * values[k + 1] + f*f * (f - 1) * h * slope[k + 1])


def fill(keys):
    """Every number at every time: what a key leaves out stays as in the one before."""
    now, out = dict(STAND), {}
    for t, change in keys.items():
        unknown = set(change) - set(STAND)
        if unknown:
            raise ValueError(f"unknown: {unknown}")
        now = {**now, **change}
        out[t] = now
    return out


def solve(v, tool, planted, floor, two):
    """One pose from its numbers: {joint: world rotation}, the hips' place, the staff's place in the hand (None: held)."""
    n = {k: float(np.ravel(v[k])[0]) for k in ("hips", "chest", "head", "twist", "look", "free", "air", "lp", "rp", "loose", "two")}
    pose = lean(n["hips"], n["chest"], n["head"], n["twist"])
    pose["Head"] = pose["Head"] @ rig.turn((0, 1, 0), n["look"])
    root = np.array([float(np.ravel(v[k])[0]) for k in "xyz"])
    shift = n["free"] * (root - (0, .462, 0))
    stand(pose, root, [v["lf"] + shift, v["rf"] + shift], (n["lp"], n["rp"]))
    chest = BODY.place(pose, root)["Chest"]
    follow = lambda p: chest + pose["Chest"] @ (np.asarray(p, float) - BODY.rest["Chest"])
    side = lambda x: pose["Chest"] @ np.array([.7 * x, -.5, -.5])

    def hand(s, at, x):
        BODY.reach(pose, root, (f"UpperArm.{s}", f"LowerArm.{s}", f"Hand.{s}"), at, side(x))
        pose[f"Hand.{s}"] = pose[f"LowerArm.{s}"]

    if tool:
        at, up = (v["tool"], v["up"]) if planted else (follow(v["tool"]), pose["Chest"] @ v["up"])
        hold(pose, root, at, up, side(-1))
        if n["loose"] > 0:
            held = {k: pose[k] for k in ("UpperArm.R", "LowerArm.R", "Hand.R")}
            hand("R", follow(v["rh"]), -1)
            for k in held:
                pose[k] = held[k] @ rig.part_of(held[k].T @ pose[k], n["loose"])
    else:
        hand("R", follow(v["rh"]), -1)
    hand("L", at + rig.unit(up) * n["two"] if two else follow(v["lh"]), 1)
    grip(pose)
    rx, ry, rz = v["turn"]
    whole = rig.turn((0, 1, 0), ry) @ rig.turn((1, 0, 0), rx) @ rig.turn((0, 0, 1), rz)
    pose = {k: whole @ m for k, m in pose.items()}
    if floor:
        root = grounded(pose, root[1], n["air"]) + (root[0], 0, root[2])
    if n["loose"] == 0:
        return pose, root, None
    at = BODY.place(pose, root)
    place = at["Staff"] * (1 - n["loose"]) + v["lie"] * n["loose"]
    pose["Staff"] = pose["Staff"] @ rig.part_of(pose["Staff"].T @ rig.between((0, 1, 0), v["along"]), n["loose"])
    return pose, root, pose["Hand.R"].T @ (place - at["Hand.R"])


def act(keys, tool=False, planted=False, floor=False, two=False, loop=False):
    """Frames of a motion written as {time: {what changes}}; a loop ends as it began."""
    full = fill(keys)
    times = list(full)
    if loop:
        full[times[-1]] = full[times[0]] | {k: v for k, v in keys[times[-1]].items() if k == "turn"}
    tracks = {k: [np.ravel(full[t][k]) for t in times] for k in STAND}
    count = max(2, round(times[-1] * FPS))
    return [(t, *solve({k: flow(times, x, t, loop and k != "turn") for k, x in tracks.items()}, tool, planted, floor, two))
            for t in np.linspace(0, times[-1], count + 1)]


READY = dict(y=.445, lf=(.065, .05, .07), rf=(-.07, .05, -.08), hips=3, chest=5)
STAFF = dict(tool=True)
AXE = dict(tool=True, two=True, loop=True)
SIT = dict(y=.1, z=-.06, lf=(.06, .05, .2), rf=(-.06, .05, .2))
KNEEL = dict(y=.285, lf=(.06, .05, .15), rf=(-.055, .05, -.15), rp=75)
BOOK = dict(tool=(-.05, .56, .15), up=(.25, 1, -.35))
UPWARD = dict(lh=(.12, .8, .03), rh=(-.12, .8, .03))


def leap(**extra):
    return {0: {**extra}, .17: dict(y=.36, chest=16, head=6), .37: dict(y=.60, air=.13, free=1, lp=45, rp=45, chest=-6, head=-12, tool=(-.13, .72, .05), **UPWARD),
            .54: dict(y=.40, air=0, free=0, lp=0, rp=0, chest=14, head=0, tool=(-.15, .55, .09), lh=(.15, .55, .08), rh=(-.15, .55, .08)), .67: dict(y=.462, chest=0, lh=STAND["lh"], rh=STAND["rh"])}


MOTIONS = {
    "Fall_Staff": ({0: dict(), .12: dict(chest=-16, head=-16, y=.45, lh=(.18, .62, .06), rh=(-.18, .62, .06)),
                    .34: dict(turn=(-38, 0, 0), y=.33, z=-.08, chest=-4, head=10, free=.6, loose=1, lie=(-.27, .34, -.02), along=(-.12, .8, -.6), lh=(.21, .67, .05), rh=(-.21, .67, .05)),
                    .56: dict(turn=(-84, 0, 0), y=.1, z=-.16, head=4, free=1, lie=(-.29, .05, -.12), along=(-.12, .06, -1), lf=(.07, .1, .1), rf=(-.06, .06, .03)),
                    .68: dict(turn=(-90, 0, 0), head=0, chest=0, lf=(.075, .06, .03), rf=(-.065, .05, .01), lie=(-.29, .035, -.12), along=(-.12, 0, -1)), .8: dict()}, dict(tool=True, floor=True)),
    "Drown": ({0: dict(lh=(.13, .79, .04), rh=(-.19, .6, .08), chest=-6, head=-14, turn=(0, 0, 7), look=12, y=.46), .125: dict(turn=(0, 0, 0), y=.475),
               .25: dict(lh=(.19, .6, .08), rh=(-.13, .79, .04), turn=(0, 0, -7), look=-12, y=.46), .375: dict(turn=(0, 0, 0), y=.475), .5: dict(turn=(0, 0, 7))}, dict(loop=True)),
    "Strike_Staff": ({0: READY, .24: dict(twist=-38, chest=-4, tool=(-.16, .73, -.02), up=(-.35, 1, -.6), lh=(.08, .6, .13), look=30),
                      .38: dict(twist=30, chest=18, y=.42, z=.03, lf=(.065, .05, .13), tool=(-.13, .60, .13), up=(.3, .35, 1), lh=(.17, .56, -.03), look=-22),
                      .48: dict(twist=38, up=(.45, .1, 1), tool=(-.12, .57, .13)), .7: {**READY, **dict(z=0, twist=0, look=0, tool=STAND["tool"], up=STAND["up"], lh=STAND["lh"])}}, STAFF),
    "Trade_Staff": ({0: {**READY, **dict(tool=(-.10, .56, .11), up=(.8, .6, .1), two=.2)}, .2: dict(z=-.03, chest=-3, y=.43, tool=(-.11, .60, .085), up=(.9, .45, 0)),
                     .34: dict(z=.06, chest=16, y=.42, lf=(.065, .05, .16), tool=(-.09, .63, .15), up=(1, .12, .05)), .45: dict(tool=(-.09, .62, .15)),
                     .7: {**READY, **dict(z=0, tool=(-.10, .56, .11), up=(.8, .6, .1))}}, dict(tool=True, two=True)),
    "Kick_Staff": ({0: dict(tool=(-.17, .56, .08)), .22: dict(lf=(.05, .28, .1), lp=20, hips=-4, chest=6, lh=(.17, .6, .06)), .36: dict(lf=(.03, .4, .36), lp=-55, hips=-14, chest=-4, head=10, z=.02, y=.455, lh=(.2, .62, -.02)),
                    .46: dict(lf=(.03, .39, .36)), .62: dict(lf=(.05, .2, .1), lp=10, hips=-3, chest=2, head=2, z=0), .8: dict(STAND, tool=(-.17, .56, .08))}, dict(tool=True, planted=True)),
    "Reel_Staff": ({0: READY, .12: dict(hips=-8, chest=-20, head=-20, twist=28, look=20, z=-.04, y=.45, lh=(.19, .66, .04), tool=(-.17, .58, .05), up=(-.25, 1, -.1)),
                    .3: dict(hips=6, chest=22, head=16, twist=8, look=0, y=.42, z=-.03, rf=(-.075, .05, -.13), lh=(.05, .56, .12), tool=(-.15, .55, .09), up=(0, 1, -.2)), .6: {**READY, **dict(z=0, head=0, twist=0, lh=STAND["lh"], up=STAND["up"])}}, STAFF),
    "Shoved_Staff": ({0: READY, .12: dict(turn=(-26, 0, 9), y=.44, z=-.05, free=1, hips=0, chest=10, head=14, lf=(.08, .1, .16), rf=(-.06, .05, .02), lp=-20, lh=(.21, .69, .08), tool=(-.19, .63, .08), up=(-.35, 1, .3)), .5: dict(turn=(-32, 0, 11), z=-.08)}, dict(tool=True, floor=True)),
    "Hack_Staff": ({0: {**READY, **dict(tool=(-.12, .7, .05), up=(-.1, 1, -.55), two=-.1, chest=-6)}, .3: dict(tool=(-.12, .73, .03), up=(-.1, 1, -.8), chest=-10, y=.455),
                    .45: dict(tool=(-.11, .59, .14), up=(.12, .2, 1), chest=22, y=.41, z=.04), .55: dict(tool=(-.11, .6, .14), up=(.12, .3, 1)), .9: dict()}, AXE),
    "Flung_Staff": ({0: dict(turn=(78, 0, -14), y=.45, free=1, chest=-12, head=-22, lf=(.1, .07, -.06), rf=(-.1, .05, 0), lp=50, rp=50, lh=(.22, .68, .02), tool=(-.24, .66, .03), up=(.1, 1, .35)),
                     .25: dict(turn=(86, 0, 14), lf=(.1, .05, 0), rf=(-.1, .07, -.06), lh=(.22, .62, .03), tool=(-.23, .7, .02)), .5: dict(turn=(78, 0, -14))}, dict(tool=True, loop=True)),
    "Tumble_Staff": ({0: dict(turn=(0, 0, 90), y=.1, free=1, chest=8, head=8, lf=(.05, .1, .08), rf=(-.05, .06, .03), lp=30, rp=30, tool=(-.10, .56, .10), up=(.12, 1, 0), lh=(.05, .6, .13)), .5: dict(turn=(360, 0, 90))},
                     dict(tool=True, floor=True, loop=True)),
    "Carbonized_Staff": ({0: dict(y=.47, turn=(-4, 0, 3), chest=-8, head=-14, lf=(.09, .06, .02), rf=(-.09, .06, .0), lh=(.21, .69, .02), tool=(-.2, .67, .05), up=(-.3, 1, .1)), .08: dict(turn=(-4, 0, -3), head=-18, lh=(.21, .72, .02)), .16: dict(turn=(-6, 0, 2), head=-12), .24: dict(turn=(-3, 0, -2), head=-17), .33: dict(turn=(-4, 0, 3))}, dict(tool=True, loop=True)),
    "Spirit_Staff": ({0: dict(y=.6, free=1, lp=50, rp=45, lf=(.045, .06, -.02), rf=(-.045, .05, -.05), chest=-5, head=-14, lh=(.17, .57, .08), tool=(-.16, .58, .08)), .6: dict(y=.63, lh=(.18, .61, .08), tool=(-.165, .6, .08), head=-18), 1.2: dict()}, dict(tool=True, loop=True)),
    "Board_Staff": (leap(), STAFF),
    "Flatten": (leap(), {}),
    "Arms_Up": ({0: dict(lh=(.15, .79, .02), rh=(-.11, .8, .04), chest=-5, head=-12, turn=(0, 0, 4)), .25: dict(y=.475, turn=(0, 0, 0)), .5: dict(y=.462, lh=(.11, .8, .04), rh=(-.15, .79, .02), turn=(0, 0, -4)), .75: dict(y=.475, turn=(0, 0, 0)), 1: dict(turn=(0, 0, 4))}, dict(loop=True)),
    "Chop": ({0: {**READY, **dict(two=-.09, twist=-30, tool=(-.13, .68, .05), up=(-.6, .8, -.4), look=20)}, .25: dict(twist=-40, tool=(-.13, .7, .03), up=(-.8, .7, -.6)), .4: dict(twist=30, chest=16, y=.42, tool=(-.03, .53, .15), up=(.35, .05, 1), look=-15), .47: dict(up=(.4, .1, 1)), .67: dict()}, AXE),
    "Hammer": ({0: {**READY, **dict(two=-.08, tool=(-.06, .56, .15), up=(0, .5, 1))}, .3: dict(chest=-8, head=-6, y=.46, tool=(-.08, .76, .06), up=(0, 1, -.7)), .45: dict(chest=30, head=8, y=.4, tool=(-.04, .53, .16), up=(0, -.1, 1)), .55: dict(up=(0, .05, 1)), .8: dict(READY, tool=(-.06, .56, .15), up=(0, .5, 1)), 1.4: dict()}, AXE),
    "Throw": ({0: dict(READY, tool=(-.14, .56, .10)), .28: dict(twist=-42, chest=-10, look=34, z=-.04, tool=(-.17, .76, -.05), lh=(.1, .7, .13)), .44: dict(twist=32, chest=18, look=-24, z=.05, y=.42, lf=(.065, .05, .15), tool=(-.10, .74, .14), lh=(.16, .54, -.04)),
               .56: dict(twist=42, chest=26, tool=(-.03, .56, .16)), .8: dict(READY, z=0, twist=0, look=0, tool=(-.14, .56, .10), lh=STAND["lh"])}, STAFF),
    "Listen": ({0: dict(), .3: dict(y=.3, chest=26, z=-.03, lh=(.16, .56, .1), rh=(-.16, .56, .1)), .6: dict(SIT, chest=14, head=-6, lh=(.075, .5, .15), rh=(-.075, .5, .15)), .8: dict(chest=10, head=-10), 1: dict()}, dict(floor=True)),
    "Preach_Raise": ({0: dict(tool=(-.13, .5, .08), up=(0, .4, 1)), .35: dict(tool=(-.05, .58, .14), up=(.2, 1, -.2)), .65: dict(tool=(-.11, .78, .06), up=(0, 1, .1), head=-14, chest=-6, lh=(.17, .58, .05)), .92: dict(BOOK, head=0, chest=0, lh=(.03, .55, .14))}, STAFF),
    "Preach_Hold": ({0: dict(BOOK, lh=(.03, .55, .14), head=8), .5: dict(y=.458, chest=2, head=5), 1: dict()}, dict(tool=True, loop=True)),
    "Preach": ({0: dict(BOOK, lh=(.03, .55, .14), head=6), .3: dict(lh=(.14, .75, .1), twist=-10, chest=-4, head=-4), .5: dict(lh=(.2, .68, .07), twist=8), .68: dict(lh=(.12, .74, .11), twist=-4), .92: dict(BOOK, lh=(.03, .55, .14), twist=0, head=6, chest=0)}, STAFF),
    "Preach_High": ({0: dict(BOOK, lh=(.03, .55, .14)), .25: dict(tool=(-.12, .8, .04), up=(-.1, 1, .1), lh=(.12, .8, .03), chest=-9, head=-18, y=.475), .45: dict(tool=(-.13, .81, .03), lh=(.13, .81, .02)), .67: dict(BOOK, lh=(.03, .55, .14), chest=0, head=0, y=.462)}, STAFF),
    "Taunt_Hide": ({0: dict(), .25: dict(lh=(.045, .755, .1), rh=(-.045, .755, .1), chest=10, head=12, y=.44), .55: dict(turn=(0, 8, 0)), .8: dict(turn=(0, -8, 0)), 1: dict(turn=(0, 0, 0)), 1.33: dict(STAND)}, {}),
    "Taunt_Wave": ({0: dict(lh=(.12, .5, .0)), .25: dict(rh=(-.1, .8, .03), chest=-4, head=-6), .5: dict(rh=(-.18, .75, .03), turn=(0, 0, -5)), .75: dict(rh=(-.09, .8, .03), turn=(0, 0, 4)), 1: dict(rh=(-.18, .75, .03), turn=(0, 0, -5)), 1.25: dict(rh=(-.1, .8, .03), turn=(0, 0, 0)), 1.5: dict(STAND, lh=(.12, .5, .0))}, {}),
    "Taunt_Punch": ({0: READY, .35: dict(y=.33, chest=30, head=-14, lh=(.07, .6, .13), rh=(-.07, .56, .08)), .55: dict(y=.33, twist=-24), .7: dict(y=.46, chest=6, twist=32, rh=(-.06, .74, .14), lh=(.11, .56, .02), z=.03), .85: dict(), 1.17: dict(READY, twist=0, head=0, z=0, lh=STAND["lh"], rh=STAND["rh"])}, {}),
    "Eat": ({0: dict(rh=(-.09, .78, .09), chest=-4, head=-14), .35: dict(rh=(-.1, .8, .07)), .7: dict(rh=(-.035, .73, .12), chest=6, head=6), .85: dict(rh=(-.035, .725, .12), head=9), 1: dict(rh=(-.035, .73, .12), head=5), 1.3: dict()}, dict(loop=True)),
    "Drink": ({0: dict(KNEEL, chest=42, head=14, lh=(.05, .52, .14), rh=(-.05, .52, .14)), .4: dict(chest=46), .9: dict(chest=16, head=6, lh=(.03, .73, .12), rh=(-.03, .73, .12)), 1.2: dict(head=-6), 1.6: dict()}, dict(loop=True)),
    "Scratch": ({0: dict(), .25: dict(rh=(-.09, .775, .02), turn=(0, 0, -5), head=10, look=-12, lh=(.1, .5, .05)), .35: dict(rh=(-.075, .8, .035)), .45: dict(rh=(-.09, .775, .02)), .55: dict(rh=(-.075, .8, .035)), .65: dict(rh=(-.09, .775, .02)), .75: dict(rh=(-.075, .8, .035)), 1: dict(STAND)}, {}),
    "Pushup": ({0: dict(turn=(76, 0, 0), y=.2, free=1, chest=0, head=-24, lf=(.05, .045, 0), rf=(-.05, .045, 0), lp=-50, rp=-50, lh=(.1, .625, .15), rh=(-.1, .625, .15)), .55: dict(turn=(84, 0, 0), y=.12, lh=(.135, .62, .07), rh=(-.135, .62, .07)), 1.17: dict(turn=(76, 0, 0))}, dict(floor=True, loop=True)),
    "Set_Fire": ({0: dict(KNEEL, chest=26, head=-8, tool=(-.09, .56, .15), up=(.1, .35, 1), lh=(.12, .6, .12)), .35: dict(chest=30, tool=(-.07, .58, .15), up=(.25, .25, 1)), .7: dict(chest=27, tool=(-.11, .57, .15), up=(-.05, .4, 1)), 1: dict()}, dict(tool=True, loop=True)),
}


def seated(t, length=.4):
    """Pedalling: sitting, the feet going round."""
    a = 2 * np.pi * t / length
    foot = lambda x, a: (x, .11 + .045 * np.sin(a), .2 + .05 * np.cos(a))
    v = {k: np.ravel(np.array(x, float)) for k, x in STAND.items()}
    v.update({k: np.ravel(np.array(x, float)) for k, x in dict(y=.27, chest=12 + 2 * np.sin(2 * a), hips=-4, twist=5 * np.sin(a), lf=foot(.055, -a), rf=foot(-.055, np.pi - a),
              lh=(.08, .52, .14), tool=(-.17, .5, .07), up=(-.05, 1, .05)).items()})
    return solve(v, True, True, False, False)


def carry(pose, root):
    """The arms around a log held against the chest: the log's place in the hand."""
    pose = dict(pose)
    chest = BODY.place(pose, root)["Chest"]
    follow = lambda p: chest + pose["Chest"] @ (np.array(p) - BODY.rest["Chest"])
    for s, x in (("L", 1), ("R", -1)):
        BODY.reach(pose, root, (f"UpperArm.{s}", f"LowerArm.{s}", f"Hand.{s}"), follow((.075 * x, .545, .135)), pose["Chest"] @ np.array([.6 * x, -.6, -.5]))
        pose[f"Hand.{s}"] = pose[f"LowerArm.{s}"]
    grip(pose)
    pose["Staff"] = pose["Chest"] @ rig.between((0, 1, 0), (1, .08, 0))
    at = BODY.place(pose, root)
    return pose, root, pose["Hand.R"].T @ (follow((0, .585, .16)) - at["Hand.R"])


def flail(pose, root, t, length):
    """Both arms in the air, waving."""
    pose, a = dict(pose), 2 * np.pi * t / length
    at = BODY.place(pose, root)
    for s, x, b in (("L", 1, a), ("R", -1, a + np.pi)):
        target = at["Chest"] + pose["Chest"] @ np.array([.14 * x + .04 * np.sin(b), .19 + .03 * np.cos(b), .03])
        BODY.reach(pose, root, (f"UpperArm.{s}", f"LowerArm.{s}", f"Hand.{s}"), target, pose["Chest"] @ np.array([x, -.3, -.3]))
        pose[f"Hand.{s}"] = pose[f"LowerArm.{s}"]
    grip(pose)
    return pose, root, None


def corrected(frames, keys, loop):
    """Frames with the owner's changes: each key's turns (degrees, X then Y then Z, from the parent joint) fade into the next key's."""
    if not keys:
        return frames
    keys = sorted(keys, key=lambda k: k["t"])
    times, length = np.array([f[0] for f in frames]), frames[-1][0]
    held = GRIP - BODY.rest["Hand.R"]
    offs = []
    for k in keys:
        _, pose, root, staff = frames[int(np.argmin(abs(times - k["t"])))]
        local, off = BODY.local(pose), {}
        for j, (x, y, z) in k.get("turn", {}).items():
            off[j] = local[j].T @ (rig.turn((1, 0, 0), x) @ rig.turn((0, 1, 0), y) @ rig.turn((0, 0, 1), z))
        offs.append((off, np.array(k.get("hips", root)) - root, np.array(k.get("staff", held if staff is None else staff)) - (held if staff is None else staff)))
    at = [k["t"] for k in keys]
    if loop:
        at, offs = [at[-1] - length, *at, at[0] + length], [offs[-1], *offs, offs[0]]
    out = []
    for t, pose, root, staff in frames:
        i = int(np.clip(np.searchsorted(at, t, "right") - 1, 0, max(len(at) - 2, 0)))
        a, b = offs[i], offs[min(i + 1, len(offs) - 1)]
        f = 0 if len(at) == 1 else float(np.clip((t - at[i]) / (at[i + 1] - at[i]), 0, 1))
        local, new = BODY.local(pose), {}
        for n in BODY.names:
            x, y = a[0].get(n, np.eye(3)), b[0].get(n, np.eye(3))
            m = local[n] @ x @ rig.part_of(x.T @ y, f)
            new[n] = m if BODY.parent[n] is None else new[BODY.parent[n]] @ m
        move = a[2] * (1 - f) + b[2] * f
        moved = None if staff is None and not np.any(move) else (held if staff is None else staff) + move
        out.append((t, new, root + a[1] * (1 - f) + b[1] * f, moved))
    return out


# clip: title, the game's pose, who plays it, what it shows, once (stops on its last frame), look
LIST = {
    "Idle_Staff": ("Stand", "Idle", "all", "Standing, breathing", False, "staff"),
    "Walk_Staff": ("Walk", "Walk", "all", "One full stride, in place", False, "staff"),
    "Pray_Staff": ("Pray", "Pray", "all", "On one knee, head bowed", False, "staff"),
    "Cast_Staff": ("Cast a spell", "Cast", "shaman", "Crouch, jump, the spell in raised hands, land", False, "staff"),
    "Fall_Staff": ("Fall and die", "Fall", "all", "Hit, falls on the back; the last frame stays while dead", True, "staff"),
    "Drown": ("Drown", "Drown", "all", "Arms flailing, under water to the waist", False, "water"),
    "Strike_Staff": ("Strike", "Strike", "all", "A swinging blow that knocks the other back", False, "staff"),
    "Trade_Staff": ("Trade blows", "Trade", "all", "A blow given while taking one", False, "staff"),
    "Kick_Staff": ("Kick", "Kick", "all", "A kick the other cannot return", False, "staff"),
    "Reel_Staff": ("Take a hit", "Reel", "all", "Struck in a fight", False, "staff"),
    "Shoved_Staff": ("Shoved", "Shoved", "all", "Tilted back, just before being thrown", True, "staff"),
    "Hack_Staff": ("Wreck a building", "Hack", "all", "Hitting an enemy building again and again (not preachers)", False, "staff"),
    "Flung_Staff": ("Thrown in the air", "Flung", "all", "Flat in the air, arms spread; the game spins it", False, "staff"),
    "Tumble_Staff": ("Roll down a slope", "Tumble", "all", "Rolling on the ground", False, "staff"),
    "Carbonized_Staff": ("Struck by lightning", "Carbonized", "all", "Charred black for an instant", False, "staff black"),
    "Spirit_Staff": ("Spirit rising", "Spirit", "all", "See-through, leaving the body; the game lifts it", False, "staff ghost"),
    "Pedal_Staff": ("Pedal a vehicle", "Pedal", "all", "Sitting, the feet going round", False, "staff"),
    "Board_Staff": ("Get on, get off", "Jump", "all", "A leap on or off a boat or a balloon", False, "staff"),
    "Arms_Up": ("Cheer", "Stranded", "followers", "Both arms up; shown when a match is won", False, ""),
    "Chop": ("Cut wood", "Chop", "brave", "Axe swung at a trunk", False, "axe"),
    "Carry_Walk": ("Walk with wood", "CarryWalk", "brave", "A log in both arms", False, "log"),
    "Carry_Idle": ("Stand with wood", "CarryIdle", "brave", "A log in both arms", False, "log"),
    "Hammer": ("Build", "Hammer", "brave", "One blow of the axe, then a wait", False, "axe"),
    "Flatten": ("Flatten, guard's dance", "Jump", "followers", "Crouch, arms up, jump, land", False, ""),
    "Panic": ("Run in panic", "Panic", "followers", "Running from bees or on fire, arms waving", False, ""),
    "Throw": ("Throw fire", "Throw", "firewarrior", "Overarm throw", False, "fire"),
    "Set_Fire": ("Set a building on fire", "SetFire", "spy", "On one knee at a wall, firebrand held out", False, "torch"),
    "Listen": ("Listen to a preacher", "Listen", "followers", "Sits down and stays seated", True, ""),
    "Preach_Raise": ("Sermon: raise the book", "PreachRaise", "preacher", "Once, as a round starts", True, "book"),
    "Preach_Hold": ("Sermon: hold the book", "PreachHold", "preacher", "Between two gestures", False, "book"),
    "Preach": ("Sermon: gesture", "Preach", "preacher", "The free arm speaks", False, "book"),
    "Preach_High": ("Sermon: book held high", "PreachHigh", "preacher", "Both arms up", False, "book"),
    "Taunt_Hide": ("Taunt: hide the eyes", "TauntHide", "brave", "Waiting for a duel", False, ""),
    "Taunt_Wave": ("Taunt: wave", "TauntWave", "brave", "Waiting for a duel", False, ""),
    "Taunt_Punch": ("Taunt: crouch and punch", "TauntPunch", "brave", "Waiting for a duel", False, ""),
    "Scratch": ("Bored: scratch", "Scratch", "brave", "Idle for too long", False, ""),
    "Pushup": ("Bored: push-ups", "Pushup", "warrior, firewarrior", "Idle for too long", False, ""),
    "Eat": ("Eat fruit", "Eat", "wildman", "Beside a tree", False, ""),
    "Drink": ("Drink", "Drink", "wildman", "Kneeling at the shore", False, ""),
}
LOOPS = {n for n, (_, how) in MOTIONS.items() if how.get("loop")} | {"Idle_Staff", "Walk_Staff", "Pray_Staff", "Cast_Staff", "Pedal_Staff", "Carry_Walk", "Carry_Idle", "Panic"}


def key_times(name, frames):
    """Where to correct a clip: at its own keys, or at eight places; a loop's end is its beginning."""
    times = np.array([f[0] for f in frames])
    wanted = list(MOTIONS[name][0]) if name in MOTIONS and len(MOTIONS[name][0]) > 2 else np.linspace(0, times[-1], 9 if name != "Pray_Staff" else 3)
    out = sorted({float(times[np.argmin(abs(times - t))]) for t in wanted})
    return [round(t, 4) for t in (out[:-1] if name in LOOPS else out)]

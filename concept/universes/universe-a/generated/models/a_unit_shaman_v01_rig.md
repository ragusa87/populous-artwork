# a_unit_shaman_v01_rig.glb

![Walk with staff, one full stride](a_unit_shaman_v01_rig_walk.png)

- **Prompt id:** none: made from models, not generated
- **Tool / model:** [our tools](../../../tools/) (`rig_shaman.py`, `unit_rig.py`; Python with NumPy and Pillow)
- **Plan / licence terms:** the Shaman and the staff as their parents; the reused clips are by
  [Quaternius](https://quaternius.com) (Ultimate Animated Characters), CC0 1.0, from open-populous
  `assets/3d/characters/witch.gltf`
- **Date:** 2026-12-30
- **By:** Claude Code, for the owner
- **Status:** candidate, a test of the way to the game: not production
- **Parent:** [a_unit_shaman_v01.glb](a_unit_shaman_v01.md), [a_prop_staff_v01.glb](a_prop_staff_v01.md)
- **References given:** none
- **Settings:** 20 joints, 21 clips at 24 frames a second, one 2048 x 1024 texture (the 68 at half size)

To play the clips and make new poses: [../../motion/](../../motion/README.md).

## Prompt (exactly as sent)

None.

## Contents

| Game pose | Clip | From |
|---|---|---|
| walk | `Walk_Staff` | body Quaternius, made calmer; arm and staff ours |
| idle | `Idle_Staff` | body Quaternius; arm and staff ours |
| cast | `Cast_Staff` | ours: crouch, jump, staff up, land and point |
| pray | `Pray_Staff` | ours: on one knee, head bowed, staff planted |
| fall | `Death` | Quaternius, no staff yet |
| drown | `RecieveHit` | Quaternius, no staff yet (what the game uses today) |

Also there, unchanged but for the jump, half as high: Walk, Walk_Carry, Run, Run_Carry, Idle, Victory, Defeat, Jump,
SitDown, StandUp, PickUp, Punch, SwordSlash, Shoot_OneHanded, Roll. The game's six characters share one skeleton and
these 17 clips, so they would fit our other units too.

## Rationale / review

**Works:**
- No tear between the 68 parts in any clip looked at; the skirt follows the thighs.
- The staff stays on the ground while it is planted, at the speed of the feet.

**To watch:**
- **Not baked nor tried in the game**: its baker expects its own model names, one tribe material and its clip names.
- Fall and drown need the staff: dropped, or held.
- `SitDown` sits on a chair that is not there: not for praying.
- Hair and skirt have no movement of their own; the skirt is stretched in the longest strides.
- Colours are v01's: blue stone, full mask, red trim.

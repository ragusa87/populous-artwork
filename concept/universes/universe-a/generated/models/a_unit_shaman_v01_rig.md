# a_unit_shaman_v01_rig.glb

![Every pose the game can show](a_unit_shaman_v01_rig_poses.png)

![Walk with staff, one full stride](a_unit_shaman_v01_rig_walk.png)

- **Prompt id:** none: made from models, not generated
- **Tool / model:** [tools/unit-motion](../../../../../tools/unit-motion/README.md) (Python with NumPy and Pillow)
- **Plan / licence terms:** the Shaman and the staff as their parents; the reused clips are by
  [Quaternius](https://quaternius.com) (Ultimate Animated Characters), CC0 1.0, from open-populous
  `assets/3d/characters/witch.gltf`
- **Date:** 2026-12-30
- **By:** Claude Code, for the owner
- **Status:** candidate, a test of the way to the game: not production
- **Parent:** [a_unit_shaman_v01.glb](a_unit_shaman_v01.md), [a_prop_staff_v01.glb](a_prop_staff_v01.md)
- **References given:** none
- **Settings:** 20 joints, 56 clips at 24 frames a second, one 2048 x 1024 texture (the 68 at half size)

To see, review and correct the poses: [tools/unit-motion](../../../../../tools/unit-motion/README.md).

## Prompt (exactly as sent)

None.

## Contents

- 39 clips for the 38 poses the game can show, 18 of them the Shaman's: the list is in
  [tools/unit-motion](../../../../../tools/unit-motion/README.md#the-38-poses-the-game-can-show).
- The 17 clips of the game's CC0 characters, unchanged but for the jump, half as high.

## Rationale / review

First drafts, waiting for the owner's review on the page.

**Works:**
- No tear between the 68 parts in any clip looked at; the skirt follows the thighs.
- The staff stays on the ground while it is planted, at the speed of the feet; she drops it when she falls.
- What the owner corrects on the page is what the rebuilt model does (checked: 0.04 degrees apart at most).

**To watch:**
- **Not baked nor tried in the game**: its baker expects its own model names, one tribe material and its clip names.
- Drowning, she has no staff.
- The poses of the other units are shown on her; their tools (axe, log, book, torch) are on the page only, not in the file.
- `SitDown` sits on a chair that is not there: not for praying.
- Hair and skirt have no movement of their own; the skirt is stretched in the longest strides.
- Colours are v01's: blue stone, full mask, red trim.

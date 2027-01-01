# a_unit_brave_v03.glb

![a_unit_brave_v03, front, side, back](a_unit_brave_v03_preview.png)

![a_unit_brave_v03, from the game camera's angle (30 degrees down)](a_unit_brave_v03_gamecam.png)

![The skirt: front, right side, back](a_unit_brave_v03_skirt.png)

![In the pose theatre: standing, walking, chopping, carrying, building, on guard](a_unit_brave_v03_poses.png)

![With the axe: chopping and building](a_unit_brave_v03_axe.png)

![The same in the game's pictures](a_unit_brave_v03_axe_sprites.png)

- **Prompt id:** none
- **Tool / model:** Tripo3D, model version to fill in
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-31 (download date)
- **By:** to fill in
- **Status:** candidate; the one used in the pose theatre
- **Parent:** [a_unit_brave_v02](a_unit_brave_v02.md)
- **References given:** the front, left and back views of [a_unit_brave_turnaround_v04](../images/a_unit_brave_turnaround_v04.md)
- **Settings:** v02 with the clothes repaired by a script (the owner's request, shape kept). The outside of the skirt was painted again from
  the three views; three gaps in the cloth were filled (282 small triangles); the skirt's pieces catch the light as one. 12,786 triangles.

The images are three.js renders.

## Prompt (exactly as sent)

None: an edit of the model.

## Rationale / review

**Works:** no black patches any more, a clean zig-zag, an even blue, a clean belt.

**Watch:**
- From very close: two thin seam lines, and the zig-zag does not quite meet at the sides, where the views join.
- The right side is a mirror of the left view.
- In a high kick the leg comes out through the front of the skirt.

**Done in [tools/pose-theatre](../../../../../tools/pose-theatre/README.md)** (`units/brave.json`, `bake/brave.json`): skeleton put in, the Brave's own movements
fitted. There, each arm and leg is made into one skin (`join.py`): no joins at knees, ankles and elbows, and the dark shadow Tripo
painted on the palms is gone. This `.glb` still has the separate pieces. The log is [a_prop_wood_v01](a_prop_wood_v01.md).
**One axe for chopping and building** (the owner's choice, 2026-12-31): *Survival Camp Axe* by Quaternius, **CC0 1.0**
([source](https://mint.gg/free-3d-models/survival-camp-axe), [licence](../../../../../tools/pose-theatre/props/quaternius/LICENSE.txt)). Its red paint is stone grey here: red is a tribe's
colour. The Brave's hands follow the axe (`axe.py`), so that the blade goes into the tree or the post in front.
Result: `export/unit_brave.glb`.

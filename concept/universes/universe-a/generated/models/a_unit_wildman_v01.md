# a_unit_wildman_v01.glb

![a_unit_wildman_v01, front, side, back](a_unit_wildman_v01_preview.png)

![a_unit_wildman_v01, from the game camera's angle (30 degrees down)](a_unit_wildman_v01_gamecam.png)

![In the pose theatre: standing, walking, eating, drinking, hands on hips, in panic, hit, dead](a_unit_wildman_v01_poses.png)

![A trial of the game's pictures: standing, walking, eating and drinking, panic and rolling](a_unit_wildman_v01_sprites.png)

- **Prompt id:** none
- **Tool / model:** Tripo3D, model version to fill in
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-31 (date received)
- **By:** the owner
- **Status:** candidate
- **Parent:** [a_unit_wildman_turnaround_v02](../images/a_unit_wildman_turnaround_v02.md)
- **References given:** the front, right and back views (to confirm)
- **Settings:** by parts, textured, with a skeleton; other options to fill in. 46,146 triangles in 43 meshes, each with its colour and
  normal pictures, 8.7 MB. Exported from Tripo as GLB, filed unchanged.

The images are three.js renders.

## Prompt (exactly as sent)

Image to 3D. Text hint, if any, to fill in.

## Rationale / review

**Works:**
- **True to its views**: T-pose, the hide on the left shoulder, face, beard and rope.
- **No blue, only browns**: not to be confused with a tribe's unit.
- One piece of clothing, tight at the waist: moves well.

**Watch:**
- **Many missing triangles** in the hide, the back, the legs and the hair, and no skin in the upper back under the hair. In this file they are
  still there; closed in the pose theatre.
- Arms short: lengthened by about 7 cm each in the pose theatre.
- Hair is a little smoother once closed; the thinnest locks are gone.

**Done in [tools/pose-theatre](../../../../../tools/pose-theatre/README.md)** (`units/wild.json`): skeleton put in, holes closed, his own
movements fitted, shoes 3 in brown. The fruit he eats is a simple shape of the page, not in the game pictures. Result: `export/unit_wild.glb`.

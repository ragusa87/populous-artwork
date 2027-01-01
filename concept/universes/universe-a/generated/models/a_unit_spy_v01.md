# a_unit_spy_v01.glb

![a_unit_spy_v01, front, side, back](a_unit_spy_v01_preview.png)

![a_unit_spy_v01, from the game camera's angle (30 degrees down)](a_unit_spy_v01_gamecam.png)

![In the pose theatre: standing, walking, jumping for joy, lighting a fire, praying, sitting, kicking, rolling](a_unit_spy_v01_poses.png)

![A trial of the game's pictures: standing, walking, striking, lighting a fire](a_unit_spy_v01_sprites.png)

- **Prompt id:** none
- **Tool / model:** Tripo3D, model version to fill in
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-31 (date received)
- **By:** the owner
- **Status:** candidate
- **Parent:** [a_unit_spy_turnaround_v01](../images/a_unit_spy_turnaround_v01.md)
- **References given:** the front, left and back views (to confirm)
- **Settings:** by parts, textured, with a skeleton; other options to fill in. 8,932 triangles in 59 meshes, each with its colour and
  normal pictures, 2.1 MB. Exported from Tripo as GLB, filed unchanged.

The images are three.js renders.

## Prompt (exactly as sent)

Image to 3D. Text hint, if any, to fill in.

## Rationale / review

**Works:**
- **True to its views**, light, arms long enough: nothing lengthened.
- **The blue cloth is apart**: hood, scarf and belt take the tribe's colour, seen from all 8 directions at the game's size.
- Easy to tell from the others: the only dark unit, hood and mask.

**Watch:**
- 59 small pieces: gaps at the ankles, belt, shoulders and neck when it moves; both feet delivered inside out; hands and shins darker
  than arms and feet. Corrected in the pose theatre, not in this file.
- Close up, a small gap can still show under the arm and under the chin when bowing.

**Done in [tools/pose-theatre](../../../../../tools/pose-theatre/README.md)** (`units/spy.json`): skeleton put in, the Spy's own movements
fitted, arms and legs in one skin each, a dark layer under the tunic. The flame for lighting a fire is a simple shape of the page: it has no
model yet and is not in the game pictures. Result: `export/unit_spy.glb`.

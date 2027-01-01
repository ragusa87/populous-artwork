# a_unit_firewarrior_v01.glb

![a_unit_firewarrior_v01, front, side, back](a_unit_firewarrior_v01_preview.png)

![a_unit_firewarrior_v01, from the game camera's angle (30 degrees down)](a_unit_firewarrior_v01_gamecam.png)

![In the pose theatre: he throws one fireball and keeps a fire in the other hand](a_unit_firewarrior_v01_throw.png)

- **Prompt id:** none
- **Tool / model:** Tripo3D, model version to fill in
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-31 (download date)
- **By:** to fill in
- **Status:** candidate
- **Parent:** [a_unit_firewarrior_turnaround_v01](../images/a_unit_firewarrior_turnaround_v01.md)
- **References given:** the front, left and back views (to confirm)
- **Settings:** by parts, textured, with a skeleton; other options to fill in. 38,533 triangles in 15 meshes, each with its
  colour, normal and roughness pictures. Exported from Tripo as GLB, filed unchanged.

The images are three.js renders, with the skirt and hair corrected as below.

## Prompt (exactly as sent)

Image to 3D. Text hint, if any, to fill in.

## Rationale / review

**Works:**
- **True to its views**: flame-shaped hair, orange face paint, blue strap and wrap with a charcoal hem, black forearms.
- **T-pose, arms and legs clear of the body.** The body is whole: no hole under the strap or at the waist.
- **Easy to tell from the Warrior at the game's size**: slim, dark, spiky hair.
- Strap, belt and skirt are parts of their own: easy to give the tribe's colour.

**Watch:**
- **The skirt and the hair show black and grey patches when the file is opened.** These two parts have two sets of texture
  coordinates and the file uses the wrong one; the second is right. Corrected in the pose theatre (`simplify.mjs`, `uv2`), not in
  this file.
- The orange fire and face paint next to the red tribe: to check.
- More triangles than the 8,000 proposed for a unit.

**Done in [tools/pose-theatre](../../../../../tools/pose-theatre/README.md)** (`units/fire.json`): skeleton put in, all the movements fitted to
him, a small fire ([a_prop_fireball_v01](a_prop_fireball_v01.md)) in each hand, put out where the hands are busy, on the ground or in water.
When he throws, the ball grows in his left hand and flies off. Result: `export/unit_fire.glb` (20,204 triangles).

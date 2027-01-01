# a_prop_staff_v01.glb

![a_prop_staff_v01, front, side, head](a_prop_staff_v01_preview.png)

![a_prop_staff_v01, from the game camera's angle (30 degrees down)](a_prop_staff_v01_gamecam.png)

![Held by the Shaman at her size in the game, enlarged 7 times: stone as delivered, then turquoise](a_prop_staff_v01_size.png)

- **Prompt id:** none: the Shaman's staff
- **Tool / model:** Tripo3D (to confirm), model version to fill in
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-30 (download date)
- **By:** to fill in
- **Status:** candidate
- **Parent:** none known; goes with [a_unit_shaman_v01.glb](a_unit_shaman_v01.md)
- **References given:** to fill in
- **Settings:** 19,922 triangles in one mesh; colour, normal, roughness and metallic textures. Downloaded as OBJ
  (`staff.zip`) and packed as one GLB with Blender 5.3.1, shape and textures unchanged.

The images are Blender renders; the turquoise is a test, not in the file.

## Prompt (exactly as sent)

```
Create a mage staff, using old material, wood mainly.
```

## Rationale / review

**Works:**
- **The brief's staff**: wood topped with a round stone, held in claws of root; cord, leather and beads.
- **Reads at the game's size**, at its own thickness: the shaft stays whole and the stone is the brightest point.
- One separate object: easy to put in her hand.

**In her hand** (2026-12-31): [tools/pose-theatre](../../../../../tools/pose-theatre/README.md) makes a light copy, 1.45 m long, with
the stone in turquoise, held at the leather wrap for the spells (`props/staff.json`, `export/prop_staff.glb`). This file is
unchanged; the ribbons are still missing.

**To do:**
- **Stone in turquoise** (`#3CE0D0`), as the brief says. Blue is the blue tribe's colour, and the stone must not change
  with the tribe.
- Tribe-coloured ribbons, asked by the brief, are missing: a wide one under the claws, as a part of its own.
- Metal-looking bead on the pendant: too small to be seen in the game.
- About as tall as she is with her crown (scale 1.05 in the test): to be fixed with the skeleton, held in one hand.

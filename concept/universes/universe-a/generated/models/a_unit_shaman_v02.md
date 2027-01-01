# a_unit_shaman_v02.fbx

![a_unit_shaman_v02_preview](a_unit_shaman_v02_preview.png)

![a_unit_shaman_v02_gamecam](a_unit_shaman_v02_gamecam.png)

- **Prompt id:** `a.unit.shaman`
- **Tool / model:** Tripo3D (Tripo Studio export; model version to fill in)
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-30
- **By:** to fill in
- **Status:** superseded by [a_unit_shaman_v01.glb](a_unit_shaman_v01.md), made later
- **Parent:** [a_unit_shaman_v01.fbx](a_unit_shaman_v01.fbx) (same model, shape only)
- **References given:** views of [a_unit_shaman_turnaround_v01](../images/a_unit_shaman_turnaround_v01.md) (which views were sent: to confirm)
- **Settings:** FBX as exported; 224,584 triangles in 12 parts; one base colour JPEG per part (128 to 1024 px); no rig; T-pose

## Prompt (exactly as sent)

Text hint, if any: to fill in.

## Rationale / review

The preview and the game-camera image were rendered from this file for the review; they are not Tripo's own preview.
The game-camera image shows 8 directions, 30 degrees down, 34 px tall with the feathers, at real size and enlarged 5 times.

The textures are in `tripo_convert_80acffe2-c07a-43e0-a2bd-35ed2faae78b.fbm/`. Keep that folder, under that name, next to the FBX: the file looks for it there.

**Works:**
- Very close to the turnaround: colours, mask lines, feathers, braids and shells all kept, back view included.
- At 34 px the turquoise mask, the feathers and the blue skirt still read from the front and the front diagonals.

**Does not match:**
- About 225,000 triangles (the test budget is about 8,000) and 12 textures instead of one; FBX instead of GLB.
- **From behind at 34 px** she is mostly dark hair: the feathers shrink to a few pixels and tribe blue shows only on the skirt.
- **Tribe colour is not separable**: the top, belly and skirt are one part with the blue baked into its texture, and the
  feathers share a part with the top of the hair. The game needs tribe areas in their own material.
- Full-face mask, as in the turnaround (see its sidecar).

# a_unit_shaman_v01.glb

![a_unit_shaman_v01, front, side, back](a_unit_shaman_v01_preview.png)

![a_unit_shaman_v01, from the game camera's angle (30 degrees down)](a_unit_shaman_v01_gamecam.png)

![a_unit_shaman_v01, 34 px from feet to head, enlarged 8 times](a_unit_shaman_v01_size.png)

- **Prompt id:** none: `a.unit.shaman` is the nearest entry
- **Tool / model:** Tripo3D, model version to fill in
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-30 (download date)
- **By:** to fill in
- **Status:** candidate
- **Parent:** [a_unit_shaman_turnaround_v01](../images/a_unit_shaman_turnaround_v01.md)
- **References given:** the front, left and back views (to confirm)
- **Settings:** by parts, then textured; other options to fill in. 19,430 triangles in 68 meshes, one colour texture each,
  no rig. Downloaded as OBJ (`texture-shaman-8ebeee40-563e-4f8f-ab29-6fb3bb9f2b9c.zip`) and packed as one GLB with
  Blender 5.3.1, shapes and textures unchanged.

The images are Blender renders.

Earlier generations of the same Shaman: `a_unit_shaman_v01.fbx` (shape only) and [a_unit_shaman_v02](a_unit_shaman_v02.md)
(textured), 224,584 triangles each. **This GLB is the latest and the one we work from.**

## Prompt (exactly as sent)

Image to 3D. Text hint, if any, to fill in.

## Rationale / review

**Works:**
- **True to its views** all round: mask, crown, braids, jewellery and hem all survive.
- **T-pose, arms and legs clear of the body**: ready to be rigged.
- **Every feather is a part**, and so are the top, the sash and the mask: easy to recolour.
- The crown and the turquoise face make her the Shaman even at 34 px.

**Done in [tools/pose-theatre](../../../../../tools/pose-theatre/README.md)** (2026-12-31, settings in `units/shaman.json`, this file
unchanged): skeleton, all the chosen movements, arms lengthened as the owner asked, and the blue of her clothes and side feathers
turned to the tribe's colour. Result: `export/unit_shaman.glb`. The list below is what was planned before that; still open: the
half-mask and the staff.

**To do before the game's unit baker** (it takes a rigged, animated model and turns it into sprites):
- **Join the 68 parts**: they are open shells side by side, and would split at the joints once she moves.
- **Rig and animations**: idle, walk, pray, cast, fall, drown.
- **A tribe material**: top, sash, skirt and main feathers. The skirt and belt carry their red trim in the same texture:
  to be cut or repainted.
- **The mask**: repaint the lower face in skin colour to make it a half-mask.
- **A staff** in her hand: [a_prop_staff_v01.glb](a_prop_staff_v01.md).
- 19,430 triangles are more than the 8,000 proposed for a unit; harmless here, as the game only sees the sprites.

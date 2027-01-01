# a_buildings_v01.glb

![a_buildings_v01, overview render](a_buildings_v01_preview.png)

![a_buildings_v01, from the game camera (30 degrees down)](a_buildings_v01_gamecam.png)

- **Prompt id:** none: a whole buildings sheet, not one of the entries in [tripo3d.md](../../prompts/tripo3d.md)
- **Tool / model:** Tripo3D (the GLB names its generator "Tripo"), model version to fill in
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-30 (download date)
- **By:** to fill in
- **Status:** candidate
- **Parent:** [a_buildings_v01.jpg](../images/a_buildings_v01.md), the image given to Tripo
- **References given:** the parent image
- **Settings:** input and options to fill in. The file: 213,778 triangles, one mesh, one material, 2048 px textures
  (base colour, roughness/metal, normal), no rig. Original name `e92c4779-ce07-450f-a3b5-ff87b2154589.glb`, unchanged.

Both images are Blender renders of the GLB, not Tripo's own preview: the overview from 45 degrees down, the other from
the game camera's 30 degrees. Both are far larger than in the game.

## Prompt (exactly as sent)

Image to 3D from the parent image; its prompt is in [its sidecar](../images/a_buildings_v01.md). Text hint, if any, to
fill in.

## Rationale / review

Ten buildings and two trees in one file, the solid ones of the parent image: a low stepped clay pyramid, a stepped clay
block with parapets, two gabled timber halls, a barrel-roofed hall, a long oval thatched house, a double round hut, a
round hut with a tall thatch cone, an eight-sided two-tier hall, a square tower.

**Works:**
- **The universe's style survives in 3D**: rounded clay, thick thatch, dark timber, the same look on all ten.
- **Distinct silhouettes** from the game camera; only the two gabled halls are alike.
- **Tribe blue on every building**: a band on the walls of all ten, a pennant on all but the barrel-roofed hall.
- **Easy to split**: the 12 objects are 12 separate pieces of the mesh, not fused to each other or to a ground.
- No fence, stilts or ladder.

**Does not match:**
- **The square tower lost its door**: the image shows one, the model has only windows.
- **Doors on both ends** of the barrel-roofed hall and of one gabled hall: the image shows one, Tripo made up the one on the
  hidden end. The rule is one door.
- **The eight-sided hall** stands on a low plinth with a small step to its door, as in the image: it should be on the
  ground.
- **No clear balloon hut** (roofless, open to the sky). The parapet block is the closest, but its top is closed; the round
  hut's thatch ends in an open collar, though only the balloon hut may be open at the top.
- **Buildings missing** from the image are missing here too: see its sidecar.
- **One tree is plain white**, copied from the white ghost trees of the image; the base colour texture is white there. The
  other ghosts (two trees and a hut) were dropped.
- **Too heavy**: 10,000 to 33,000 triangles per building, eight of the ten over the 15,000 budget, and one 2048 px texture
  shared by all instead of one each.
- **Tribe colour is baked** into the single texture: it must be split into its own `Tribe` material in cleanup.
- Buildings face different ways: each needs its door turned to the front and its origin centred once split.

**Next:** one building per generation for the readability test, starting with `a.building.hut`.

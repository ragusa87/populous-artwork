# Universe F — Hidepaint: Tripo3D inputs

Concept phase: **readability tests only** (no production models). Settings and delivery rules:
[specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md) "Tripo3D settings".
Outputs go to [../generated/models/](../generated/models/README.md) with a preview, a game-camera render and a
sidecar.

**Input images** are selected outputs from `../generated/images/` only: crop each view of a turnaround to its own
square image (front, side, back) for Tripo's multiview input. The text field is used only as a hint.

### `f.unit.shaman`
- **Input:** `f.unit.shaman.turnaround` (front, side, back crops)
- **Text hint:** chunky young tribal woman, white bone half-mask, upright feather crest, dotted hide cloak, raw branch staff with horn and pebbles
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture; no rig in the concept phase
- **Check:** mask and crest survive; rendered from the game camera at 34 px, still the Shaman; the dots and bands stay large.

### `f.unit.brave`
- **Input:** `f.unit.brave.turnaround` (front, side, back crops)
- **Text hint:** chunky tribal worker, laced rawhide tunic, short dyed hide cape, headband, painted dots
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture
- **Check:** the cape and headband read from 50 degrees down as the tribe patch; cleanly separable for recolouring.

### `f.building.hut`
- **Input:** `f.building.hut` (front and three-quarter crops)
- **Text hint:** round dome hut of painted rawhide over bent raw poles, ring of river stones, banner on a pole, door at ground level
- **Settings:** single or multiview; up to ~15k triangles; 2048 px texture; the door in the middle of the front wall, at ground level, facing front
- **Check:** dome, banner and door read from 50 degrees down; no steps; painted patterns kept as big shapes in the texture.

**Note for this universe:** the painted patterns live in the texture only, as big flat shapes in the four pigments;
the tribe banner and band are separate flat-coloured areas so they can be recoloured.

# Universe B — Mistwood: Tripo3D inputs

Concept phase: **readability tests only** (no production models). Settings and delivery rules:
[specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md) "Tripo3D settings".
Outputs go to [../generated/models/](../generated/models/README.md) with a preview, a game-camera render and a
sidecar.

**Input images** are selected outputs from `../generated/images/` only: crop each view of a turnaround to its own
square image (front, side, back) for Tripo's multiview input. The text field is used only as a hint.

### `b.unit.shaman`
- **Input:** `b.unit.shaman.turnaround` (front, side, back crops)
- **Text hint:** tall slender young tribal woman, birch-bark half-mask, high feather crest, fringed felt cloak, driftwood staff, painterly
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture; no rig in the concept phase
- **Check:** headdress and mask survive; feathers not merged into a blob; rendered from the game camera at 34 px, still the Shaman.

### `b.unit.brave`
- **Input:** `b.unit.brave.turnaround` (front, side, back crops)
- **Text hint:** tall lean tribal worker, bark-fibre tunic, felt shoulder cape, long braid, painterly
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture
- **Check:** reads as a plain worker at 34 px; tribe-coloured area cleanly separable later.

### `b.building.hut`
- **Input:** `b.building.hut` (front and three-quarter crops)
- **Text hint:** steep A-frame plank lodge on slate plinth, bark-shingle roof with moss, carved gable posts
- **Settings:** single or multiview; up to ~15k triangles; 2048 px texture; the door in the middle of the front wall, at ground level, facing front
- **Check:** silhouette and roof read from 50 degrees down; door centred on the front at ground level; tribe band separable.

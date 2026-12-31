# Universe A — Sunfired Clay: Tripo3D inputs

Concept phase: **readability tests only** (no production models). Settings and delivery rules:
[specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md) "Tripo3D settings".
Outputs go to [../generated/models/](../generated/models/README.md) with a preview, a game-camera render and a
sidecar.

**Input images** are selected outputs from `../generated/images/` only: crop each view of a turnaround to its own
square image (front, side, back) for Tripo's multiview input. The text field is used only as a hint.

### `a.unit.shaman`
- **Input:** `a.unit.shaman.turnaround` (front, side, back crops)
- **Text hint:** stylised young tribal woman, half-mask, tall feather fan crown, wrap dress, staff, stylised realistic game character, not clay
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture; no rig in the concept phase
- **Check:** headdress and mask survive; feathers not merged into a blob; rendered from the game camera at 34 px, still the Shaman.

### `a.unit.brave`
- **Input:** `a.unit.brave.turnaround` (front, side, back crops)
- **Text hint:** strong tribal worker, natural adult proportions, bare chest, hip wrap, topknot, stylised realistic game character, not clay
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture
- **Check:** reads as a plain worker at 34 px; tribe-coloured area cleanly separable later.

### `a.building.hut`
- **Input:** `a.building.hut` (front and three-quarter crops)
- **Text hint:** stylised round adobe hut with thick thatch cone roof, rounded clay style
- **Settings:** single or multiview; up to ~15k triangles; 2048 px texture; the door in the middle of the front wall, at ground level, facing front
- **Check:** silhouette and roof read from 50 degrees down; door centred on the front at ground level; tribe band separable.

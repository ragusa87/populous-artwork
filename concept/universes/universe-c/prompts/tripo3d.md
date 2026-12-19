# Universe C — Reef Lacquer: Tripo3D inputs

Concept phase: **readability tests only** (no production models). Settings and delivery rules:
[specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md) "Tripo3D settings".
Outputs go to [../generated/models/](../generated/models/README.md) with a preview, a game-camera render and a
sidecar.

**Input images** are selected outputs from `../generated/images/` only: crop each view of a turnaround to its own
square image (front, side, back) for Tripo's multiview input. The text field is used only as a hint.

### `c.unit.shaman`
- **Input:** `c.unit.shaman.turnaround` (front, side, back crops)
- **Text hint:** stylised big-headed young tribal woman, lacquered half-mask, huge tail-feather fan, flower garland, shell staff, toon
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture; no rig in the concept phase
- **Check:** headdress and mask survive; feathers not merged into a blob; rendered from the game camera at 34 px, still the Shaman.

### `c.unit.brave`
- **Input:** `c.unit.brave.turnaround` (front, side, back crops)
- **Text hint:** stylised big-headed tribal worker, bowl-cut hair, woven palm skirt, shell necklace, toon
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture
- **Check:** reads as a plain worker at 34 px; tribe-coloured area cleanly separable later.

### `c.building.hut`
- **Input:** `c.building.hut` (front and three-quarter crops)
- **Text hint:** stylised round leaf-dome hut on a low basalt footing, door at ground level, striped lacquered posts, toon
- **Settings:** single or multiview; up to ~15k triangles; 2048 px texture; the door in the middle of the front wall, at ground level, facing front
- **Check:** silhouette and roof read from 50 degrees down; door centred on the front at ground level; tribe band separable.

**Note for this universe:** the outlines and two-tone shading are a rendering style, not geometry: ask Tripo for
clean flat-coloured textures; outlines come from the game's sprite baker (dark outline) and toon shading. Check that
the flat colour areas survive Tripo's texture baking without added gradients.

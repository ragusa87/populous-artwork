# Universe E — Mycelia: Tripo3D inputs

Concept phase: **readability tests only** (no production models). Settings and delivery rules:
[specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md) "Tripo3D settings".
Outputs go to [../generated/models/](../generated/models/README.md) with a preview, a game-camera render and a
sidecar.

**Input images** are selected outputs from `../generated/images/` only: crop each view of a turnaround to its own
square image (front, side, back) for Tripo's multiview input. The text field is used only as a hint.

### `e.unit.shaman`
- **Input:** `e.unit.shaman.turnaround` (front, side, back crops)
- **Text hint:** stylised young tribal woman, fungus-shell half-mask, upright feather and fern crest, felt cloak, staff with an amber lump, matte miniature
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture; no rig in the concept phase
- **Check:** mask and crest survive; rendered from the game camera at 34 px, still the Shaman; nothing emissive.

### `e.unit.brave`
- **Input:** `e.unit.brave.turnaround` (front, side, back crops)
- **Text hint:** stylised tribal worker, moss-felt tunic, wide flat felt cap-hat, sash, matte miniature
- **Settings:** multiview; A-pose; up to ~8k triangles; 1024 px texture
- **Check:** the cap-hat reads from 50 degrees down as the tribe patch; cleanly separable for recolouring.

### `e.building.hut`
- **Input:** `e.building.hut` (front and three-quarter crops)
- **Text hint:** stylised round puffball-dome hut of fungus shell over timber ribs, resin-framed door at ground level, felt band, matte
- **Settings:** single or multiview; up to ~15k triangles; 2048 px texture; the door in the middle of the front wall, at ground level, facing front
- **Check:** dome and door read from 50 degrees down; no steps; band separable; no emissive material.

**Note for this universe:** the terrain glow is the game's job (an emissive term on small terrain plants, dim and
still), never baked into a model: ask Tripo for matte textures only.

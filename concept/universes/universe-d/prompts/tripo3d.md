# Universe D — Windloom: Tripo3D inputs

Concept phase: **readability tests only** (no production models). Settings and delivery rules:
[specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md) "Tripo3D settings".
Outputs go to [../generated/models/](../generated/models/README.md) with a preview, a game-camera render and a
sidecar.

**Input images** are selected outputs from `../generated/images/` only: crop each view of a turnaround to its own
square image (front, side, back) for Tripo's multiview input. The text field is used only as a hint.

**This universe asks for far fewer polygons than the pipeline's defaults**: the faceting is the style. Use Tripo's
low-poly option where offered, else decimate the result, and check that the shapes still read with that budget.

### `d.unit.shaman`
- **Input:** `d.unit.shaman.turnaround` (front, side, back crops)
- **Text hint:** low-poly young tribal woman, carved wooden half-mask, fan of upright feathers and cloth vanes, sail-cloak, staff with a small cloth rotor
- **Settings:** multiview; A-pose; low poly, about 800-1500 triangles; 256 px texture, downscaled to 128 px with nearest-neighbour; no rig in the concept phase
- **Check:** mask, vanes and cloak survive the budget; rendered from the game camera at 34 px, still the Shaman.

### `d.unit.brave`
- **Input:** `d.unit.brave.turnaround` (front, side, back crops)
- **Text hint:** low-poly chunky tribal worker, cord-bound tunic, shoulder wrap with two long streamers, woven reed cap
- **Settings:** multiview; A-pose; low poly, about 600-1000 triangles; 256 px texture, downscaled to 128 px with nearest-neighbour
- **Check:** reads as a plain worker at 34 px; the shoulder wrap (tribe area) stays large; streamers as separate flat strips.

### `d.building.hut`
- **Input:** `d.building.hut` (front and three-quarter crops)
- **Text hint:** low-poly round woven reed drum hut, domed roof, cloth wind rotor on a vertical post, guy ropes at the sides and back, door at ground level
- **Settings:** single or multiview; low poly, about 1500-3000 triangles; 512 px texture, downscaled to 256 px with nearest-neighbour; the door in the middle of the front wall, at ground level, facing front
- **Check:** silhouette, rotor and band read from 50 degrees down; door centred on the front at ground level; the rotor a separate part (it turns); ropes not in front of the door.

**Note for this universe:** pixel textures, dithering and flat shading are a rendering choice, not geometry: ask
Tripo for clean flat-coloured textures and keep the low polygon count; the game would read the textures with
nearest-neighbour filtering through a small palette. Streamers and rotor sails are separate flat parts so they can
move.

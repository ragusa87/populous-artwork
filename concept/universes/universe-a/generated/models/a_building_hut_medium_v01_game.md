# a_building_hut_medium_v01_game.glb

![Finished, from the front](a_building_hut_medium_v01_game_front.png)

![Finished, from the back](a_building_hut_medium_v01_game_back.png)

![Scaffold; 1 and 2 pieces of wood out of 3; roof off](a_building_hut_medium_v01_game_stages.png)

![At its size in the game: default view, screen 1080 px high](a_building_hut_medium_v01_game_size.png)

- **Prompt id:** none: made from a model, not generated
- **Tool / model:** Blender 5.3.1 and [our tools](../../../tools/), settings in
  [a_building_hut_medium_v01_game.json](a_building_hut_medium_v01_game.json); how: [tripo-to-game.md](../../../../../specifications/tripo-to-game.md)
- **Plan / licence terms:** as its parent. `surfaces.png` beside it is an unchanged copy of the game's surface atlas
  (open-populous `assets/3d/buildings/surfaces.png`, made by its script, CC0 1.0)
- **Date:** 2026-12-30
- **By:** Claude Code, for the owner
- **Status:** candidate, a test of the way to the game: not production
- **Parent:** [a_building_hut_medium_v01.glb](a_building_hut_medium_v01.md)
- **References given:** none
- **Settings:** scale 2.1 cells for the hut's width, turned 15 degrees

## Prompt (exactly as sent)

None.

## Contents

| Mesh | Thatch | Clay | Tribe | Timber | Wood | Total |
|---|---|---|---|---|---|---|
| `Body` | 1,000 | 1,115 | 292 | 141 | 71 | 2,619 |
| `Scaffold` | | | | 576 | | 576 |

- **Size:** x -0.88 to 1.17, z -1.00 to 0.50, 1.40 cells high; footprint of a hut: 1.17 each way.
- **Door:** 0.11 cell left of the middle of the front (seen from the front), turned 15 degrees to the right.
- `Clay` counts the walls, the door's arch and a lining inside the walls.

## Rationale / review

**Works:**
- Keeps the hut's look at the game's size: two drums, straw roofs, arched plank door, blue band and flag.
- **Reads when half built or damaged**: walls first, then the edge of the roof; the inside is clay, with a floor.
- The tribe colour is apart: band and flag cloth.
- Passes our check of the game's rules.

**To watch:**
- **Tried in a copy of the game** on 2027-01-01: its tests pass, and it looks right there. Not in the game itself yet:
  [instructions](../../../../../specifications/open-populous3-buildings.md).
- **The door is not exactly in the middle**: the middle still falls on the door. Not turned, at this scale, it would be 0.30 off.
- **Smoke would come out of the flag**: the game takes the highest point as the chimney. The file marks the roof's top (node `Chimney`, added
  2027-01-01 with `Door` on the threshold); the game reads `Door` today, not yet `Chimney`.
- The hut takes the right and front of its footprint; the left and back stay empty.
- The straw is a little untidy at the roofs' tips, the door is rough up close, and the underside of a half-built roof shows
  plain blue, as the game paints every back.
- Seen in Blender, the file is a **mirror image** (door on the other side): the game mirrors it back. The renders show
  it as in the game.

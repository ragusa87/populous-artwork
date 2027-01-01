# a_building_hut_large_v01_game.glb

![Finished, from the front](a_building_hut_large_v01_game_front.png)

![Finished, from the back](a_building_hut_large_v01_game_back.png)

![Scaffold; 1 and 2 pieces of wood out of 3; roof off](a_building_hut_large_v01_game_stages.png)

![At its size in the game: default view, screen 1080 px high](a_building_hut_large_v01_game_size.png)

- **Prompt id:** none: made from a model, not generated
- **Tool / model:** Blender 5.3.1 and [our tools](../../../tools/), settings in
  [a_building_hut_large_v01_game.json](a_building_hut_large_v01_game.json); how: [tripo-to-game.md](../../../../../specifications/tripo-to-game.md)
- **Plan / licence terms:** as its parent; `surfaces.png` as for the [medium hut](a_building_hut_medium_v01_game.md)
- **Date:** 2026-12-30
- **By:** Claude Code, for the owner
- **Status:** candidate, a test of the way to the game: not production
- **Parent:** [a_building_hut_large_v01.glb](a_building_hut_large_v01.md)
- **References given:** none
- **Settings:** 2.1 cells per unit, turned 15 degrees, as the medium hut

## Prompt (exactly as sent)

None.

## Contents

| Mesh | Thatch | Clay | Tribe | Timber | Wood | Total |
|---|---|---|---|---|---|---|
| `Body` | 830 | 1,243 | 355 | 164 | 79 | 2,671 |
| `Scaffold` | | | | 828 | | 828 |

- **Size:** x -0.82 to 1.18, z -1.00 to 0.43, 2.10 cells high; footprint of a hut: 1.17 each way, plus eaves.
- **Door:** 0.09 cell left of the middle of the front (seen from the front), turned 15 degrees to the right.

## Rationale / review

**Works:**
- The medium hut with a floor on top: same width on the ground, clearly taller at the game's size.
- **Reads when half built or damaged**: walls, then the lower roofs; the upper floor is the last built and the first lost.
- Passes our check of the game's rules.

**To watch:**
- **Tried in a copy of the game** on 2027-01-01: its tests pass, and it looks right there. Not in the game itself yet:
  [instructions](../../../../../specifications/open-populous3-buildings.md).
- **Smoke would come out of the flag**: the game takes the highest point as the chimney. The file marks the roof's top (node `Chimney`, added
  2027-01-01 with `Door` on the threshold); the game reads `Door` today, not yet `Chimney`.
- **2,671 triangles, close to our limit of 2,700.**
- At two thirds built, the open lower roofs show blue backs around the frame.
- The frame of the upper floor stands on posts in the air until the lower roofs are built.
- The hut takes the right and front of its footprint; the left and back stay empty.

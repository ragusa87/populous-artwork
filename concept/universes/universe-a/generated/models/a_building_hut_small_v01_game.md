# a_building_hut_small_v01_game.glb

![Finished, from the front](a_building_hut_small_v01_game_front.png)

![Finished, from the back](a_building_hut_small_v01_game_back.png)

![Scaffold; 1 and 2 pieces of wood out of 3; roof off](a_building_hut_small_v01_game_stages.png)

![At its size in the game: default view, screen 1080 px high](a_building_hut_small_v01_game_size.png)

- **Prompt id:** none: made from a model, not generated
- **Tool / model:** Blender 5.3.1 and [our tools](../../../tools/), settings in
  [a_building_hut_small_v01_game.json](a_building_hut_small_v01_game.json); how: [tripo-to-game.md](../../../../../specifications/tripo-to-game.md)
- **Plan / licence terms:** as its parent; `surfaces.png` as for the [medium hut](a_building_hut_medium_v01_game.md)
- **Date:** 2026-12-30
- **By:** Claude Code, for the owner
- **Status:** candidate, a test of the way to the game: not production
- **Parent:** [a_building_hut_small_v01.glb](a_building_hut_small_v01.md)
- **References given:** none
- **Settings:** 1.325 cells per unit (the drum is as wide as the medium hut's), not turned

## Prompt (exactly as sent)

None.

## Contents

| Mesh | Thatch | Clay | Tribe | Timber | Wood | Total |
|---|---|---|---|---|---|---|
| `Body` | 700 | 1,185 | 259 | 232 | 81 | 2,457 |
| `Scaffold` | | | | 276 | | 276 |

- **Size:** x -0.57 to 0.53, z -1.00 to 0.13, 1.33 cells high; footprint of a hut: 1.17 each way.
- **Door:** in the middle of the front, facing it.

## Rationale / review

**Works:**
- One drum of the medium hut, same width, same door and band: the first size of the same house.
- **Reads when half built or damaged**: a ring of wall, then the whole wall with the frame showing.
- Passes our check of the game's rules.

**To watch:**
- **Tried in a copy of the game** on 2027-01-01: its tests pass, and it looks right there. Not in the game itself yet:
  [instructions](../../../../../specifications/open-populous3-buildings.md).
- **Smoke would come out of the flag**: the game takes the highest point as the chimney. The file marks the roof's top (node `Chimney`, added
  2027-01-01 with `Door` on the threshold); the game reads `Door` today, not yet `Chimney`.
- It fills only the front half of its footprint.

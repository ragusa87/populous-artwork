# Put our buildings in Open Populous 3: instructions for an agent

You are working in the game project, [open-populous3](https://github.com/ragusa87/open-populous3). Your task: replace the game's three huts, and later its boat hut (the
dock), with ours, for the mode without the original's files. The units have [their own instructions](open-populous3-units.md): do them
apart, in any order.

Written on 2027-01-01 against the game's commit `6e124b6`. **Read the code again before changing it**: names and lines may have moved.

| Building | Game's file (`assets/3d/buildings/`) | Ours | State |
|---|---|---|---|
| Small hut | `hut_small.glb` | [a_building_hut_small_v01_game.glb](../concept/universes/universe-a/generated/models/a_building_hut_small_v01_game.md) | **ready** |
| Medium hut | `hut_medium.glb` | [a_building_hut_medium_v01_game.glb](../concept/universes/universe-a/generated/models/a_building_hut_medium_v01_game.md) | **ready** |
| Large hut | `hut_large.glb` | [a_building_hut_large_v01_game.glb](../concept/universes/universe-a/generated/models/a_building_hut_large_v01_game.md) | **ready** |
| Dock (boat hut) | `boat_hut.glb` | pictures only: [sea side](../concept/universes/universe-a/generated/images/a_building_boat_v02.md), [land side](../concept/universes/universe-a/generated/images/a_building_boat_back_v01.md) | **no 3D model yet**: part 2 |

The other 12 models of the game stay as they are. Mixing them with ours for a while is fine.

## Rules

**The game project's `AGENTS.md` comes first**: read it whole. What matters most here:

- This repository is read only for you. If a model is wrong, tell the owner; do not repair it in the game's folder.
- **Never look at, copy or commit the original game's data.** Run and check everything with `--no-original`. With the original's files, the game
  draws the original buildings: that must not change.
- Only the picture changes. Footprint, door point, wood, number of people, where a boat is launched: nothing of that moves.
- Every asset has its line in `assets/CREDITS.md`, in the same commit.

**Ask the owner before a release** (you can work before the answer): under which licence the models ship. The huts' models come from Tripo3D; the
plan they were made on is not in their notes, so ask that too ([licence check](generation-pipeline.md): the units were made on Tripo Pro). The game's own buildings are CC0 1.0, this repository is LGPL-2.1.

## Part 1: the three huts

### 1a. The files

```sh
git lfs pull -I "concept/universes/universe-a/generated/models/*_game.glb"     # in a clone of this repository
```

Copy the three under the game's names (table above). Nothing to convert. **Do not copy `surfaces.png`**: it is the game's own. To check a file first:
`python3 concept/universes/tools/check_game_glb.py <file>` must end with `OK`.

Each holds `Body` and `Scaffold` in the game's ten materials, and two empty nodes:

- **`Door`**, on the threshold. The game already reads it and sends people through it. The doors of the medium and the large hut are 0.11 and 0.09
  cell beside the middle and turned 15 degrees: that is wanted, do not "correct" it.
- **`Chimney`**, at the top of the highest roof. The game does not read it yet: 1b.

Colours come from the materials and the shared atlas; only `Tribe` (band and flag) changes with the owner. Half built and damaged huts
need no other file: the game shows the lowest triangles first.

### 1b. The code

1. **Smoke.** `construction::chimney` takes the highest point of the model: on ours, that is the flag. In `generated_buildings.rs`, read the
   node `Chimney` as `Door` is read (the same search, by name, keeping the height; then to the drawn frame, as the other points: `GamePos`). In `kit_staged`
   (`buildings.rs`) use it when there is one, else `construction::chimney` as today. Add a test beside `a_door_marker_is_read_through_its_parents`.
2. **The generator.** `tools/generate_buildings.py` makes all 16 files, and its `--check`, part of `just test`, **fails** as soon as a hut is ours. Take
   the three names out of its list and remove what only they used; also where its tests and `tools/preview_buildings.py` expect 16 files. Without this, `just generate-buildings` would put
   the old huts back.

**Tried on 2027-01-01** in a throw-away copy of the game at `6e124b6`, with the three huts and point 1 (without its test): all 1,145 tests of `game-client`
pass. Seen in headless pictures: the three sizes from the front and the back, blue and red, the small hut half built, smoke
from the roof. **Not seen**: people going through the doors, the medium and the large hut half built, explosions, yellow and green. Not run: the other crates' tests. `generate_buildings.py
--check` failed on `hut_small.glb`, as point 2 says.

### 1c. Papers, in the same commit

- `assets/CREDITS.md`: the line of `3d/buildings/*.glb` says "16 models" made by a script. Give the three huts their own line: POP: Priestess Of Plenty contributors; pictures
  as in the note of each (some tools are still to be filled in: ask the owner), models with Tripo3D, reduced and coloured by the scripts of this repository; licence as the owner decides.
- `assets/3d/buildings/README.md`: which files the script makes and which it does not; the nodes `Door` and `Chimney`; the smoke; the licence.
- `docs/specs/assets.md` (Buildings, Construction, the kit), `docs/specs/buildings.md` ("On screen", "Doors").

### 1d. Check

`cargo fmt --all`, `just test`, then **look**, always `--no-original`, with `POP3_START=sandbox-buildings`:

| Scene | What to see |
|---|---|
| `FOCUS=56,70 DISTANCE=12 PITCH=40` and the same with `YAW=0`, `90`, `180` | the three sizes side by side: one family, growing; nothing under the ground |
| `FOCUS=52,52 DISTANCE=22 PITCH=45` | each hut at every stage: scaffold, one and two pieces of wood, damaged |
| the four tribes, and nobody's | band and flag in the tribe's colour, nothing else |
| people going in and out (`BRAVES`, `CREW`) | through the door, not through the wall beside it |
| people inside | smoke from the top of the straw roof, not from the flag |
| a hut growing from small to large; one exploding | no jump of place; no slowdown |

### Known, and accepted for now

- The huts fill the front of their footprint; the back stays empty.
- Half built, the underside of the roof is plain tribe colour, as for the game's own models.
- The upper floor of the large hut stands on posts in the air until the walls below are built.
- The door does not open.

## Part 2: the dock

**Do not start before its 3D model is in this repository** as `a_building_boat_v01_game.glb`. Until then the game keeps its own. Do not model
one yourself from the pictures.

### 2a. Before that, in this repository (the owner, then an agent here)

1. **The owner** gives Tripo3D both pictures, sea side as front and land side as back: by parts, 20,000 triangles, no remesh
   ([tripo-to-game.md](tripo-to-game.md)).
2. **An agent here** files the model with its note and writes its `_game.json`. Our tool is made for round huts. To add: a scaffold for a straight hall (posts and
   beams in place of `drum_frame`), a top for `Chimney` without `drums` (or none: a dock need not smoke), and in `check_game_glb.py` the jetty's longer reach on +Z.

What the file must be, in cells, in the file's frame (the centre at 0, ground at height 0):

| | Size |
|---|---|
| Shed: posts and walls | x -1.17 to 1.17, z -1.00 to 0.74; roof edge up to 0.12 further |
| **Land side, people come in** | -Z: open, **no post in the middle**; `Door` at x 0, on the edge of the shed |
| **Sea side** | +Z: the jetty, no further than z 2.10, on **one half** of the side; the other half free, for the boat to leave |
| Height | under 3; nothing below -0.04, so the jetty's posts stop at the ground line |
| Triangles | 2,700 at most, among them `Tribe`: the bands on the corner posts and the pennant |
| Built with | 5 pieces of wood: readable at each of the 5 stages |

Where the two pictures disagree, the cradle stands in the half **without** the jetty (as on the sea side), and there is no post in the middle of the land side (as on the land
side). The cradle is empty: no boat in the model, and none of the water.

### 2b. Then, in the game

1. Copy it as `boat_hut.glb`, take `boat_hut` out of the generator too, and do the papers as in 1c.
2. The test `kit_covers_named_kinds_with_valid_geometry_and_footprints` holds the sizes above.
3. Look at it on a shore (`POP3_START=sandbox-vehicles`), for the four facings: the floor on land, the jetty over the water, people coming in from the land, the new boat leaving beside the
   jetty and not through it.
4. **Later, a separate change, to propose first**: show the boat being built in the cradle (owner, 2026-12-30: "the inside will show the boat later"). The game
   knows how far the boat is (`GameMap::launch_progress`) and has its model (`vehicle_kit.rs`).

## Done when

- The checks of 1d pass, and the owner has seen pictures of the three huts, built and half built.
- `just test` passes, with no test removed or weakened; those that count the generated files now count what is really generated.
- The papers are up to date.
- What you left undone is in `docs/todo/buildings.md`. The dock is there as waiting for its model.

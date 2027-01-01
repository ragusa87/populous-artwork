# From an image to a building in the game

How a building goes from one picture to a file the game can load, tried on the three huts of Universe A:
[small](../concept/universes/universe-a/generated/models/a_building_hut_small_v01_game.md),
[medium](../concept/universes/universe-a/generated/models/a_building_hut_medium_v01_game.md),
[large](../concept/universes/universe-a/generated/models/a_building_hut_large_v01_game.md). During the concept phase
the result stays beside its source, as a test; nothing goes to `production/` before a direction is selected.

## 1. The image

One building, centred, whole, on a plain light background, no other object. One door at ground level on the front.
Write "one door only, on the front; plain wall at the back": Tripo makes up what it cannot see.

## 2. Tripo3D

- **Generate by parts**: roof, walls, door and flag come out as separate meshes. We then colour each part by name, the walls are
  hollow, and the tribe colour is easy to set apart.
- **20,000 triangles** are enough: the result is as good as from 375,000, in a smaller file (3 to 4 MB with textures, against 9).
- **No remesh**, neither triangles nor quads: on the medium hut it left holes in the door, the flag and the walls. A GLB
  stores triangles anyway, and Blender reduces the full model without holes.
- **Textures: helpful, not needed.** The game does not read them (step 4), but they show where the tribe colour, the door
  and the pole start and end, for the zones of step 3.
- File the GLB untouched, with its sidecar.

## 3. The settings file

`<model>_game.json`, beside the model. Lengths are in the source's units, in Blender's axes (Z up, front towards -Y).

| Key | Meaning |
|---|---|
| `source`, `output` | file names, beside the settings |
| `place` | `scale` (cells per unit), `turn` (degrees), `half` (the footprint, half its width in cells), `front` (where the front goes, in cells) |
| `door`, `door_half` | the door's place on the ground and half its width |
| `walls` | the part that must stay within the footprint |
| `drums` | per round room: `axis`, `radius` at the foot, `head` radius at the top of the wall, heights of `base`, `wall` and `peak`, and `tip`, the roof's top if it is off the axis |
| `parts` | per part: `triangles` to keep, `material`, optional `smooth`, `zones` and `lining` |

Zones cut a part along a clean line and give one side another material: `band` (between two heights), `outline` (a convex
shape seen from the front, listed anticlockwise), `beyond` (past a point on an axis, above a height). `lining` adds the
inner side of the walls and a floor: Tripo's walls are a single skin, and the game paints its back plain tribe blue.

When Tripo cuts a wall in several pieces, give `part` the list of them and `weld`, the largest gap to close between their
edges: reduced one by one, they come apart.

For one building in several sizes, choose each `scale` so that the same thing has the same size in all: the huts' round
room is 1.1 cells wide in the three.

To find these numbers, open the source in Blender and read them from the front view (numpad 1).

## 4. What the game expects

Read in open-populous (`crates/game-client/src/generated_buildings.rs`, `assets/3d/buildings/README.md`) on 2026-12-30:

- Two meshes, `Body` and `Scaffold`, plain triangles, no node transforms.
- One unit is one cell, Y up, ground at 0, under 3 high, front towards -Z. A hut's footprint is 1.17 cells each way from
  the centre, plus 0.12 for eaves. The file is a mirror image of what is seen: the game mirrors it.
- Ten materials in a fixed order (Clay, Wood, Timber, Thatch, ThatchShade, Stone, Dark, Tribe, Linen, Ember), each a colour
  times its tile in the shared `surfaces.png`. The model's own texture is ignored. Only `Tribe` changes per player.
- **Building and damage** keep the lowest triangles, in proportion to the wood: no stage models to make.
- **The discovery animation** cuts the file into at most 200 runs of triangles: the tools store neighbours together.
- **An explosion** throws every triangle: about 2,000 to 2,700 for a building, not more.

## 5. Commands

Blender 5.3 or later and Python 3, nothing to install. From the repository's root:

```sh
T=concept/universes/tools
M=concept/universes/universe-a/generated/models/a_building_hut_medium_v01_game
blender -b --factory-startup --python-exit-code 1 -P $T/to_game.py -- $M.json
python3 $T/check_game_glb.py $M.glb
blender -b --factory-startup --python-exit-code 1 -P $T/render_game.py -- $M.glb /tmp/renders
python3 -m unittest discover $T
```

The same Blender on another number of processors may change the last digits of the file (a millionth of a cell).

`check_game_glb.py` reads the written file alone and shares no code with the writer. For another building give its
footprint (`--half`, `--offset`, in cells). `render_game.py` takes the building's pieces of wood as a last argument (3 for a hut).

## 6. Look at it

The check cannot tell if it looks right. In the renders: no blue specks on the finished building (a face turned the wrong way, or the lining
coming through: raise its `gap`), the door faces the front, the stages read as a building going up, and it is recognisable
in the small picture.

## 7. In the game

**Instructions for an agent working in the game: [open-populous3-buildings.md](open-populous3-buildings.md).** The three huts were tried in a copy
of the game on 2027-01-01 (tests pass, pictures looked at); they are not in the game itself yet. To try one: replace its file in `assets/3d/buildings/` (`hut_medium.glb` for the medium one), then run the game's tests. Its
`generate_buildings.py --check` will complain, as that file would no longer be made by its script. With the original
game's files installed, the game draws the original buildings instead.

## Known limits

- **Door off the middle**: the game sends people to the middle of the front. Tried on the medium hut: as is, 0.30 cell
  off; made 14 % smaller, 0.10; turned 15 degrees at full size, 0.11 (kept). Better: a door in the middle of the image.
  The file now marks its door with an empty node, `Door`, and the game sends people through it, wherever it is on the front.
- **Smoke** comes from the highest point: the flag, if there is one. The file marks the roof's top with a node, `Chimney`, which the
  game has to learn to read.
- The scaffold is made for round rooms; a straight hall needs its own.
- A room upstairs (the large hut) is one more drum with its own `base`: its frame stands in the air until the walls below
  are built.
- **The door does not open**: see the open question in [building-states.md](building-states.md), section 4.

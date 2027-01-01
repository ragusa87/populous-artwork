---
name: unit-sprites
description: Turn a unit's 3D model (a Tripo3D .glb of a brave, warrior, preacher, spy, fire warrior, wildman or Shaman) into an animated unit and then into the game's sprite pictures, with the movements already chosen by the owner. Use it when a new or changed unit model arrives, or when asked to rig, animate, bake or make sprites for a unit.
---

# From a unit's 3D model to the game's pictures

The movements are chosen and saved (`tools/pose-theatre/export/`). This skill puts them on a new model and draws the pictures.
Run everything from `tools/pose-theatre/`. Steps 1 to 4 were tried from start to finish on `a_unit_shaman_v01.glb` and `a_unit_warrior_v01.glb` (2026-12-31).

## Before you start

- **Is there a real model?** Only units with their own 3D model go through this. All seven have one now. `base` in `page/data/bodies.json`
  is the hidden figure the movements were made on: do not draw pictures from it.
- Pull only the model you need, the owner's connection is slow: `git lfs pull -I "<path of the .glb>"`.
- The model must be a T-pose, facing the front view. A skeleton of Tripo's own inside is ignored; its joints are a
  good check of step 2. FBX: ask for a GLB export (converted by hand, the pictures come out upside down: skin patches on the skirt).
- **Nothing goes in `production/`** until the owner has selected a direction. Trial pictures go to a scratch folder; show them,
  commit them only if asked, with a sidecar and a line in `GALLERY.md` (`AGENTS.md`).
- The game project (`open-populous3`) is read only: propose changes there, never make them without the owner's agreement.
- Needs: Python with NumPy, SciPy, Pillow and scikit-image; Node with Playwright; the npm packages `three@0.147` and
  `meshoptimizer`, installed outside the repository:
  `export NODE_MODULES=<folder>/node_modules THREE=$NODE_MODULES/three/build/three.min.js`.

## 1. Make the model light

```sh
node simplify.mjs <model>.glb <scratch>/light.json 20000
```

**Patches on the skirt or the hair?** That part has two sets of texture coordinates: add `uv2` at the end of the command.

It keeps the parts and their textures. "Shape off by" should stay under about 1%; if not, ask for more triangles (at most
65,000 points in all).

## 2. Put the skeleton in

```sh
python3 fit_model.py guess   <scratch>/light.json units/<kind>.json
python3 fit_model.py picture <scratch>/light.json units/<kind>.json <scratch>/fit.png
```

**Look at both pictures** (`fit.png`, the joints; `fit_parts.png`, the parts with their numbers), correct
`units/<kind>.json`, and draw again until it is right. The guess is only a start. Example: `units/shaman.json`.

- `joints`: shoulder, elbow and wrist in the middle of the arm; hip joints inside the pelvis, not at the belt; `head` at the top
  of the neck; `foot` at the ankle. Left (`L`) is the unit's own left, +X.
- `top`: the top of the **head**, not of feathers or a hat. `height`: 1.6 for a normal adult.
- `kind`: replace `NAME`.
- `bind`: what each loose part follows, by part name (a pattern). Hair, mask, hat, feathers: `"head"`. Long braids:
  `["head","neck"]`. Skirt, belt and what hangs on them: `"skirt"`. A bare chest in several parts: nothing, or gaps open at the shoulders. Top: `["chest","spine","hips"]`. Limbs need nothing.
- `tribe`: the names of the materials in tribe colour (`mat` in `light.json`). It works when the model comes in parts; if the
  colour is painted together with skin in one part, tell the owner that the part must be split
  ([tribe-colour.md](../../../specifications/tribe-colour.md)).

```sh
python3 fit_model.py add <scratch>/light.json units/<kind>.json
# joins visible at knees, ankles or elbows, or dark palms: first join.py (see units/brave.json, "join"), then add with joined.json
# (cloth in many pieces, gaps at belt and shoulders: "lining" with "inside", see units/spy.json)
# shoes: "shoes" in units/<kind>.json (model, colour, sole), see shoes.py; every unit wears some (owner, 2026-12-31). Bare feet in the model are best
# missing triangles in the skin, cloth or hair (look at the model from close): run simplify.mjs with 60000, then join.py with "sheet", see units/wild.json;
#   slow (minutes): a 4th argument, names with commas, does only those parts
# python3 join.py <scratch>/light.json units/<kind>.json <scratch>/joined.json
```

**Then look at the unit large, from the back, with raised arms, stepping, sitting and bowing**: small pictures hide the faults of
Tripo's models. The cures are in `units/warrior.json`, explained at the top of `fit_model.py`: `skin` (dark shadows painted under the
arms), `sleeve` (the arm's end sticking out of the vest), `lining` (no belly or thigh under the clothes), `skirt` (a leg coming
through; `shin` and `back` for a dress longer than the knee), `pale` (a hidden edge left white), `under` with `out` (a sash sinking in the vest), `cut` (loose bits). Black, unpainted places are filled by themselves.

**A weapon in the hand** (`props/<name>.json`, `hold` in `bake/<kind>.json`; `null` for a pose with empty hands) has two traps: it goes
through the head in poses with raised fists (`turn` tilts it), and it **passes beside the enemy**, as the movements were not made for it.
`bone.py` turns the chest into the blow and measures the distance; check with `python3 bone.py` and
`node tests/staff-hits.js out.jpg bone` (0 or less: it touches). Something in both hands, flames that stay upright, a ball that grows and
leaves: `bake/fire.json`. A thing that opens: `book.py`, `book` in `bake/preacher.json`.

To replace a unit's model, use its name as `kind`. Never use `base`: the movements were made on it.

Shorter arms than the shared body are normal: `adapt.py` handles them. Two more settings, both used in `units/shaman.json`:

- `arms`: longer arms, **only if the owner asks**. The bare skin between the bracelets takes the length, so bracelets and hands
  keep their shape. Up to about 1.6 times the skin's length was fine on the Shaman.
- `under`: for models made of open parts. `tuck` pushes the lower edge of the belly inside the belt (cures pinholes at the
  waist); `thin` makes the thigh thinner under the skirt (cures skin showing through in a stride).

## 3. Fit the movements, and judge them

```sh
python3 export.py                                  # writes export/unit_<kind>.glb, with all the movements
node tests/units.js <kind> <scratch>/moves.jpg     # three moments of each movement
```

Look for: feet above or under the ground, hands through the body or not meeting, bits floating behind the unit (a part bound to the
wrong joint: step 2), a torn skirt, a neck that folds. Also open the page (`README.md` "See it"): the new unit is in the "Unit"
choice. The page's private copy on claude.ai is the owner's: update it, do not make another.

**Only the unit's own poses** (`who.py`): never show or test a unit with another's staff, fireball, bone or book.

The movements themselves are the owner's choice: do not change one to hide a fault of the model.

## 4. Draw the pictures

Copy `bake/shaman.json` to `bake/<kind>.json`: `glb`, `head` (the `height` of step 2), `tribe` (`["tribe"]` if step 2 named some),
`tribe_hue` (the hues, in degrees, that
turn to the tribe's colour inside those materials, `[190, 262]` for blue, so painted trim stays; without it the whole material
turns), `armed` (`true` for a unit that goes back to guard with a weapon), and `poses`: the game's pose and the movement to use.
Which poses a unit needs: [unit-poses.md](../../../specifications/unit-poses.md). Names: `export/moves.json`. When several
versions of a pose were kept, ask the owner which one, or whether to use them all.

**A tool or weapon in the hand:** make it light with `simplify.mjs`, write `props/<name>.json` (length, where the hand holds it,
a colour to change), run `python3 prop.py <scratch>/light.json props/<name>.json`, then in `bake/<kind>.json`:
`"hold": {"*": {"glb": "../export/prop_staff.glb", "joint": "gripR"}}` (`"*"`: every pose, or one line per pose). Example:
`props/staff.json`.

**A long tool must not go through the unit.** `staff.py` does it for the Shaman: `HOLD` lists her poses and how she holds the staff
in each, the solver moves arm, wrist and grip. After `export.py`, `python3 staff.py` checks every frame on the whole body: it must
end with "0 to look at". Then look at the pictures too. For another unit with a long tool, give it its own list.
A stone or metal that is not the tribe's must not be pink, nor look like a tribe's colour.

```sh
node bake/bake.js bake/<kind>.json <scratch>/out             # all
node bake/bake.js bake/<kind>.json <scratch>/out idle,walk   # a few
```

**For the game**, all units or some, with the game's pose names, timing and 255 colours: `python3 bake/game.py <scratch>/game [brave,wild]`.
Which picture goes where is in `bake/game.json`. How to put them in the game:
[open-populous3-units.md](../../../specifications/open-populous3-units.md). A pose in `bake/<kind>.json` can also be an object (`from`, `to`, `frames`, `tint`...):
see the top of `bake/bake.js`.

It writes the packed pictures, their index, and `<kind>_check.png`: **look at it**. The returns to guard are added by themselves
as `<pose>_return`.

- **Drowning: only the body**, cut at the water. No ring, no ripple, no splash (owner, 2026-12-31). The game's own `unit-baker`
  still draws a line of ripples (`finish.rs`): tell the owner if the pictures are to be made there.
- Pink is right: it is the key colour the game replaces by the tribe's.
- A line `WARNING ... goes out of the cell` means a cut picture: make the cell larger (`W`, `H`, `FX`, `FY` in `bake.js`).

## 5. Show and save

Show the owner the check picture and the size in MB, and say what was not tested. Commit on `main` (`AGENTS.md`): the
`units/` and `bake/` settings, `page/data/` and `export/`, after the owner has seen the result.

## Known limits

- **In the game**: tried in a throw-away copy on 2026-12-31, all its client's tests pass ([what was seen](../../../specifications/open-populous3-units.md)).
  Only with `bake/game.py`: the game refuses pose names it does not know. Guard and returns to guard: `--later`, once the game's code plays them.
- Colours and light are close to the game's baker, not identical.
- All the Shaman's poses together make about 2,000 pictures, 22 MB: more than the game loads per unit today.
- Hair and clothes do not move by themselves.
- `drown` sinks by itself while the game sinks the body too: see `unit-poses.md`, "Differences with the game".

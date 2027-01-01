# Put our units in Open Populous 3: instructions for an agent

You are working in the game project, [open-populous3](https://github.com/ragusa87/open-populous3). Your task: replace its stand-in units with
the seven units of this repository, then make the game play what they can do. This file is all you need to start; links say where
the details are.

Written on 2026-12-31 against the game's commit `6e124b6`. **Read the code again before changing it**: names and lines may have moved.

## The result wanted

With `--no-original`, the seven units are ours, with all their poses: Shaman, Brave, Warrior, Preacher, Spy, Fire Warrior,
Wildman. The mode with the original's files does not change at all.

| Ours (`tools/pose-theatre/bake/`) | Game's name | Always true |
|---|---|---|
| `shaman` | `shaman` | always has her staff; the only one with a staff |
| `brave` | `brave` | the only one who chops, carries, builds; one axe for chopping and building; log under the arm |
| `warrior` | `warrior` | bone club in fights |
| `preacher` | `preacher` | a woman; a book, open when she preaches |
| `spy` | `spy` | empty hands; the game draws the fire on the wall |
| `fire` | `firewarrior` | a fireball in the hands, gone when thrown |
| `wild` | `wildman` | no tribe colour, never fights, eats and drinks |

Never show another combination (a Warrior with a staff, a Wildman punching), not even in a test picture.

## Rules

**The game project's `AGENTS.md` comes first**: read it whole. What matters most here:

- Work in the game's repository. This one is read only for you; if a picture is wrong, tell the owner.
- **Never look at, copy or commit the original game's data.** Run and check everything with `--no-original`.
- Every asset has its line in `assets/CREDITS.md`, in the same commit.
- Only a plan marked *ready* by the owner is carried out (`docs/plans/README.md`). Step 1 below is asked for by the owner; for each
  part of step 2, propose first.
- Units are drawn as sprites (pictures), not as 3D models. Do not change that.

**Ask the owner before anything is released** (you can work before the answers):

1. **Licence.** The seven bodies, the staff, the fireball, the bone, the log and the shoes were made with Tripo3D from Nano Banana pictures, on the
   owner's Tripo Pro plan (confirmed 2027-01-01). Tripo says paid users may modify and distribute what they make; the terms were not read in
   full ([licence check](generation-pipeline.md)). The owner must still say under which licence the pictures ship. This repository is LGPL-2.1.
2. **Size.** Ours are 24 MB of pictures against 14 MB today, inside the program.
3. **The old models**: `assets/3d/characters`, `crates/unit-baker` and `just bake-units`. Running it would overwrite ours. Proposal: remove
   them, once the owner agrees.

## Step 1: the pictures

### 1a. Make them

In a clone of this repository (`git lfs pull -I "tools/pose-theatre/**"` is enough). Needs Python with NumPy and Pillow, Node with
Playwright and its Chromium, and the npm package `three@0.147`, installed outside the repository:

```sh
export NODE_MODULES=<folder>/node_modules THREE=$NODE_MODULES/three/build/three.min.js
cd tools/pose-theatre
python3 bake/game.py <scratch>/units              # the seven, about 1 minute each
python3 bake/game.py <scratch>/units brave,wild   # some only
```

For each unit: `<name>.png` and `<name>.txt`, in the game's own format (`unit-atlas 1`), and `<name>_check.png`, to look at. Copy the
`.png` and `.txt`, not the check pictures, to `assets/units/`. Do not edit them by hand: what each pose holds is in
[bake/game.json](../tools/pose-theatre/bake/game.json).

Already as the game wants it, do not do it again: the size (as high as today's units), feet (test `feet_on_the_ground`), outline, hard edges, the pink that turns into the tribe's colour,
drowning cut at the water without a ring, no turning in the air (the game turns the body), charred pictures for `carbonized`.

**Three limits of the loader** (`crates/game-client/src/units/sheets.rs`):

- a pose name it does not know makes it refuse the unit's **whole** file, so poses of step 2 need the code first;
- all tribes together must stay under 65,536 colours per unit: ours have 255;
- the index must be, letter for letter, what `unit_atlas::write` gives, comments included.

### 1b. The code

All in `crates/game-client/src/units/sheets.rs`:

1. `bundled`: the Wildman gets his own file, `baked!("wildman")`, and is no longer the Brave in a hide colour: remove `WILD_HIDE`. Nothing in his
   pictures is pink, so recolouring leaves him as he is.
2. `plays(kind, pose)`: today a hand-written list that says no to most poses. Let it answer from the index itself: yes when the unit's
   `.txt` has the pose. It is called for each unit and each frame drawn: work it out once (a `LazyLock` with one bit per pose),
   do not read the text each time.
3. `pose_name`: `Preach`, `PreachRaise`, `PreachHold` and `PreachHigh` share the name `preach` today. Ours are four: `preach`,
   `preach_raise`, `preach_hold`, `preach_high`.

Where a unit has no picture for a pose, `Pose::fallback` still decides. That is wanted: a Shaman never sits down to listen, a Wildman never fights.

**`hack` (hitting a building): all who fight have it since 2027-01-01.** The Preacher, the Spy and the Fire Warrior (fire in the hands) used to stand still there; they now hit the wall with
both fists, as the Brave does. Same pose name, 9 pictures: make their three files again (`preacher,spy,fire`) and copy them, no code to change.

**Tried on 2026-12-31, in a throw-away copy of the game** at `6e124b6`, with exactly these three changes and these files: `cargo fmt` clean, all 1,145 tests of
`game-client` pass, unchanged (the other crates were not run). Seen in headless shots: the seven units standing, walking, going to a fight and thrown in the air, in blue and in
red. **Not seen in the game yet**: chopping, carrying, building, blows, the sermon, setting fire, drowning, dying, yellow and green. The pictures of those were
checked, not their timing in the game.

### 1c. Papers, in the same commit

- `assets/CREDITS.md`: replace the line of `units/<kind>.png`. Authors: POP: Priestess Of Plenty contributors; made with Nano Banana and Tripo3D, movements and pictures by
  scripts of this repository. Name also what comes from others, all **CC0 1.0**: movements from Quaternius (Universal Animation Library) and
  Kay Lousberg (KayKit), [the full list](unit-pose-sources.md); the Preacher's book, Kay Lousberg
  ([licence](../tools/pose-theatre/props/kaykit/LICENSE.txt)); the Brave's axe, Quaternius ([licence](../tools/pose-theatre/props/quaternius/LICENSE.txt)).
- `docs/specs/unit-art.md` ("Baked atlases", "Stranded sheet", "Planned poses"), `docs/specs/assets.md` (Followers, Wildmen).
- Tick or correct: `docs/todo/units.md` ("CC0 art"), `docs/todo/art.md` (characters from a new 3D model), `docs/todo/buildings.md` (jump and hammer).

### 1d. Check

`cargo fmt --all`, `just test`, then **look**, with `just shot` and `just video`, always `--no-original`. The variables that set up a scene are in the
game's `AGENTS.md` (`just shot`). To start: `POP3_START=sandbox-units FOCUS=53,65 DISTANCE=6 PITCH=35 just shot out.png --no-original` shows most units;
`CONVERT=64,71 CONVERT_TICKS=1 GAME_SPEED=0` with `FOCUS=64,72` a Wildman.

| Scene | What to see |
|---|---|
| the seven units standing and walking, in the four tribes | the right unit, clear at normal zoom, feet on the ground, only cloth in the tribe's colour |
| Brave at a tree | axe in both hands, blade towards the tree |
| Brave carrying wood; at a building site | log under the arm; kneeling, one axe blow at a time |
| fight | blows start at their first picture, the bone and the staff reach the enemy |
| sermon | the Preacher's book opens and goes up; listeners sit down, then stay seated |
| Spy at a wall | bends down once, then stays down, never standing up between two loops |
| Fire Warrior throwing | the ball leaves the hand when the game's shot appears |
| drowning; thrown by a blast; dying | upper body only; no double turn; ends lying, and stays so |
| Wildmen | natural colours, eating, drinking, never in a tribe's colour |

## Step 2: what the game's code does not play yet

Our movements exist; the game needs new code. One small commit each, most useful first. `python3 bake/game.py <out> --later` adds all the
pictures marked *later*, `--later=guard,strike_return` only those named; add their names to `Pose`, `Pose::ALL`, `pose_name` and `fallback` **in the same commit** as the files.

1. **Stranded and victory.** The game draws a unit without a path in plain `idle`, and uses `stranded` for the winners' cheer. So in step 1 our `stranded`
   pictures are the cheer. Wanted: *later* `victory` for the winners, *later* `unreachable` (one arm reaching up) for `Action::Stranded`. The winners
   also hop by code (`victory_bounce`): our cheer already jumps, keep one of the two.
2. **Balloons pedal backwards**, boats forwards: *later* `pedal_back`.
3. **Shoved**: today one still picture, falling. *Later* `shoved_fall`: ten, played once, then held.
4. **Start at the first picture**: `chop`, `hack`, boarding, leaving a vehicle and the taunts run on a common clock and can start in the middle.
   The taunts last 12 turns: play each once, from its start (the bend of the knees comes once, not twice).
5. **Disguised Spy**: drawn with the pictures of the unit they imitate, who has no `set_fire`, so they pray at the wall. Use the Spy's own
   pictures there (first check in `docs/specs/units.md` that this does not give them away too early).
6. **Guards dancing**: the code adds a hop because the old pictures had none. Our `jump` has one: keep one of the two.
7. **Spirit**: ours is a pale standing body, opaque. See-through and rising is for the code.
8. **Listening**: between standing and sitting the pictures are a simple blend, the feet slide a little. Tell the owner if it shows.
9. **Smoother fights**: see below.

### Smoother fights

Today a fighter goes from the end of a blow straight to plain standing, or to one picture of walking. Ours go back to guard in 2 or 3 pictures, then stay on guard:

```sh
python3 bake/game.py <out> brave,warrior,preacher,spy,fire,shaman --later=guard,strike_return,trade_return,kick_return,reel_return
```

| Pose | When | Pictures |
|---|---|---|
| `guard` | `Stance::OnGuard`, in place of `idle`: fists up, the club or the staff ready | 5, looped |
| `strike_return`, `trade_return`, `reel_return` | just after `strike`, `trade`, `reel` | 2 (3 for the Warrior's `strike`), once, **one a turn** |
| `kick_return` | just after `kick`: the Warrior only, the others already end on guard | 2 |

**`guard` and the returns go together**: a return that ends in plain standing is still a jump. A unit has no file entry for a return it does not need (the Shaman's `strike`): go to `guard` at once.

What worked in our trial, in the client only, without touching the simulation:

- Remember for each unit its last blow (`strike`, `trade`, `kick`, `reel`) and the last turn it was seen at. Forget units that are gone, and all of them when a new game starts (our trial did not).
- While its action is still `Melee` and its pose would be guard or walking, show picture *n* of the return, *n* being the turns since that blow ended; past the last one, go on as usual.
- In a duel between two fighters the game leaves exactly 2 turns between blows, `ToPlace` then `OnGuard`: the return fills them. With only `guard`, one picture of walking would flash in between.
- **Not with the original's files**: there, nothing changes (`original_art`). `Guard` falls back to `Idle`.
- In `Pose::ALL`, keep the order of `enum Pose`, or units get each other's pictures.

**Tried on 2027-01-01** in a throw-away copy at `6e124b6`, with the three changes of step 1, these pictures and the points above: all 1,145 tests of `game-client` pass. The turn by turn
log of one duel shows the 2 free turns after each blow. **Not seen moving**: our machine draws 2 images a second. Look at it with `just video`, and at the Preacher, Spy and Fire Warrior
hitting a building.

Two more, for later: `shoved_return` (5 pictures, getting up) only follows `shoved_fall` (point 3), not today's single picture. `throw_return` brings the Fire
Warrior back to guard after a shot; the game has him stand between shots, so it is only useful if he waits on guard there.

When the game plays each pose, and what each means to the owner: [unit-poses.md](unit-poses.md).

## Done when

- The checks of 1d pass and the owner has seen pictures or a video of each scene.
- `just test` passes, with no test removed or weakened. If one no longer makes sense (the Wildman wearing the Brave's clothes), say so and
  replace it.
- The papers are up to date, and the three questions have an answer before a release.
- What you left undone is in `docs/todo/units.md`.

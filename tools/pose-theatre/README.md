# Pose theatre

The page where the unit animations are judged and chosen, and the code that makes them. It plays a whole fight in the order
of the game, every pose with its variations, and the duels. The owner prefers it to `tools/unit-motion` (2026-12-30).
Private copy of the page on claude.ai: <https://claude.ai/artifact/AAfsuRc6TfwCWtjaexntoB>.

The choices are in [unit-pose-sources.md](../../specifications/unit-pose-sources.md), what each pose is for in
[unit-poses.md](../../specifications/unit-poses.md).

## See it

```sh
python3 -m http.server -d tools/pose-theatre/page
```

Then open <http://localhost:8000>. It loads three.js from the internet.

## Rebuild

Needs Python with NumPy and SciPy (`all` also needs scikit-image and Pillow), and two CC0 clip libraries:

- `UAL`: a clone of <https://github.com/J-Ponzo/gltf-universal-animation-library> (Quaternius);
- `KAYKIT`: the folder `files/kaykit-animations` of the npm package `@nice2dev/assets-3d-games` 1.1.0 (Kay Lousberg).

```sh
UAL=<folder> KAYKIT=<folder> sh tools/pose-theatre/build.sh        # the animations
UAL=<folder> KAYKIT=<folder> SHAMAN_TEX=<folder> sh tools/pose-theatre/build.sh all   # and the bodies
```

`SHAMAN_TEX` holds the `*_part_<n>_basecolor.jpg` pictures of the Shaman's Tripo3D export.

## Files

- `poses.py`: every variation, as body positions at a few moments, or taken from a library.
- `rig.py`, `arms.py`: the shared skeleton of 17 joints, arm and leg solving, moving library clips onto it.
- `bodies.py`: the clay test figures. All units are now real models, settings in `units/`; running this file again leaves the real models as they are.
- `returns.py`: the short returns to guard, and the steps with a weapon in hand.
- `out.py`: writes `page/data/clips.json`.
- `adapt.py`: fits a movement to a body of other proportions. `export.py`: writes [export/](export/README.md), the files to reuse.
- `page/app.js`: the page: the fight, the duels, the cards, the choices, the "Like in the game" view.
  Feet stay planted and step when the unit moves or changes pose (`feet` in `Actor`).
- `simplify.mjs`, `fit_model.py`, `units/`: put the shared skeleton in a new 3D model. `bake/`: a unit's pictures for the game.
  The steps: the skill [unit-sprites](../../.claude/skills/unit-sprites/SKILL.md).
- `join.py`: makes one skin of an arm or leg that Tripo delivered in several pieces; with `sheet`, also closes missing triangles in skin, cloth and hair
  (the Wildman, `units/wild.json`).
- `shoes.py`: puts the shoes on a unit (`shoes` in `units/<kind>.json`); `fit_model.py add` does it by itself.
- `prop.py`, `props/`: a tool or weapon ready to be held (the Shaman's staff, the Fire Warrior's fireball, the Warrior's bone, the Brave's log).
- `book.py`, `props/book.json`, `props/kaykit/`: the Preacher's book, which opens and closes, and how she holds it. The book is KayKit's
  (Kay Lousberg, Adventurers 1.0, CC0 1.0: `props/kaykit/LICENSE.txt`).
- `axe.py`, `props/axe.json`, `props/quaternius/`: the Brave's axe and how the hands hold it, for chopping and building (Quaternius, CC0 1.0).
- `bake/game.py`, `bake/game.json`: the seven units' pictures exactly as the game loads them, see
  [open-populous3-units.md](../../specifications/open-populous3-units.md).
- `who.py`: which unit has which movement, tool or weapon. Change it there, then run `export.py`.
- `staff.py`: the Shaman's own poses, always with her staff, which never goes through her (`data/staff/`: the saved results).
- Page: choose the blue and the red unit at the top. Every pose is undefined until marked Keep or Drop; the text to copy lists only those marks.
- `tests/`: pictures and checks with Playwright, for example `node tests/sim.js` (long fights, no errors) and
  `node tests/sheet.js out.jpg taunt_hide,taunt_wave` (moments of each clip). `THREE` gives the path of `three.min.js`
  0.147.

## Transitions, tested on sprites

Sizes in base pixels: a unit is 34 high, drawn 4 times finer. Largest move of the head, a hand or a foot from one picture to
the next, over the full fights (`tests/transitions.js`, 2026-12-30):

| Change of pose | Typical | 1 in 10 is over |
|---|---|---|
| straight cut | 8.5 | 16.5 |
| pictures drawn in advance ("Game pictures") | 3.3 | 11.6 |
| smooth, ideal | 1.6 | 7.9 |

- **Worth it:** one to three pictures between two poses, and feet that step instead of sliding (`tests/feet.js`). Feet near the
  ground moved 57 to 129 m a minute before, 15 to 39 now, and what is left is steps, falls and getting up: a foot meant to be
  planted moves 0.1 m a minute at most.
- **Not worth it:** carrying each bone's speed over from one pose to the next. Compared with a plain blend it moved nothing by
  more than 0.2 pixel in 9 moments out of 10 (1.6 at most), so it was removed.
- In the game these pictures must be drawn in advance, as extra short poses; it has no skeleton at run time. "Game pictures"
  shows exactly that: 2 to 5 pictures from the end of a move to the guard, and a shuffle to come closer or go back. What still
  jumps does so on purpose (being hit, shoved, dying) or is the start and end of a walk.

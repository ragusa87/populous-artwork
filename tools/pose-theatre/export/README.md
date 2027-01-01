# Movements to reuse

Every movement the owner kept (2026-12-31), with the guards, steps and returns to guard the fights need: 89 in all, 24
moments a second. Made by [export.py](../export.py); do not edit by hand.

All units wear their shoes, which are part of the unit.

**Each unit's file holds only the movements that unit has in the game** (`units` in `moves.json`, rules in [who.py](../who.py)): the staff is
the Shaman's, the fireball the Fire Warrior's, the bone the Warrior's, the book the Preacher's, wood and building the Brave's.

| File | What it holds |
|---|---|
| `moves.glb` | the skeleton and the movements, no body |
| `unit_warrior.glb` | the Warrior (from [a_unit_warrior_v01](../../../concept/universes/universe-a/generated/models/a_unit_warrior_v01.md)) with his movements, fitted to him. His weapon is apart: `prop_bone.glb` |
| `unit_fire.glb` | the Fire Warrior (from [a_unit_firewarrior_v01](../../../concept/universes/universe-a/generated/models/a_unit_firewarrior_v01.md)) with his movements, fitted to him. His fire is apart: `prop_fireball.glb`, half size in each hand, full size when thrown |
| `unit_brave.glb` | the Brave (from [a_unit_brave_v03](../../../concept/universes/universe-a/generated/models/a_unit_brave_v03.md)) with the Brave's movements, fitted. The log and the axe are apart: `prop_log.glb`, `prop_axe.glb` |
| `unit_preacher.glb` | the Preacher (from [a_unit_preacher_v01](../../../concept/universes/universe-a/generated/models/a_unit_preacher_v01.md)) with her movements, fitted to her. Her book is apart: `prop_book.glb` |
| `prop_book.glb`, `book.json` | her book, which opens and closes: joints `spine`, `coverL`, `coverR`, movement `close`. `book.json`: for each movement where she holds it, for each moment, where it is from the hips (3 numbers), its turn (4) and how closed it is (0 to 1). Model: Kay Lousberg, KayKit Adventurers 1.0, **CC0 1.0** ([source](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0), [licence](../props/kaykit/LICENSE.txt)); hinge and colours ours |
| `unit_spy.glb` | the Spy (from [a_unit_spy_v01](../../../concept/universes/universe-a/generated/models/a_unit_spy_v01.md)) with the Spy's movements, fitted. Empty hands: the game draws the fire on the wall (owner, 2026-12-31) |
| `unit_wild.glb` | the Wildman (from [a_unit_wildman_v01](../../../concept/universes/universe-a/generated/models/a_unit_wildman_v01.md), holes closed, arms lengthened) with his movements, fitted. No tribe colour. The fruit he eats has no model |
| `unit_shaman.glb` | the Shaman (from [a_unit_shaman_v01](../../../concept/universes/universe-a/generated/models/a_unit_shaman_v01.md), made lighter, arms lengthened) with **only the movements she uses**, fitted to her and to the staff she always holds: `gripR` moves where her hand slides along it. In `moves.json`, `shaman` marks them; `shaman_distance` is how far apart, in metres, she and her enemy stand when the staff lands |
| `prop_staff.glb` | the Shaman's staff (from [a_prop_staff_v01](../../../concept/universes/universe-a/generated/models/a_prop_staff_v01.md), made lighter, stone in turquoise), hand at the origin |
| `prop_log.glb` | the Brave's log (from [a_prop_wood_v01](../../../concept/universes/universe-a/generated/models/a_prop_wood_v01.md), piece 14, made lighter, longer, coloured), its middle at the origin, for the joint `chest`; place, turn and size in `bake/brave.json` |
| `prop_axe.glb` | the Brave's axe, for `chop` and `hammer`, hand at the origin, for `gripR`. Model: *Survival Camp Axe* by Quaternius, **CC0 1.0** ([source](https://mint.gg/free-3d-models/survival-camp-axe), [licence](../props/quaternius/LICENSE.txt)); colours ours |
| `prop_bone.glb` | the Warrior's bone club (from [a_prop_bone_v01](../../../concept/universes/universe-a/generated/models/a_prop_bone_v01.md), made lighter, coloured), hand at the origin, for `gripR`. `turn` in `props/bone.json`: how much to tilt it in the hand in some poses, so that it stays out of his head. In `moves.json`, `warrior_distance` is how far apart, in metres, the two stand when it lands, for each enemy |
| `prop_fireball.glb` | the fireball (from [a_prop_fireball_v01](../../../concept/universes/universe-a/generated/models/a_prop_fireball_v01.md), made lighter, coloured), middle at the origin, flames towards +Y: upright in the hand, turned backwards in flight. It is not part of the unit |
| `moves.json` | for each movement: pose, loop or not, length, number of pictures for the game, moment of contact, which return follows (`then`, or `then_armed` with a weapon), source and licence |

Names are `<pose>__<variation>`, for example `strike__straight_right`. Movements marked `return__after_...` bring a unit back
to guard; a move without `then` already ends there.

## Give them to another unit

- **Same proportions** as the test figures: use `moves.glb` as it is. The joints are called `hips`, `spine`, `chest`, `neck`,
  `head`, then `arm`, `fore`, `hand`, `thigh`, `shin`, `foot` with `L` or `R`. The rest position is a T-pose facing +Z, no turn
  on any joint.
- **Other proportions**, or a new 3D model: follow the skill
  [unit-sprites](../../../.claude/skills/unit-sprites/SKILL.md). `adapt.py` puts the feet back on the ground, keeps joined
  hands together and lets a lying body rest on the ground.
- Tools go on the empty joints `gripL` and `gripR`, handle along +Z. They are not in the unit files; `held_or_set` names them. Water is never part
  of a unit: the game draws it.

## To know

- **Not tried in the game yet.** Its baker expects its own model and movement names.
- On the
  others, `tribe` holds the clothes, trim included: only the blue in it changes (`tribe_hue` in
  `bake/<kind>.json`). The Wildman has none.
- Kneeling, the skirt or toes of the figures go up to 13 cm under the ground: hidden on the page, to check once baked.
- Hair and clothes have no movement of their own.
- Checked: glTF validator without errors, all movements read by a second program, feet within 1 cm of the ground standing and
  walking.
- Licences: the bodies and "ours" movements are this project's; the others are CC0 1.0, see
  [unit-pose-sources.md](../../../specifications/unit-pose-sources.md).

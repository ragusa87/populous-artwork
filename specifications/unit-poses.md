# Unit poses

The 39 poses the units need (owner's list of 38, 2026-12-30, plus `victory`), and where each animation could come from. They serve every
universe: the pose is the same, the character's look changes.

**Effort:** *ready* = an existing clip fits, or almost; *adapt* = start from an existing clip and change it;
*by hand* = make it ourselves.

**Clip names:** the KayKit and UAL1 names below are confirmed in the downloaded files. UAL2 was not
obtained, so its names (marked `*`) are unconfirmed. The variations made so far, with the
source and licence of each: [unit-pose-sources.md](unit-pose-sources.md).

## Basics (6)

| Pose | What it shows | Effort | Start from |
|---|---|---|---|
| `idle` | standing, breathing | ready | any pack |
| `walk` | walking, one full stride | ready | any pack |
| `pray` | kneeling in worship | adapt | `Fixing_Kneeling` (UAL1), arms changed to a bow |
| `cast` | shaman casting a spell with a jump | adapt | `Spell_Simple_Shoot` + `Jump_Start` (UAL1) |
| `stranded` | locked, no path to its destination: reaching up towards the place, arm extended, barely moving; not a victory pose | by hand | |
| `victory` | the winners jumping for joy at the end of a match | by hand | |

## Work (5)

| Pose | What it shows | Effort | Start from |
|---|---|---|---|
| `chop` | brave cutting wood with an axe | ready | `Chopping` (KayKit) |
| `carry_walk` | brave walking with a piece of wood | adapt | `walk`, arms fixed around the log; `Walk_Carry_Loop`* (UAL2) |
| `carry_idle` | brave standing with a piece of wood | adapt | `idle`, arms fixed around the log |
| `hammer` | brave building, with the same axe as for `chop` (owner, 2026-12-31) | ready | `Hammering` (KayKit) |
| `jump` | jumping to flatten the ground, or to board or leave a vehicle | ready | `Jump_Start` and its landing (UAL1) |

## Fight (10)

| Pose | What it shows | Effort | Start from |
|---|---|---|---|
| `strike` | swinging blow at a person, or a challenger's shove | ready | `Melee_1H_Attack_Chop` (KayKit) |
| `trade` | trading punches | ready | `Punch_Jab` (UAL1) |
| `kick` | kicking an opponent | adapt | `Melee_Unarmed_Attack_Kick` (KayKit) |
| `reel` | recoiling from a hit | ready | `Hit_Chest` (UAL1), `Hit_A` (KayKit) |
| `shoved` | pushed away by a challenger | adapt | `Hit_Knockback`* (UAL2), or a stronger `reel` |
| `hack` | an attacker smashing an enemy building, blow after blow | ready | `strike`, looped, slower and heavier |
| `throw` | fire warrior throwing fire, bare hands | ready | `Throw` (KayKit) |
| `taunt_hide` | combat transition before the fight: the knees bend a little, once, to firm up the guard (no loop); feet still, eyes never hidden | by hand | |
| `taunt_wave` | combat transition before the fight: switches feet and back, on guard; not a wave | by hand | |
| `taunt_punch` | taunt at a charging attacker, crouching then punching | adapt | `Crouching` (KayKit) + `Punch_Jab` (UAL1) |

`hack` is not the spy's pose: it is the attack on a building, at the door then from inside
([building-states.md](building-states.md) section 4). The spy's is `set_fire`.

## Thrown, hurt, dying (7)

| Pose | What it shows | Effort | Start from |
|---|---|---|---|
| `fall` | falling onto its back, then lying dead | ready | `Death_A` or `Death_B` (KayKit) |
| `drown` | flailing in deep water, head tipped back and face to the sky, one arm raised; each arm wholly above the water or wholly under it, never cut at the elbow | by hand | |
| `flung` | thrown through the air, arms spread; the game turns the body around the vertical axis, the frames do not | by hand | one held pose, or a short loop of the limbs |
| `tumble` | rolling down a slope | adapt | `Roll` (UAL1), looped |
| `panic` | running in panic, or on fire | adapt | a run, with waving arms |
| `carbonized` | charred by lightning | by hand | one held pose |
| `spirit` | spirit rising from the dead body | by hand | mostly an effect: a pale copy of `idle` or `stranded`, rising and fading |

## Sermon (5)

| Pose | What it shows | Effort | Start from |
|---|---|---|---|
| `listen` | sitting, listening to a preacher | ready | `Sit_Floor_Idle` (KayKit) |
| `preach` | preacher gesturing with the free arm | adapt | a talking or waving clip, one arm only |
| `preach_raise` | preacher raising the book as a round starts | by hand | short move |
| `preach_hold` | preacher holding the book across the chest | by hand | one held pose |
| `preach_high` | preacher with both arms up, book held high | by hand | one held pose |

## Other (6)

| Pose | What it shows | Effort | Start from |
|---|---|---|---|
| `pedal` | sitting aboard a vehicle, pedalling: forward in a boat, backward in a balloon | adapt | `Driving_Loop` (UAL1), legs animated |
| `set_fire` | spy crouching and lighting a fire against a building | adapt | `Fixing_Kneeling` (UAL1) |
| `scratch` | bored brave scratching itself | by hand | short move |
| `pushup` | bored warrior or fire warrior doing push-ups | ready | `Push_Ups` (KayKit) |
| `eat` | wildman eating beside a tree | adapt | `Consume`* (UAL2) |
| `drink` | wildman drinking at the shore | adapt | `Consume`* (UAL2), kneeling |

## When the game plays each pose

Read in the game project ([open-populous3](https://github.com/ragusa87/open-populous3), commit `910be84`, 2026-12-30):
`crates/game-client/src/units/art.rs` (`pose_of`, `pose_for`, `frame_index`) and `docs/specs/combat.md`, `units.md`.
The simulation runs 12 turns a second. *Loops* means at the pose's own rate, until the action ends.

### The taunts and `flung`

**The taunts** belong to a *challenge*, the opening of a fight between one attacker and one target:

1. The attacker comes within reach (224 units, under half a cell). That is already shoving distance (315), so it shoves at
   once (`strike`, 6 turns). The target has at most 4 turns to stand and face it.
2. The target is thrown 0.7 to 2.5 cells (`shoved`), unhurt, and gets up.
3. The attacker runs at it again (at most 40 turns, 3.3 s). The target stands and faces it: **this is when most taunts play.**
4. The attacker reaches it: the real fight starts, with no more taunts.

- Each turn the target stands there has 1 chance in 8 to start a taunt, one of the three at random. It shows for 12 turns
  (1 s; the length is the game's guess), or less if the attacker arrives first.
- Someone pulled out of an attacked building stands and waits in the same way.
- Braves only, for now: the other kinds stay in `idle`.
- What the three gestures mean is **not known**. "Hiding its eyes", "waving an arm" and "crouching then punching" are
  descriptions made by eye in the game project, which elsewhere calls the third "dodge and punch". The owner reads the first
  two as **combat transitions** between two stances. The code supports it in part: each starts from the standing pose and goes
  back to it, but only before the fight, never between two blows. The pose names stay, because the game's code uses them.
- To draw: about 1 s, 6 frames at 6 a second, feet in place, facing the attacker. The loop can start on any frame, so
  each frame must read alone.

**`flung`** plays while the body is off the ground: blown up by a blast, thrown by a firebolt, carried by a whirlwind, or
knocked back by a blow in a fight. Touching the ground, it becomes `tumble` as long as it slides or rolls, then the unit is
up at once.

- After a throw the game turns the body itself around the vertical axis, by picking the next of the 8 directions: a full
  turn in 1.16 s. In a whirlwind or a fight's knock-back it does not. **The frames must not turn the body**, or it would
  turn twice.
- To draw: one held body, or a short loop of the limbs at 8 frames a second.

### Returns to guard

The game shows ready-made pictures and cannot blend two poses, so a move that does not end on guard needs a short extra pose:
2 to 5 pictures at 12 a second (one a turn), with real steps when the feet must move. Nothing is needed *into* a blow or a hit: they are
sudden. With the guard itself, they add about 0.2 MB a unit. The game's code has
to play them; it does not yet: [how](open-populous3-units.md#smoother-fights). The files: [tools/pose-theatre/export](../tools/pose-theatre/export/README.md).

### All poses

| Pose | When | How long |
|---|---|---|
| `idle` | nothing to do, on guard in a fight, waiting in a queue or a challenge | loops |
| `walk` | going anywhere, charging, attacking until in reach | loops |
| `pray` | worshipping | loops |
| `cast` | the shaman's spell jump; the spell leaves at turn 6 | 10 turns |
| `victory` | idle winners at the end of a match | loops |
| `stranded` | see "Differences with the game" below | loops |
| `chop` | cutting a tree, picking up wood | 20 turns a cut |
| `carry_walk`, `carry_idle` | `walk` and `idle` while holding wood | loops |
| `hammer` | working at a building site: one swing every 16 to 31 turns, still in between | one swing at a time |
| `jump` | flattening the ground, boarding or leaving a vehicle, guards dancing round a camp fire | about 8 turns |
| `strike` | a knocking blow, or a challenger's shove | 6 turns |
| `trade` | a blow traded | 7 turns |
| `kick` | a clean blow, with no answer | 7 turns |
| `reel` | struck | 7 turns, 4 when knocked back |
| `shoved` | thrown by a challenger's shove, or carried out of an attacked building | until it stands again |
| `hack` | hitting an enemy building | blow after blow |
| `throw` | a fire warrior's shot | 5 turns |
| `taunt_*` | above | 12 turns |
| `fall` | dying, then lying | 18 turns, then the lying frame |
| `drown` | in deep water; always drawn facing the camera, and the game does the sinking; the sprite is the body alone, no water, ring or splash on it | 16 turns until dead |
| `flung`, `tumble` | above | loops |
| `panic` | fleeing a swarm or a fire storm, leaving a burning building, on fire | 64 to 70 turns |
| `carbonized` | struck by lightning, just before the blast throws the body | 1 turn |
| `spirit` | the climbing spirit: after a death at sea, and for every wildman | 32 turns |
| `listen` | sits down before an enemy preacher | 6 turns, then stays seated |
| `preach_raise` | start of a round of the sermon | 11 turns |
| `preach_hold` | between two gestures | held |
| `preach`, `preach_high` | the two gestures | 11 and 8 turns |
| `pedal` | aboard a vehicle; holds its first frame while the vehicle is still | loops |
| `set_fire` | a spy at a wall, or at a tree: bends down, then stays crouched | 10 turns down, then loops |
| `scratch` | a brave standing for too long | 12 turns, once |
| `pushup` | a warrior or fire warrior standing for too long, with nobody in its place | 13 turns, once; fire warrior 25 |
| `eat`, `drink` | a wildman at a tree, at the shore | loops |

### The Shaman's poses

She does not use them all (game project, `sheets.rs`, `animations.md`, `combat.md`): she never works, builds, throws fire, preaches,
sits down to listen, taunts, waits `stranded` or runs in `panic` (she walks). Hers: `idle`, `walk`, `pray`, `cast`, `jump` (vehicles),
the blows, `reel`, `shoved`, `hack`, `fall`, `drown`, `flung`, `tumble`, `carbonized`, `spirit`, `pedal`, `victory`.

**She always holds her staff** (owner, 2026-12-31), and it never goes through her: hand, wrist and arm adapt. Only exception:
`tumble`. **Her blows land with it** (owner, 2026-12-31): `strike` is a blow of the staff's stone on the head, `trade` a lunging thrust
to the chest, the shove pushes with the staff across. Kicks stay kicks, the staff held aside. The two blows are made for fighters about
1.45 m apart: the game's fixed fight distance (179 of 512 per cell, a unit being 0.39 cell tall). She leans on it standing, walks with it as a stick, fights with both hands on it, lays it across before her in the deep bow,
and falls with it at her side. How each pose holds it: `tools/pose-theatre/staff.py`.

### Differences with the game

- **`stranded`**: the owner's meaning is a unit with no path to its destination. Today the game draws such a unit in plain
  `idle` (or `carry_idle`), and uses its arms-up `stranded` pose for the winners' cheer at the end of a match. With our
  frames in place, winners would reach for the sky and stranded units would not. The game needs `stranded` on its stranded
  units, and another pose for the cheer.
- **`victory`** (`Jumping for joy`) is that other pose, added by us; the game does not know it yet.
- **`pedal`** is a single pose in the game: boats and balloons need one each, or the frames played in reverse for balloons.
- **`spirit`**: after a death on land the game only shows the body lying for a third of a second. The spirit leaving the
  body is seen after a death at sea, and for wildmen.
- **`drown`**: the version kept lasts 2.5 s and sinks by itself. The game sinks the body and it is dead after 1.3 s, so the
  frames to bake are the struggle at the surface only, facing the camera.

## Sources

All listed as CC0: free to use, change and commit, no credit needed. Check the licence and which clips are free on
each page before downloading.

- **UAL1 / UAL2**: Quaternius, [Universal Animation Library](https://quaternius.com/packs/universalanimationlibrary.html)
  and [Universal Animation Library 2](https://quaternius.itch.io/universal-animation-library-2).
- **KayKit**: Kay Lousberg, [Character Animations](https://kaylousberg.itch.io/kaykit-character-animations).
- **Not Mixamo**: sharing its raw animation files is not allowed, and a public repository would do that.

## Recommendations [ours]

- One skeleton for all units, so each animation is made once and transferred to every unit.
- In `set_fire`, the flame carries the pose: at 34 px a match is invisible. A glowing ember or a burning twig suits a
  tribal world better.

## The preacher's object

**A book that opens and closes** (owner, 2026-12-31): closed when walking, standing and held to the chest, open when reading and held
high. No religious symbol on it. How each pose holds it: `tools/pose-theatre/book.py`.

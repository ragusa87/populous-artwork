# Unit poses

The 38 poses the units need (owner's list, 2026-12-30), and where each animation could come from. They serve every
universe: the pose is the same, the character's look changes.

**Effort:** *ready* = an existing clip fits, or almost; *adapt* = start from an existing clip and change it;
*by hand* = make it ourselves. Totals: 13 ready, 17 to adapt, 8 by hand.

**Clip names:** the KayKit and UAL1 names below are confirmed in the downloaded files. UAL2 was not
obtained, so its names (marked `*`) are unconfirmed. The variations made so far, with the
source and licence of each: [unit-pose-sources.md](unit-pose-sources.md).

## Basics (5)

| Pose | What it shows | Effort | Start from |
|---|---|---|---|
| `idle` | standing, breathing | ready | any pack |
| `walk` | walking, one full stride | ready | any pack |
| `pray` | kneeling in worship | adapt | `Fixing_Kneeling` (UAL1), arms changed to a bow |
| `cast` | shaman casting a spell with a jump | adapt | `Spell_Simple_Shoot` + `Jump_Start` (UAL1) |
| `stranded` | locked, no path to its destination: reaching up towards the place, arm extended, barely moving; not a victory pose | by hand | |

## Work (5)

| Pose | What it shows | Effort | Start from |
|---|---|---|---|
| `chop` | brave cutting wood with an axe | ready | `Chopping` (KayKit) |
| `carry_walk` | brave walking with a piece of wood | adapt | `walk`, arms fixed around the log; `Walk_Carry_Loop`* (UAL2) |
| `carry_idle` | brave standing with a piece of wood | adapt | `idle`, arms fixed around the log |
| `hammer` | brave hammering at a building site | ready | `Hammering` (KayKit) |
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
| `taunt_hide` | taunt, hiding its eyes | by hand | |
| `taunt_wave` | taunt, waving an arm | adapt | `Waving` (KayKit) |
| `taunt_punch` | taunt, crouching then punching | adapt | `Crouching` (KayKit) + `Punch_Jab` (UAL1) |

`hack` is not the spy's pose: it is the attack on a building, at the door then from inside
([building-states.md](building-states.md) section 4). The spy's is `set_fire`.

## Thrown, hurt, dying (7)

| Pose | What it shows | Effort | Start from |
|---|---|---|---|
| `fall` | falling onto its back, then lying dead | ready | `Death_A` or `Death_B` (KayKit) |
| `drown` | flailing in deep water, head tipped back and face to the sky, one arm raised; each arm wholly above the water or wholly under it, never cut at the elbow | by hand | |
| `flung` | thrown through the air, arms spread, spinning around the vertical axis | by hand | one held pose; the game can spin the body |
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
| `pedal` | sitting aboard a vehicle, pedalling | adapt | `Driving_Loop` (UAL1), legs animated |
| `set_fire` | spy crouching and lighting a fire against a building | adapt | `Fixing_Kneeling` (UAL1) |
| `scratch` | bored brave scratching itself | by hand | short move |
| `pushup` | bored warrior or fire warrior doing push-ups | ready | `Push_Ups` (KayKit) |
| `eat` | wildman eating beside a tree | adapt | `Consume`* (UAL2) |
| `drink` | wildman drinking at the shore | adapt | `Consume`* (UAL2), kneeling |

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

## Open question

- **The preacher's object**: this list says a book; Universe A gives him a clay rattle. The poses work with either.

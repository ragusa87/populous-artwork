# Unit pose variations: sources and licences

Every animation tried so far for the 39 poses of [unit-poses.md](unit-poses.md): 175 variations, at least 3 per pose (one for `victory`),
plus 11 guards, blocks, dodges and steps used only in fights. The owner's first choices (2026-12-30) are in the
"Choice" columns.

They play side by side, with a 2 against 2 fight, in the
[Unit pose theatre](https://claude.ai/artifact/AAfsuRc6TfwCWtjaexntoB) (private to the owner).

## Sources

| Source | Author | Licence | Clips | Where the files came from |
|---|---|---|---|---|
| **KayKit**: [Character Animations 1.1](https://kaylousberg.itch.io/kaykit-character-animations) | Kay Lousberg | CC0 1.0 | 47 | npm package `@nice2dev/assets-3d-games` 1.1.0, whose notices state CC0 |
| **UAL1**: [Universal Animation Library](https://quaternius.itch.io/universal-animation-library), free version | Quaternius | CC0 1.0 | 20 | GitHub copy `j-ponzo/gltf-universal-animation-library`, commit `e24c23cf` |
| **ours** | keyframed for this project with Claude | no third-party material | 119 | |

Both packs came through copies, because their own pages could not be reached. Before shipping, download them again from the
authors' pages and confirm the licence there. UAL2 has not been obtained, so none of its clips are here.

**As is** means the original movement, moved onto our skeleton. **Adapted** means we changed it: arms, speed, legs, jump
height or travel.

## Choices of 2026-12-30

A kept duel also keeps its attack and its reaction. `Hit in the face` was dropped on its own but kept in a duel, so it stays.

**Kept duels**

| Attack | Answer |
|---|---|
| Straight right | Hit in the face |
| Straight right | Lean back |
| Heavy punch | Heavy recoil |
| Push kick to the belly | Folded by a belly blow |
| Diagonal slash | Heavy recoil |
| Leaping chop | Knocked onto the backside |

**Dropped duels:** Haymaker with Duck under; Rising uppercut with Knocked onto the backside; Push kick to the belly with Catch the foot and twist; Roundhouse with Duck under; Low shin kick with Short recoil; Straight kick with Knocked onto the backside; Roundhouse with Spun by a blow to the jaw
(both moves stay kept on their own).

**Before the fight:** the owner reads `taunt_hide` and `taunt_wave` as combat transitions: from the guard, through one move,
back to the same guard, with no wave and no hidden eyes. `taunt_wave` is `Switching feet, then back`; `taunt_hide` is
`Knees bend a little, firm on guard`. The three taunts play once, then hold the guard: they never loop. The theatre plays a whole fight, in the order of [unit-poses.md](unit-poses.md) "When the
game plays each pose".
The warrior has two attacks but no armed defence:
no parry was kept or dropped.

**Combined moves**, built from kept poses:

| Move | Built from | Status |
|---|---|---|
| Spirit: out of the body, then spiralling up | `fall` Dramatic death, `spirit` Sitting up out of the body, `spirit` Spiralling up | asked for by the owner |
| Sermon round: bowed, lift, held high | `preach_hold` Head bowed over it, `preach_raise` Slow lift, two hands, `preach_high` Both arms up, still | suggestion |
| Lands rolling, gets up | a short landing (ours), `tumble` Forward rolls | **kept** |
| Jump: leap, then two-foot stomp | `jump` Take-off and landing, `jump` Two-foot stomp to flatten | **kept** |

`pedal` has two kept versions: forward for boats, backward for balloons. The backward one is the same frames in reverse
order, so it needs no extra drawing.

## Variations

| Pose | Variation | Source | Original clip | Use | Licence | Choice |
|---|---|---|---|---|---|---|
| `idle` | Calm breathing | KayKit | `Idle_A` | as is | CC0 1.0 | **kept** |
| `idle` | Looking around | KayKit | `Idle_B` | as is | CC0 1.0 | dropped |
| `idle` | Relaxed, slow | UAL1 | `Idle_Loop` | as is | CC0 1.0 | **kept** |
| `idle` | Guard stance | UAL1 | `Sword_Idle` | as is | CC0 1.0 | **kept** |
| `idle` | Hands on hips | ours |  | made | ours | **kept** |
| `walk` | Brisk | KayKit | `Walking_A` | as is | CC0 1.0 | dropped |
| `walk` | Bouncy | KayKit | `Walking_B` | as is | CC0 1.0 | dropped |
| `walk` | Heavy | KayKit | `Walking_C` | as is | CC0 1.0 |  |
| `walk` | Natural stride | UAL1 | `Walk_Loop` | as is | CC0 1.0 | **kept** |
| `walk` | Upright, formal | UAL1 | `Walk_Formal_Loop` | as is | CC0 1.0 | **kept** |
| `pray` | Deep bow to the ground | ours |  | made | ours | **kept** |
| `pray` | Hands joined, swaying | ours |  | made | ours | dropped |
| `pray` | Arms open to the sky | ours |  | made | ours |  |
| `pray` | One knee, head down | ours |  | made | ours | **kept** |
| `cast` | Leap and thrust | ours |  | made | ours | **kept** |
| `cast` | Leap, both arms to the sky | ours |  | made | ours | dropped |
| `cast` | Raise the staff | KayKit | `Ranged_Magic_Raise` | as is | CC0 1.0 | **kept** |
| `cast` | Long summoning | KayKit | `Ranged_Magic_Summon` | as is | CC0 1.0 | **kept** |
| `cast` | Hovering incantation | KayKit | `Ranged_Magic_Spellcasting_Long` | adapted | CC0 1.0 | **kept** |
| `stranded` | Cheer | KayKit | `Cheering` | as is | CC0 1.0 | dropped |
| `stranded` | Waving for help | ours |  | made | ours | dropped |
| `victory` | Jumping for joy | ours |  | made | ours | **kept** |
| `stranded` | One arm reaching up | ours |  | made | ours | **kept** |
| `stranded` | Both arms reaching, on tiptoe | ours |  | made | ours | dropped |
| `stranded` | Pointing up, shading the eyes | ours |  | made | ours | dropped |
| `stranded` | Reaching, then giving up | ours |  | made | ours | dropped |
| `chop` | Steady axe swings | KayKit | `Chopping` | as is | CC0 1.0 |  |
| `chop` | Big two-handed blow | KayKit | `Melee_2H_Attack_Chop` | as is | CC0 1.0 | dropped |
| `chop` | Side swing at the trunk | ours |  | made | ours | **kept** |
| `carry_walk` | Log on the shoulder | KayKit | `Walking_A` | adapted | CC0 1.0 | dropped |
| `carry_walk` | Log in both arms | KayKit | `Walking_A` | adapted | CC0 1.0 | dropped |
| `carry_walk` | Log on the head | KayKit | `Walking_A` | adapted | CC0 1.0 | **kept** |
| `carry_walk` | Log under the arm | KayKit | `Walking_A` | adapted | CC0 1.0 | to judge |
| `carry_idle` | Log on the shoulder | KayKit | `Idle_A` | adapted | CC0 1.0 | dropped |
| `carry_idle` | Log in both arms | KayKit | `Idle_A` | adapted | CC0 1.0 | dropped |
| `carry_idle` | Log on the head | KayKit | `Idle_A` | adapted | CC0 1.0 | **kept** |
| `carry_idle` | Log under the arm | KayKit | `Idle_A` | adapted | CC0 1.0 | to judge |
| `hammer` | Steady hammering | KayKit | `Hammering` | as is | CC0 1.0 | dropped |
| `hammer` | Work at chest height | KayKit | `Working_A` | as is | CC0 1.0 | dropped |
| `hammer` | Kneeling at a post | ours |  | made | ours | **kept** |
| `jump` | Quick hop | KayKit | `Jump_Full_Short` | as is | CC0 1.0 | dropped |
| `jump` | High leap | KayKit | `Jump_Full_Long` | as is | CC0 1.0 | dropped |
| `jump` | Take-off and landing | UAL1 | `Jump_Start` + `Jump_Land` | adapted | CC0 1.0 | **kept** |
| `jump` | Two-foot stomp to flatten | ours |  | made | ours | **kept** |
| `strike` | Straight right | UAL1 | `Punch_Cross` | as is | CC0 1.0 | **kept** (from a duel) |
| `strike` | Haymaker | ours |  | made | ours |  |
| `strike` | Two-hand shove | ours |  | made | ours |  |
| `strike` | Diagonal slash | KayKit | `Melee_1H_Attack_Slice_Diagonal` | as is | CC0 1.0 | **kept** (from a duel) |
| `strike` | Overhead chop | KayKit | `Melee_1H_Attack_Chop` | as is | CC0 1.0 |  |
| `strike` | Wide slash | KayKit | `Melee_1H_Attack_Slice_Horizontal` | as is | CC0 1.0 |  |
| `strike` | Leaping chop | KayKit | `Melee_1H_Attack_Jump_Chop` | adapted | CC0 1.0 | **kept** (from a duel) |
| `strike` | Sword swing | UAL1 | `Sword_Attack` | as is | CC0 1.0 |  |
| `trade` | Quick jab | UAL1 | `Punch_Jab` | as is | CC0 1.0 |  |
| `trade` | Heavy punch | KayKit | `Melee_Unarmed_Attack_Punch_A` | as is | CC0 1.0 | **kept** (from a duel) |
| `trade` | Left, right, left | ours |  | made | ours |  |
| `trade` | Rising uppercut | ours |  | made | ours |  |
| `kick` | Straight kick | KayKit | `Melee_Unarmed_Attack_Kick` | as is | CC0 1.0 |  |
| `kick` | Push kick to the belly | ours |  | made | ours | **kept** (from a duel) |
| `kick` | Roundhouse | ours |  | made | ours | **kept** (from a duel) |
| `kick` | Low shin kick | ours |  | made | ours |  |
| `reel` | Hit in the chest | UAL1 | `Hit_Chest` | as is | CC0 1.0 | **kept** |
| `reel` | Hit in the face | UAL1 | `Hit_Head` | as is | CC0 1.0 | **kept** (from a duel) |
| `reel` | Short recoil | KayKit | `Hit_A` | as is | CC0 1.0 |  |
| `reel` | Heavy recoil | KayKit | `Hit_B` | as is | CC0 1.0 | **kept** (from a duel) |
| `reel` | Folded by a belly blow | ours |  | made | ours | **kept** (from a duel) |
| `reel` | Spun by a blow to the jaw | ours |  | made | ours | **kept** (from a duel) |
| `shoved` | Stumbling back | ours |  | made | ours |  |
| `shoved` | Knocked onto the backside | ours |  | made | ours | **kept** (from a duel) |
| `shoved` | Hop back, off balance | KayKit | `Hit_B` | adapted | CC0 1.0 |  |
| `hack` | Two-handed smashing | KayKit | `Melee_2H_Attack_Chop` | as is | CC0 1.0 | dropped |
| `hack` | Side to side blows | KayKit | `Melee_1H_Attack_Slice_Horizontal` | as is | CC0 1.0 | dropped |
| `hack` | Heavy swings | UAL1 | `Sword_Attack` | as is | CC0 1.0 | **kept** |
| `hack` | Bare fists and shoulder | ours |  | made | ours | **kept** |
| `throw` | Overarm throw | KayKit | `Throw` | as is | CC0 1.0 | dropped |
| `throw` | Magic push, one hand | KayKit | `Ranged_Magic_Shoot` | as is | CC0 1.0 | dropped |
| `throw` | Quick palm shot | UAL1 | `Spell_Simple_Enter` + `Shoot` + `Exit` | adapted | CC0 1.0 | **kept** |
| `throw` | Two-handed blast | ours |  | made | ours |  |
| `taunt_hide` | Peekaboo | ours |  | made | ours | dropped |
| `taunt_hide` | Mock fear, knees shaking | ours |  | made | ours | dropped |
| `taunt_hide` | Turning away, one hand up | ours |  | made | ours | dropped |
| `taunt_hide` | Come on! both hands | ours |  | made | ours | dropped |
| `taunt_hide` | Beating the chest | ours |  | made | ours | dropped |
| `taunt_hide` | Hands at the ears, waggling | ours |  | made | ours | dropped |
| `taunt_hide` | Slapping its backside | ours |  | made | ours | dropped |
| `taunt_hide` | Hand over the eyes: where are you? | ours |  | made | ours | dropped |
| `taunt_hide` | Holding its sore face | ours |  | made | ours | dropped |
| `taunt_hide` | Shaking off the dizziness | ours |  | made | ours | dropped |
| `taunt_hide` | Ducking behind its forearms | ours |  | made | ours | dropped |
| `taunt_hide` | Closing the guard, then opening it | ours |  | made | ours | dropped |
| `taunt_hide` | Bob and weave, fists at the face | ours |  | made | ours | dropped |
| `taunt_hide` | Rocking back behind the guard | ours |  | made | ours | dropped |
| `taunt_hide` | Duck and weave, fists at the chest | ours |  | made | ours | dropped |
| `taunt_hide` | Stamping the front foot | ours |  | made | ours | dropped |
| `taunt_hide` | Step back, then lean in | ours |  | made | ours | dropped |
| `taunt_hide` | Coiling up, fist drawn back | ours |  | made | ours | dropped |
| `taunt_hide` | Knees bend a little, firm on guard | ours |  | made | ours | **kept** |
| `taunt_hide` | Knees bend more, weight down | ours |  | made | ours | dropped |
| `taunt_wave` | Switching feet, then back | ours |  | made | ours | **kept** |
| `taunt_wave` | Rolling the shoulder, arm full circle | ours |  | made | ours | dropped |
| `taunt_wave` | Sweeping the lead arm aside | ours |  | made | ours | dropped |
| `taunt_wave` | Feint, then back on guard | ours |  | made | ours | dropped |
| `taunt_wave` | Arms windmilling, catching its balance | ours |  | made | ours | dropped |
| `taunt_wave` | Dodging to the side, arm flung out | ours |  | made | ours | dropped |
| `taunt_wave` | Leaning back, one arm warding off | ours |  | made | ours | dropped |
| `taunt_wave` | Friendly wave | KayKit | `Waving` | as is | CC0 1.0 | dropped |
| `taunt_wave` | Come here, then! | ours |  | made | ours | dropped |
| `taunt_wave` | Huge arm over the head | ours |  | made | ours | dropped |
| `taunt_punch` | Crouch, then uppercut | ours |  | made | ours | **kept** |
| `taunt_punch` | Shadow boxing, low | ours |  | made | ours | dropped |
| `taunt_punch` | Leap and stomp | KayKit | `Skeletons_Taunt` | adapted | CC0 1.0 | dropped |
| `taunt_punch` | Threatening show | KayKit | `Skeletons_Taunt_Longer` | adapted | CC0 1.0 | dropped |
| `fall` | Flat on the back | KayKit | `Death_A` | as is | CC0 1.0 | dropped |
| `fall` | Slow collapse | KayKit | `Death_B` | as is | CC0 1.0 | dropped |
| `fall` | Dramatic death | UAL1 | `Death01` | as is | CC0 1.0 | **kept** |
| `fall` | Crumbling down | KayKit | `Skeletons_Death` | adapted | CC0 1.0 | dropped |
| `drown` | Treading water, frantic | UAL1 | `Swim_Idle_Loop` | adapted | CC0 1.0 | dropped |
| `drown` | Arms beating the surface | ours |  | made | ours | dropped |
| `drown` | Going under, one hand up | ours |  | made | ours | **kept** |
| `flung` | Spread-eagled, cartwheel | ours |  | made | ours | dropped |
| `flung` | Backward somersault | ours |  | made | ours | dropped |
| `flung` | Limp rag doll | ours |  | made | ours | dropped |
| `flung` | Upright spin, arms spread | ours |  | made | ours | dropped |
| `flung` | Flat spin, on the back | ours |  | made | ours | dropped |
| `flung` | Tilted spin, head low | ours |  | made | ours | **kept** |
| `tumble` | Forward rolls | UAL1 | `Roll` | adapted | CC0 1.0 | **kept** |
| `tumble` | Tucked ball | ours |  | made | ours | dropped |
| `tumble` | Log roll, arms loose | ours |  | made | ours | dropped |
| `tumble` | Backward, legs over head | ours |  | made | ours | dropped |
| `panic` | Arms in the air | KayKit | `Running_A` | adapted | CC0 1.0 | **kept** |
| `panic` | Holding the head | UAL1 | `Sprint_Loop` | adapted | CC0 1.0 | dropped |
| `panic` | Beating out the flames | KayKit | `Running_B` | adapted | CC0 1.0 | dropped |
| `carbonized` | Frozen, arms up | ours |  | made | ours | dropped |
| `carbonized` | Jolted, then topples | ours |  | made | ours | **kept** |
| `carbonized` | Curled up, crouched | ours |  | made | ours | dropped |
| `spirit` | Rising, arms opening | ours |  | made | ours | dropped |
| `spirit` | Sitting up out of the body | ours |  | made | ours | **kept** |
| `spirit` | Woken from the ground | KayKit | `Skeletons_Awaken_Floor` | adapted | CC0 1.0 | dropped |
| `spirit` | Spiralling up | ours |  | made | ours | **kept** |
| `listen` | Cross-legged, nodding | ours |  | made | ours | **kept** |
| `listen` | Chin in hand | ours |  | made | ours | dropped |
| `listen` | Swaying, hands on knees | ours |  | made | ours | **kept** |
| `preach` | Calm explaining | UAL1 | `Idle_Talking_Loop` | adapted | CC0 1.0 | **kept** |
| `preach` | Chopping the air | ours |  | made | ours | dropped |
| `preach` | Sweeping over the crowd | ours |  | made | ours |  |
| `preach` | Pointing to the sky | ours |  | made | ours | dropped |
| `preach_raise` | Slow lift, two hands | ours |  | made | ours | **kept** |
| `preach_raise` | One hand, step forward | ours |  | made | ours | dropped |
| `preach_raise` | Sudden, up on the toes | ours |  | made | ours | dropped |
| `preach_hold` | Both arms crossed on it | ours |  | made | ours | dropped |
| `preach_hold` | One arm, the other behind | ours |  | made | ours | dropped |
| `preach_hold` | Head bowed over it | ours |  | made | ours | **kept** |
| `preach_high` | Both arms up, still | ours |  | made | ours | **kept** |
| `preach_high` | Shaking it at the sky | ours |  | made | ours | dropped |
| `preach_high` | Swaying side to side | ours |  | made | ours | dropped |
| `pedal` | Upright, holding the rail | ours |  | made | ours |  |
| `pedal` | Forward, for boats | ours |  | made | ours | **kept** |
| `pedal` | Backward, for balloons | ours |  | made, the forward one reversed | ours | **kept** |
| `pedal` | Hands at the tiller | UAL1 | `Driving_Loop` | adapted | CC0 1.0 | dropped |
| `pedal` | Tired, arms hanging | ours |  | made | ours |  |
| `set_fire` | Kneeling, torch held low | ours |  | made | ours | dropped |
| `set_fire` | Squatting, blowing on embers | ours |  | made | ours | dropped |
| `set_fire` | Striking a spark | ours |  | made | ours | dropped |
| `set_fire` | Kneeling at work | UAL1 | `Fixing_Kneeling` | as is | CC0 1.0 | **kept** |
| `scratch` | The head, puzzled | ours |  | made | ours | **kept** |
| `scratch` | The backside | ours |  | made | ours | dropped |
| `scratch` | Under the arm | ours |  | made | ours | dropped |
| `scratch` | Belly, with a yawn | ours |  | made | ours | dropped |
| `pushup` | Regular | KayKit | `Push_Ups` | as is | CC0 1.0 | dropped |
| `pushup` | Slow and tired | ours |  | made | ours | dropped |
| `pushup` | One arm, showing off | ours |  | made | ours | **kept** |
| `pushup` | Explosive hop | ours |  | made | ours | dropped |
| `eat` | Sitting, biting a fruit | ours |  | made | ours | dropped |
| `eat` | Crouched, both hands | ours |  | made | ours | dropped |
| `eat` | Picking, then eating | ours |  | made | ours | **kept** |
| `drink` | Cupped hands | ours |  | made | ours | dropped |
| `drink` | On all fours, like an animal | ours |  | made | ours | **kept** |
| `drink` | Squatting, one hand | ours |  | made | ours | dropped |

## Fight-only moves

| Pose | Variation | Source | Original clip | Use | Licence | Choice |
|---|---|---|---|---|---|---|
| fight only | Fists up | ours |  | made | ours |  |
| fight only | Weapon ready | UAL1 | `Sword_Idle` | as is | CC0 1.0 |  |
| fight only | Forearm block | ours |  | made | ours |  |
| fight only | Duck under | ours |  | made | ours |  |
| fight only | Lean back | ours |  | made | ours | **kept** (from a duel) |
| fight only | Hop back | KayKit | `Dodge_Backward` | adapted | CC0 1.0 |  |
| fight only | Catch the foot and twist | ours |  | made | ours |  |
| fight only | Weapon parry | KayKit | `Melee_Block_Hit` | as is | CC0 1.0 |  |
| fight only | Block and strike back | KayKit | `Melee_Block_Attack` | as is | CC0 1.0 |  |
| fight only | Shuffle forward | ours |  | made | ours |  |
| fight only | Shuffle back | ours |  | made | ours |  |

## How a synchronous fight works

1. For each attack, measure the moment of contact and the reach.
2. Place the two units at that reach before the blow starts.
3. A unit that is hit starts its reaction at the contact. A block, duck or dodge starts 0.08 to 0.22 s earlier.
4. Each attack has at least one matching answer, and some answers lead straight into a counter-attack.

So any attack can be paired with any answer without drawing the two units together, and each unit keeps its own sprites.

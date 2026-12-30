# Unit pose variations: sources and licences

Every animation tried so far for the 38 poses of [unit-poses.md](unit-poses.md): 143 variations, at least 3 per pose,
plus 11 guards, blocks, dodges and steps used only in fights. This is a first pass to judge from; nothing is chosen yet.

They play side by side, with a 2 against 2 fight, in the
[Unit pose theatre](https://claude.ai/artifact/AAfsuRc6TfwCWtjaexntoB) (private to the owner).

## Sources

| Source | Author | Licence | Clips | Where the files came from |
|---|---|---|---|---|
| **KayKit**: [Character Animations 1.1](https://kaylousberg.itch.io/kaykit-character-animations) | Kay Lousberg | CC0 1.0 | 47 | npm package `@nice2dev/assets-3d-games` 1.1.0, whose notices state CC0 |
| **UAL1**: [Universal Animation Library](https://quaternius.itch.io/universal-animation-library), free version | Quaternius | CC0 1.0 | 20 | GitHub copy `j-ponzo/gltf-universal-animation-library`, commit `e24c23cf` |
| **ours** | keyframed for this project with Claude | no third-party material | 87 | |

Both packs came through copies, because their own pages could not be reached. Before shipping, download them again from the
authors' pages and confirm the licence there. UAL2 has not been obtained, so none of its clips are here.

**As is** means the original movement, moved onto our skeleton. **Adapted** means we changed it: arms, speed, legs, jump
height or travel.

## Variations

| Pose | Variation | Source | Original clip | Use | Licence |
|---|---|---|---|---|---|
| `idle` | Calm breathing | KayKit | `Idle_A` | as is | CC0 1.0 |
| `idle` | Looking around | KayKit | `Idle_B` | as is | CC0 1.0 |
| `idle` | Relaxed, slow | UAL1 | `Idle_Loop` | as is | CC0 1.0 |
| `idle` | Guard stance | UAL1 | `Sword_Idle` | as is | CC0 1.0 |
| `idle` | Hands on hips | ours |  | made | ours |
| `walk` | Brisk | KayKit | `Walking_A` | as is | CC0 1.0 |
| `walk` | Bouncy | KayKit | `Walking_B` | as is | CC0 1.0 |
| `walk` | Heavy | KayKit | `Walking_C` | as is | CC0 1.0 |
| `walk` | Natural stride | UAL1 | `Walk_Loop` | as is | CC0 1.0 |
| `walk` | Upright, formal | UAL1 | `Walk_Formal_Loop` | as is | CC0 1.0 |
| `pray` | Deep bow to the ground | ours |  | made | ours |
| `pray` | Hands joined, swaying | ours |  | made | ours |
| `pray` | Arms open to the sky | ours |  | made | ours |
| `pray` | One knee, head down | ours |  | made | ours |
| `cast` | Leap and thrust | ours |  | made | ours |
| `cast` | Leap, both arms to the sky | ours |  | made | ours |
| `cast` | Raise the staff | KayKit | `Ranged_Magic_Raise` | as is | CC0 1.0 |
| `cast` | Long summoning | KayKit | `Ranged_Magic_Summon` | as is | CC0 1.0 |
| `cast` | Hovering incantation | KayKit | `Ranged_Magic_Spellcasting_Long` | adapted | CC0 1.0 |
| `stranded` | Cheer | KayKit | `Cheering` | as is | CC0 1.0 |
| `stranded` | Waving for help | ours |  | made | ours |
| `stranded` | Jumping for joy | ours |  | made | ours |
| `chop` | Steady axe swings | KayKit | `Chopping` | as is | CC0 1.0 |
| `chop` | Big two-handed blow | KayKit | `Melee_2H_Attack_Chop` | as is | CC0 1.0 |
| `chop` | Side swing at the trunk | ours |  | made | ours |
| `carry_walk` | Log on the shoulder | KayKit | `Walking_A` | adapted | CC0 1.0 |
| `carry_walk` | Log in both arms | KayKit | `Walking_A` | adapted | CC0 1.0 |
| `carry_walk` | Log on the head | KayKit | `Walking_A` | adapted | CC0 1.0 |
| `carry_idle` | Log on the shoulder | KayKit | `Idle_A` | adapted | CC0 1.0 |
| `carry_idle` | Log in both arms | KayKit | `Idle_A` | adapted | CC0 1.0 |
| `carry_idle` | Log on the head | KayKit | `Idle_A` | adapted | CC0 1.0 |
| `hammer` | Steady hammering | KayKit | `Hammering` | as is | CC0 1.0 |
| `hammer` | Work at chest height | KayKit | `Working_A` | as is | CC0 1.0 |
| `hammer` | Kneeling at a post | ours |  | made | ours |
| `jump` | Quick hop | KayKit | `Jump_Full_Short` | as is | CC0 1.0 |
| `jump` | High leap | KayKit | `Jump_Full_Long` | as is | CC0 1.0 |
| `jump` | Take-off and landing | UAL1 | `Jump_Start` + `Jump_Land` | adapted | CC0 1.0 |
| `jump` | Two-foot stomp to flatten | ours |  | made | ours |
| `strike` | Straight right | UAL1 | `Punch_Cross` | as is | CC0 1.0 |
| `strike` | Haymaker | ours |  | made | ours |
| `strike` | Two-hand shove | ours |  | made | ours |
| `strike` | Diagonal slash | KayKit | `Melee_1H_Attack_Slice_Diagonal` | as is | CC0 1.0 |
| `strike` | Overhead chop | KayKit | `Melee_1H_Attack_Chop` | as is | CC0 1.0 |
| `strike` | Wide slash | KayKit | `Melee_1H_Attack_Slice_Horizontal` | as is | CC0 1.0 |
| `strike` | Leaping chop | KayKit | `Melee_1H_Attack_Jump_Chop` | adapted | CC0 1.0 |
| `strike` | Sword swing | UAL1 | `Sword_Attack` | as is | CC0 1.0 |
| `trade` | Quick jab | UAL1 | `Punch_Jab` | as is | CC0 1.0 |
| `trade` | Heavy punch | KayKit | `Melee_Unarmed_Attack_Punch_A` | as is | CC0 1.0 |
| `trade` | Left, right, left | ours |  | made | ours |
| `trade` | Rising uppercut | ours |  | made | ours |
| `kick` | Straight kick | KayKit | `Melee_Unarmed_Attack_Kick` | as is | CC0 1.0 |
| `kick` | Push kick to the belly | ours |  | made | ours |
| `kick` | Roundhouse | ours |  | made | ours |
| `kick` | Low shin kick | ours |  | made | ours |
| `reel` | Hit in the chest | UAL1 | `Hit_Chest` | as is | CC0 1.0 |
| `reel` | Hit in the face | UAL1 | `Hit_Head` | as is | CC0 1.0 |
| `reel` | Short recoil | KayKit | `Hit_A` | as is | CC0 1.0 |
| `reel` | Heavy recoil | KayKit | `Hit_B` | as is | CC0 1.0 |
| `reel` | Folded by a belly blow | ours |  | made | ours |
| `reel` | Spun by a blow to the jaw | ours |  | made | ours |
| `shoved` | Stumbling back | ours |  | made | ours |
| `shoved` | Knocked onto the backside | ours |  | made | ours |
| `shoved` | Hop back, off balance | KayKit | `Hit_B` | adapted | CC0 1.0 |
| `hack` | Two-handed smashing | KayKit | `Melee_2H_Attack_Chop` | as is | CC0 1.0 |
| `hack` | Side to side blows | KayKit | `Melee_1H_Attack_Slice_Horizontal` | as is | CC0 1.0 |
| `hack` | Heavy swings | UAL1 | `Sword_Attack` | as is | CC0 1.0 |
| `hack` | Bare fists and shoulder | ours |  | made | ours |
| `throw` | Overarm throw | KayKit | `Throw` | as is | CC0 1.0 |
| `throw` | Magic push, one hand | KayKit | `Ranged_Magic_Shoot` | as is | CC0 1.0 |
| `throw` | Quick palm shot | UAL1 | `Spell_Simple_Enter` + `Shoot` + `Exit` | adapted | CC0 1.0 |
| `throw` | Two-handed blast | ours |  | made | ours |
| `taunt_hide` | Peekaboo | ours |  | made | ours |
| `taunt_hide` | Mock fear, knees shaking | ours |  | made | ours |
| `taunt_hide` | Turning away, one hand up | ours |  | made | ours |
| `taunt_wave` | Friendly wave | KayKit | `Waving` | as is | CC0 1.0 |
| `taunt_wave` | Come here, then! | ours |  | made | ours |
| `taunt_wave` | Huge arm over the head | ours |  | made | ours |
| `taunt_punch` | Crouch, then uppercut | ours |  | made | ours |
| `taunt_punch` | Shadow boxing, low | ours |  | made | ours |
| `taunt_punch` | Leap and stomp | KayKit | `Skeletons_Taunt` | adapted | CC0 1.0 |
| `taunt_punch` | Threatening show | KayKit | `Skeletons_Taunt_Longer` | adapted | CC0 1.0 |
| `fall` | Flat on the back | KayKit | `Death_A` | as is | CC0 1.0 |
| `fall` | Slow collapse | KayKit | `Death_B` | as is | CC0 1.0 |
| `fall` | Dramatic death | UAL1 | `Death01` | as is | CC0 1.0 |
| `fall` | Crumbling down | KayKit | `Skeletons_Death` | adapted | CC0 1.0 |
| `drown` | Treading water, frantic | UAL1 | `Swim_Idle_Loop` | adapted | CC0 1.0 |
| `drown` | Arms beating the surface | ours |  | made | ours |
| `drown` | Going under, one hand up | ours |  | made | ours |
| `flung` | Spread-eagled, cartwheel | ours |  | made | ours |
| `flung` | Backward somersault | ours |  | made | ours |
| `flung` | Limp rag doll | ours |  | made | ours |
| `tumble` | Forward rolls | UAL1 | `Roll` | adapted | CC0 1.0 |
| `tumble` | Tucked ball | ours |  | made | ours |
| `tumble` | Log roll, arms loose | ours |  | made | ours |
| `tumble` | Backward, legs over head | ours |  | made | ours |
| `panic` | Arms in the air | KayKit | `Running_A` | adapted | CC0 1.0 |
| `panic` | Holding the head | UAL1 | `Sprint_Loop` | adapted | CC0 1.0 |
| `panic` | Beating out the flames | KayKit | `Running_B` | adapted | CC0 1.0 |
| `carbonized` | Frozen, arms up | ours |  | made | ours |
| `carbonized` | Jolted, then topples | ours |  | made | ours |
| `carbonized` | Curled up, crouched | ours |  | made | ours |
| `spirit` | Rising, arms opening | ours |  | made | ours |
| `spirit` | Sitting up out of the body | ours |  | made | ours |
| `spirit` | Woken from the ground | KayKit | `Skeletons_Awaken_Floor` | adapted | CC0 1.0 |
| `spirit` | Spiralling up | ours |  | made | ours |
| `listen` | Cross-legged, nodding | ours |  | made | ours |
| `listen` | Chin in hand | ours |  | made | ours |
| `listen` | Swaying, hands on knees | ours |  | made | ours |
| `preach` | Calm explaining | UAL1 | `Idle_Talking_Loop` | adapted | CC0 1.0 |
| `preach` | Chopping the air | ours |  | made | ours |
| `preach` | Sweeping over the crowd | ours |  | made | ours |
| `preach` | Pointing to the sky | ours |  | made | ours |
| `preach_raise` | Slow lift, two hands | ours |  | made | ours |
| `preach_raise` | One hand, step forward | ours |  | made | ours |
| `preach_raise` | Sudden, up on the toes | ours |  | made | ours |
| `preach_hold` | Both arms crossed on it | ours |  | made | ours |
| `preach_hold` | One arm, the other behind | ours |  | made | ours |
| `preach_hold` | Head bowed over it | ours |  | made | ours |
| `preach_high` | Both arms up, still | ours |  | made | ours |
| `preach_high` | Shaking it at the sky | ours |  | made | ours |
| `preach_high` | Swaying side to side | ours |  | made | ours |
| `pedal` | Upright, holding the rail | ours |  | made | ours |
| `pedal` | Racing, leaning in | ours |  | made | ours |
| `pedal` | Hands at the tiller | UAL1 | `Driving_Loop` | adapted | CC0 1.0 |
| `pedal` | Tired, arms hanging | ours |  | made | ours |
| `set_fire` | Kneeling, torch held low | ours |  | made | ours |
| `set_fire` | Squatting, blowing on embers | ours |  | made | ours |
| `set_fire` | Striking a spark | ours |  | made | ours |
| `set_fire` | Kneeling at work | UAL1 | `Fixing_Kneeling` | as is | CC0 1.0 |
| `scratch` | The head, puzzled | ours |  | made | ours |
| `scratch` | The backside | ours |  | made | ours |
| `scratch` | Under the arm | ours |  | made | ours |
| `scratch` | Belly, with a yawn | ours |  | made | ours |
| `pushup` | Regular | KayKit | `Push_Ups` | as is | CC0 1.0 |
| `pushup` | Slow and tired | ours |  | made | ours |
| `pushup` | One arm, showing off | ours |  | made | ours |
| `pushup` | Explosive hop | ours |  | made | ours |
| `eat` | Sitting, biting a fruit | ours |  | made | ours |
| `eat` | Crouched, both hands | ours |  | made | ours |
| `eat` | Picking, then eating | ours |  | made | ours |
| `drink` | Cupped hands | ours |  | made | ours |
| `drink` | On all fours, like an animal | ours |  | made | ours |
| `drink` | Squatting, one hand | ours |  | made | ours |

## Fight-only moves

| Pose | Variation | Source | Original clip | Use | Licence |
|---|---|---|---|---|---|
| fight only | Fists up | ours |  | made | ours |
| fight only | Weapon ready | UAL1 | `Sword_Idle` | as is | CC0 1.0 |
| fight only | Forearm block | ours |  | made | ours |
| fight only | Duck under | ours |  | made | ours |
| fight only | Lean back | ours |  | made | ours |
| fight only | Hop back | KayKit | `Dodge_Backward` | adapted | CC0 1.0 |
| fight only | Catch the foot and twist | ours |  | made | ours |
| fight only | Weapon parry | KayKit | `Melee_Block_Hit` | as is | CC0 1.0 |
| fight only | Block and strike back | KayKit | `Melee_Block_Attack` | as is | CC0 1.0 |
| fight only | Shuffle forward | ours |  | made | ours |
| fight only | Shuffle back | ours |  | made | ours |

## How a synchronous fight works

1. For each attack, measure the moment of contact and the reach.
2. Place the two units at that reach before the blow starts.
3. A unit that is hit starts its reaction at the contact. A block, duck or dodge starts 0.08 to 0.22 s earlier.
4. Each attack has at least one matching answer, and some answers lead straight into a counter-attack.

So any attack can be paired with any answer without drawing the two units together, and each unit keeps its own sprites.

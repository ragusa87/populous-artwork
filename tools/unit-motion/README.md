# Unit motion

Puts a skeleton in a unit's model, moves the game's CC0 clips onto it, adds the poses we wrote, and shows it all on a page
where the owner reviews and corrects them. Private copy of the page on claude.ai:
<https://claude.ai/artifact/DkosRfpmaJAqELTPf2Xb9k>.

## Use it

Needs Python with NumPy and Pillow, and open-populous beside this repository (or `GAME=<its folder>`).

```sh
sh tools/unit-motion/build.sh /tmp/motion
python3 -m http.server -d /tmp/motion
```

On the page: pick a pose, then **Looks good**, a **Note**, or **Correct it** (choose a key, bend a joint; only that moment
changes and it blends into the keys beside it). **Copy my review** gives a text; saved as `review.json`, it is applied by:

```sh
sh tools/unit-motion/build.sh /tmp/motion review.json
```

## Files

- `index.html`: the page (three.js); it loads `shaman.glb` beside it.
- `unit_poses.py`: our skeleton, the poses as numbers at a few times, the list of poses, the corrections.
- `rig_shaman.py`: which part of the model follows which joint; writes the rigged GLB.
- `unit_rig.py`: rotations, arm and leg solving, moving another skeleton's clips onto ours, reading and writing GLB.
- Tests: `cd tools/unit-motion && python3 -m unittest`.

## The 38 poses the game can show

From open-populous (`units/art.rs`, `docs/specs/unit-art.md`, December 2026). Its baked sprites have only 7 of them today:
idle, walk, pray, cast, fall, drown, stranded; another pose stands in for the rest. `Jump` has two clips here, with and
without the staff.

### The Shaman

| Pose in the game | Clip | Who | What it shows | Made from |
|---|---|---|---|---|
| `Idle` | `Idle_Staff` | all units | Stand: standing, breathing | body Quaternius, arms ours |
| `Walk` | `Walk_Staff` | all units | Walk: one full stride, in place | body Quaternius, arms ours |
| `Pray` | `Pray_Staff` | all units | Pray: on one knee, head bowed | ours |
| `Cast` | `Cast_Staff` | Shaman only | Cast a spell: crouch, jump, the spell in raised hands, land | ours |
| `Fall` | `Fall_Staff` | all units | Fall and die: hit, falls on the back; the last frame stays while dead | ours |
| `Drown` | `Drown` | all units | Drown: arms flailing, under water to the waist | ours |
| `Strike` | `Strike_Staff` | all units | Strike: a swinging blow that knocks the other back | ours |
| `Trade` | `Trade_Staff` | all units | Trade blows: a blow given while taking one | ours |
| `Kick` | `Kick_Staff` | all units | Kick: a kick the other cannot return | ours |
| `Reel` | `Reel_Staff` | all units | Take a hit: struck in a fight | ours |
| `Shoved` | `Shoved_Staff` | all units | Shoved: tilted back, just before being thrown | ours |
| `Hack` | `Hack_Staff` | all units | Wreck a building: hitting an enemy building again and again (not preachers) | ours |
| `Flung` | `Flung_Staff` | all units | Thrown in the air: flat in the air, arms spread; the game spins it | ours |
| `Tumble` | `Tumble_Staff` | all units | Roll down a slope: rolling on the ground | ours |
| `Carbonized` | `Carbonized_Staff` | all units | Struck by lightning: charred black for an instant | ours |
| `Spirit` | `Spirit_Staff` | all units | Spirit rising: see-through, leaving the body; the game lifts it | ours |
| `Pedal` | `Pedal_Staff` | all units | Pedal a vehicle: sitting, the feet going round | ours |
| `Jump` | `Board_Staff` | all units | Get on, get off: a leap on or off a boat or a balloon | ours |

### The other units only

| Pose in the game | Clip | Who | What it shows | Made from |
|---|---|---|---|---|
| `Stranded` | `Arms_Up` | all but the Shaman | Cheer: both arms up; shown when a match is won | ours |
| `Chop` | `Chop` | brave | Cut wood: axe swung at a trunk | ours |
| `CarryWalk` | `Carry_Walk` | brave | Walk with wood: a log in both arms | body Quaternius, arms ours |
| `CarryIdle` | `Carry_Idle` | brave | Stand with wood: a log in both arms | body Quaternius, arms ours |
| `Hammer` | `Hammer` | brave | Build: one blow of the axe, then a wait | ours |
| `Jump` | `Flatten` | all but the Shaman | Flatten, guard's dance: crouch, arms up, jump, land | ours |
| `Panic` | `Panic` | all but the Shaman | Run in panic: running from bees or on fire, arms waving | body Quaternius, arms ours |
| `Throw` | `Throw` | firewarrior | Throw fire: overarm throw | ours |
| `SetFire` | `Set_Fire` | spy | Set a building on fire: on one knee at a wall, firebrand held out | ours |
| `Listen` | `Listen` | all but the Shaman | Listen to a preacher: sits down and stays seated | ours |
| `PreachRaise` | `Preach_Raise` | preacher | Sermon: raise the book: once, as a round starts | ours |
| `PreachHold` | `Preach_Hold` | preacher | Sermon: hold the book: between two gestures | ours |
| `Preach` | `Preach` | preacher | Sermon: gesture: the free arm speaks | ours |
| `PreachHigh` | `Preach_High` | preacher | Sermon: book held high: both arms up | ours |
| `TauntHide` | `Taunt_Hide` | brave | Taunt: hide the eyes: waiting for a duel | ours |
| `TauntWave` | `Taunt_Wave` | brave | Taunt: wave: waiting for a duel | ours |
| `TauntPunch` | `Taunt_Punch` | brave | Taunt: crouch and punch: waiting for a duel | ours |
| `Scratch` | `Scratch` | brave | Bored: scratch: idle for too long | ours |
| `Pushup` | `Pushup` | warrior, firewarrior | Bored: push-ups: idle for too long | ours |
| `Eat` | `Eat` | wildman | Eat fruit: beside a tree | ours |
| `Drink` | `Drink` | wildman | Drink: kneeling at the shore | ours |

The other units have no model yet: the Shaman stands in for them, with plain tools. In the fights they need their own weapon.

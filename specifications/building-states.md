# Building sizes and states

What every building must be able to *look like* during a game, and why. Facts come from the game project's specs
(open-populous3 `docs/specs/buildings.md`, `huts-and-training.md`, `combat.md`); choices of ours are marked
**[ours]**. Each universe designs its own look for these states; the list of states is the same for all.

## 1. Huts come in three sizes

The hut is the only building that grows. It is placed small and grows by itself while people live in it:

| Size | Population it adds to the tribe | People inside | Wood |
|---|---|---|---|
| Small (1) | 3 | up to 3 | 3 pieces |
| Medium (2) | 5 | up to 4 | 3 pieces |
| Large (3) | 7 | up to 5 | 3 pieces |

- People inside a hut breed new braves and make mana; a bigger hut houses more and supports a bigger tribe.
- Growing: when the hut is ready, its occupant braves walk out with wood and **rebuild it as the next size**: the hut
  becomes a construction site of the bigger size, built like any building (section 2), then people move back in.
- Damaged while growing, a hut may fall back to its previous size [the game's own guess, not confirmed].
- Every size costs the same 3 pieces of wood: a bigger hut is not "more wood", it is **more room**.

**Art needs** for each universe:
- Three clearly different sizes, readable from the RTS camera: the player must see at a glance how big each hut is
  (it tells them how much population and mana it gives). Growth should look like the same home getting bigger
  (extra room, second roof, annex, yard), not like three unrelated buildings.
- All three sizes share one footprint in the game today; a bigger size may use more of it or rise higher. Small
  "add-ons" around medium and large huts (a log pile, a drying rack, a fence) are welcome.
- Three style variants per kind are allowed: the game picks one at random per building, so a village is not a row of
  clones [ours: variants are optional extras, not required for the comparison].

## 2. One mechanic: the wood in the building

Every state below is driven by a single number: **how many pieces of wood the building holds out of what it costs**.

| Kind | Wood (pieces) |
|---|---|
| Hut (each size) | 3 |
| Guard Tower | 5 |
| Boat Hut | 5 |
| Temple, Warrior, Fire Warrior and Spy Training Huts | 8 |
| Balloon Hut | 11 |

- **Construction**: braves flatten the ground, then bring wood one piece at a time; each piece adds to the building.
  When all the wood is in, it is complete.
- **Damage**: attackers wear a building down; a fire, a Blast or fire warriors' bolts wear it too. At each threshold
  it **loses one piece of wood**. A damaged building therefore drops back to the look of a building *under
  construction* at the stage its remaining wood gives — in the original game, a damaged building and an unfinished
  one look the same.
- **Repair**: braves bring wood back exactly as they build: the building climbs the same stages again.
- **Dismantling**: the owner can take a building apart; braves pull out one piece at a time, the stages run
  backwards, each piece is dropped as wood by the door.
- **Destroyed** when its last piece is gone (worn down or burnt): it disappears and leaves **ashes** on its ground.

So **one sequence of stages per building serves four situations**: building up, being damaged, being repaired, being
dismantled. That is the most important rule for the art: design the stages once, as parts that can be added and
removed in order.

### The stages

| Stage | When | What it should show |
|---|---|---|
| Plan | ground being flattened, before any wood is built in | a marked outline on the ground (pegs, cords, a drawn line), the first wood pile by the door |
| 0 | the first piece | the bare frame: corner posts, main beams, the door posts |
| 1 | about a third | frame complete, walls started |
| 2 | about two thirds | walls closed, roof frame or half the roof |
| 3 | all but the last piece | almost finished, roof covering incomplete |
| Complete | all wood in | the finished building, tribe colour, details, door |

The game shows stage `= (wood × 4 − 1) / (cost − 1)`, clamped to 0-3: a hut (3 pieces) only goes through stages 0,
1 and 2 before being complete; a 5-piece building or more through all four. Design 4 stages; a hut uses the first three.
Wood not yet built in lies **as a pile of logs by the door** (the same wood-piece look as elsewhere in the game).

## 3. Telling damage apart from construction [ours]

The original draws a damaged building exactly like an unfinished one. We keep the same stages (it is the same
mechanic, and it keeps the art affordable) but add **overlays** so the player can tell "being built" from "being
hurt":

| Situation | Base | Overlay |
|---|---|---|
| Under construction / being repaired | stage 0-3 | clean new timber, braves working, wood pile at the door |
| Damaged | stage 0-3 | broken edges on the missing parts, scorch marks, a few fallen pieces; **dark damage smoke** puffs when a piece is lost |
| Being attacked | current stage | the building **shakes** briefly at each blow |
| Burning | current stage | a fire at the door and smoke over the building for its burn time; people run out; it loses pieces as it burns |
| Dismantling | stage 0-3 | tidy removal: no scorch, logs stacked by the door |
| Destroyed | — | ashes: a dark charred patch on the terrain (drawn by the terrain system), fading over time; nothing can be built there until it fades |

Also seen in the game, drawn by the engine from the finished model (the art only needs a model that can be split
into its faces/parts):
- **Exploding**: the building flies apart in pieces (earthquake, ground too steep after a spell).
- **Sinking**: a flooded building sinks and tilts into the water.

## 4. Attacked and destroyed from inside

How an enemy takes a building down (game spec `combat.md` "Attacking a building"):
1. The attacker walks to the **door** and hacks at it: the building shakes.
2. If people are inside, they **come out through the door** and fight the attacker on the ground in front of it (the
   first is pulled out and thrown outwards). The winner goes in; occupants who win go back inside.
3. The attacker, inside, **wrecks it from within**: it hacks at spots inside the footprint, one after another; every
   blow **shakes** the building.
4. Each time enough damage builds up, the building **loses a piece of wood**: parts of it disappear (the damage
   stages of section 2) and **the attacker becomes visible inside**, standing on the ground.
5. With its last piece gone the building is **removed**: **ashes** on the ground of its footprint, the attacker left
   standing on the ground where it was.

Fire warriors' fireballs and the Blast spell add to the same damage from outside.

**Shake and deform [ours, decided 2026-12-19]:** at each blow the whole building shakes and visibly **deforms**
(squashes, leans, bulges for a moment) and springs back, so the player sees from far away that it is being wrecked
from inside.

### Going in and out (occupants)

People live in and use buildings: they **walk to the door, go in, and are inside** (hidden) until they **come out by
the same door**. The art needs an enter and an exit for every kind of unit at that door (walking in through it,
stepping out of it), and the door must be where people visibly go in and out.

**Open question (owner, 2026-12-30): keep a closed door on the huts?** Units going in and out would need it to open and
close. Ways out: an open, dark doorway (nothing to animate); a door drawn ajar; or a door that moves, as a mesh of its own
that the game would have to learn to turn. Universe A's huts have a closed plank door for now.

| Building | Who goes in | How many |
|---|---|---|
| Hut | followers (to live, breed, make mana) | 3 / 4 / 5 by size |
| Guard tower | one follower or the Shaman, who then reaches farther (fireballs, spells, preaching) | 1 |
| Training huts, temple | the follower being trained | one at a time, the others wait at the door |
| Vault of knowledge | the Shaman only ([landmarks.md](landmarks.md)) | 1 |
| Boat hut, balloon hut | the vehicles they make carry people instead | — |

Builders go in and out the same way while building. For **path finding** a building is a solid obstacle: people walk
around it, and only the door is a way in (an attacker wrecking it is the one exception: it moves around inside the
footprint). Whether a building is occupied is a gameplay fact the player needs; showing it (e.g. smoke from a hut's
roof, a tribe banner up on an occupied tower) is an option for each universe [ours, proposal].

### Rules for every building people enter
(Huts, training huts, temple, guard tower, boat hut, balloon hut; also what the prison and vault need.)
- **One door at ground level, in the middle of the front wall** (the model's -Z side), easy to find, with **clear
  open ground in front of it**. The game puts the door point just outside the middle of the front side: people go in
  and out there, builders drop their wood pile there, occupants come out and fight there. A door off-centre, on a
  corner or on another side would not match where units stand.
- **The inside is on the ground, inside the footprint**: one room at ground level. No upper floors or lofts people
  would be in; nothing that hides a unit standing inside once walls are gone.
- **Walls and roof are made of parts that can be removed** one by one (the damage stages), revealing the room and
  the unit in it. Removing parts must never leave the building floating or the unit hanging in the air.
- **One sturdy mass** that reads well when it shakes and deforms; no thin, tall, separate elements that look broken
  or detached when the building squashes.
- **Don'ts:** ladders; raised doors or platforms people would climb to; whole buildings on stilts, legs or posts;
  fences, walls or steps that close off the ground in front of the door; an interior that cannot be at ground level.
  - The guard tower is entered like the others, by a door at its foot; its occupant is inside it, not standing on
    top, and the tower's height is drawn as part of the building, not as a platform reached by a ladder.
  - The boat hut stands on the shore with its door and floor on land; only a jetty may stand on posts in the water.
    In the game the jetty is on the side opposite the door, and the boat is launched from there: keep both sides open.

## 5. Which buildings this applies to

- Built by braves (all the states above): hut (3 sizes), guard tower, temple, warrior, fire warrior and spy training
  huts, boat hut, balloon hut.
- Buildings placed by the level, never built nor dismantled ([landmarks.md](landmarks.md)):
  - **vault of knowledge** (the pyramid): entered by the Shaman, so it follows the door rules of section 4 (one
    ground-level door in the middle of the front wall, open ground in front); never burns, never wrecked;
  - **totems** (shaman's totem, stone head, totem pole, death totem): not entered, prayed around: a clear ring of
    ground all round them instead of a door.
- Other landmarks, not buildings: reincarnation site, obelisk.

## 6. Deliverables per universe

- `<x>.building.hut.sizes`: the three hut sizes side by side, same style, with growth reading as one home.
- `<x>.building.states`: one building (a training hut, 8 pieces) through plan, stages 0-3 and complete, then the same
  building damaged at stage 2, burning, and ashes.
- `<x>.building.attack`: the attack sequence of section 4 on one hut: fight at the door, shaking and deformed,
  walls gone with the attacker visible inside, ashes with the attacker on the ground.
- Every building sheet (`<x>.building.<kind>`) already includes frame / half built / complete; the stage parts must
  be **separable** for production (a model made of parts added in order, not one fused mesh).

Production note (for later): the game draws construction from parts keyed to the wood count; Tripo3D outputs one
fused mesh, so stage parts are cut in cleanup (or each stage generated and aligned) — see
[generation-pipeline.md](generation-pipeline.md).

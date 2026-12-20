# Gameplay constraints

What every visual universe must preserve. A change here is a gameplay decision, not an art decision: it needs the
game project's agreement and a note in this file, never a silent change in a concept.

## Genre and camera
- Real-time strategy / god game, with some character-level tactical control (selecting and directing small groups,
  the Shaman as a hero unit).
- High, rotatable perspective camera; the player zooms in and out. Units are small: a standing unit is about 34
  screen pixels tall at the default zoom (see [references/gameplay](../references/gameplay/README.md)).
- The world is not necessarily an island: continents, archipelagos and inland seas are all valid. The map wraps
  (a torus); there is no edge to dress.

## Resources: only two
- **Wood**: braves cut trees and carry wood; wood is used directly for construction (and for vehicles).
- **Mana**: followers generate it (more when worshipping); it pays for spells and for training specialists.
- No food, gold, stone, ore or any other resource. The art must not show stockpiles, mines, fields or markets
  that suggest one. Stone may appear as a *material* in landmarks and foundations, never as something gathered.

## Units
| Unit | Role | Fixed visual facts |
|---|---|---|
| Brave | worker: cuts and carries wood, builds, breeds, fights weakly | the most numerous; humble; empty hands when idle (wood when carrying) |
| Warrior | melee fighter, the toughest follower | broad, protected, a melee implement allowed |
| Fire Warrior | ranged fighter | **no physical weapon**: conjures and throws fireballs with bare hands |
| Preacher | converts enemies by preaching | non-violent, robed, an attribute of speech/ritual |
| Spy | disguises as other tribes, sabotages | stealthy; must read as a spy to its owner even when disguised |
| Shaman | the tribe's leader, casts every spell | **young, feminine, wears a mask, feathered/tribal**; the most distinctive unit |
| Wildman | neutral, convertible | uncivilised, no tribe colour |

The Shaman follows the *previously preferred* concept (see
[existing-concepts](../references/existing-concepts/README.md)): a mask that leaves the lower face visible, feathers.
The later full-face-mask redesign was rejected and must not come back.

Each specialist must be identifiable by silhouette, clothing, equipment and animation. Tribes share the same designs:
only a recolourable tribe element tells them apart (conversion, capture and the spy's disguise are colour changes):
[tribe-colour.md](tribe-colour.md).

## Buildings
Gameplay buildings: Hut (three sizes: it grows by itself), Warrior Training Hut, Temple (Preacher training), Fire Warrior
Training Hut, Spy Training Hut, Guard Tower, Boat Hut, Balloon Hut. Also present in the game: walls/gates, prison,
reconversion site (lower priority).

**Balloon Hut (owner, 2026-12-20), in every universe:** the balloon it makes is a separate vehicle that appears on
top of the building. The hut has **no roof**: a workshop open to the sky, so the balloon is made inside and rises
out through the open top, with no trapdoor or opening roof to animate. The building alone shows no finished balloon
(at most an envelope being sewn inside). No other building has an open top or a hole in its roof, so the open top
says "balloon hut" alone.

Also buildings, placed by the level and never built from wood: the **Vault of Knowledge** (the pyramid; the Shaman
goes in) and the **Totems**, the Stone Head being one of their looks (people pray around them). Their function and
states: [landmarks.md](landmarks.md).

- All the wood-built ones are built by braves, in visible stages (plan on flattened ground, frame, finished). Each needs a
  readable empty / partial / complete state and a door the units walk into.
- Primitive, tribal, practical. Not ruins, not monuments.
- Footprints are fixed by the game (a cell grid); the art fits them, not the reverse.
- People go **into** buildings, and enemies fight occupants at the door then wreck the building from inside: one
  ground-level door, interior on the ground, no ladders, stilts or raised entrances
  ([building-states.md](building-states.md) "Attacked and destroyed from inside").
- Hut sizes, and construction, damage, repair, dismantling, fire and ashes (one mechanic: the wood a building
  holds): [building-states.md](building-states.md).

## World structures and landmarks
Reincarnation Site (where the Shaman is reborn), Stone Head (worshipped for a spell), Obelisk, Vault of Knowledge
(grants a spell or building), Idol/Totem, Campfire (gathering point), trees (the wood source), wood piles, boats
and balloons (vehicles built from wood). Landmarks may feel older and stranger than the village. What each
landmark does and which states it shows (rising, prayed at, sinking, opening, spent): [landmarks.md](landmarks.md).

## Terrain technology (keep)
The ground is drawn from a heightmap through a palette lookup:
- a per-theme palette of land colours, indexed by **height** (rows, perturbed by noise) and **brightness**
  (columns, from slope lighting);
- a tiled **detail/displacement noise** that breaks up the bands;
- **slope and cliff remapping**: steep cells take a remapped colour;
- terrain **patterns/stamps**; a separate water displacement for the sea.

A universe redesigns the visual content of these inputs (ramps, noise character, cliff colours, water look), not
the system. Terrain is raised, lowered and flattened by spells: every band must look right freshly exposed.

## Magic
Spells are the spectacle: blast, lightning, swarm, whirlwind, firestorm, erosion, swamp, land bridge, flatten,
earthquake, volcano, Angel of Death, hypnotism, invisibility, convert, shield, teleport, bloodlust, armageddon,
ghost army. Effects must be visible from the RTS camera and readable as *whose* spell (tribe tint where useful).

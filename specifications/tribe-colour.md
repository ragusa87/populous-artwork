# Tribe colour

How the four tribes are told apart. Facts from the game project's specs (open-populous3 `docs/specs/unit-art.md`
"Tribe colours", `units.md` "Spies", `vehicles.md`, `buildings.md`); choices of ours are marked **[ours]**.

## The rule

**Every tribe uses the same units and the same buildings.** A red Warrior and a blue Warrior are the same design:
the only difference is the colour of a designated **tribe element**, which the game recolours per tribe. Never a
different shape, accessory, pattern or material per tribe.

Why it has to be "just a colour change":
- The game draws one model per kind and swaps the tribe colour when loading (units: a magenta key ramp; buildings: a
  material named `Tribe`), see "Technical delivery" below.
- Ownership changes during a game, and only the colour changes with it: a unit converted by a preacher, an empty
  vehicle taken over by another tribe, a captured or neutral boat or balloon.
- The **spy's disguise** is a colour change: while it settles, its tribe element **blinks** between its real tribe's
  colour and the disguise's; once settled it shows the disguise colour. (Other tribes always see a spy as a plain
  Brave; its owner sees the spy.) The design only works if the tribe element alone says who someone belongs to.

## The four tribes

| Tribe | Colour | HEX |
|---|---|---|
| 1 | blue | `#2659F2` |
| 2 | red | `#E62619` |
| 3 | yellow | `#F2D926` |
| 4 | green | `#33BF33` |

Concepts are drawn in **flat saturated blue** for the tribe element (the first tribe); production art uses the key
(below). No other blue, red, yellow or green of that saturation on units, buildings or vehicles, and terrain stays a
step less saturated ([ART_BIBLE.md](../ART_BIBLE.md) "Readability rules").

## What the tribe element must do

For every unit kind, building and vehicle, each universe names its tribe element (a table in its README). It can be:
- a **garment**: wrap, robe, cape, sash, hood lining;
- an **accessory**, the same for every tribe and only its colour changing: the binding or wrapping of a Warrior's
  club, a shield's face or rim, ribbons on the Shaman's staff, a headgear crest, feathers, a Preacher's rattle or
  horn, a banner;
- best, **both**: an accessory for character, plus a garment so the tribe still reads when the accessory is hidden.
  Held items come and go with the pose (put down to chop or carry wood, behind the body from some directions,
  under water when drowning, dropped when dead) and swap hands in mirrored directions; a unit whose only tribe
  colour is in its hand loses its tribe in those poses.

Each universe checks:
1. **Readable at game size**: on a unit 34 px tall, the tribe element is a clear patch, not a thread. Guide [ours]:
   about a fifth to a third of the visible figure, e.g. a garment plus one accessory.
2. **Readable in every pose**: idle, walk, fight, pray, carry wood, drown (upper body only), fall; the garment part
   covers the poses where an accessory is hidden.
3. **Visible from every side**: units are seen from 8 directions and the camera rotates around buildings. A front-only
   badge fails; a garment around the body, a cape over the back, bands all around a building work.
4. **The same element across kinds** where possible, so a tribe reads as one group: e.g. every unit wears the
   tribe colour on its main garment, every building on its band or banner.
5. **Shaded, not flat**: it keeps light and shadow (the key ramp has four steps), so it reads as cloth or paint on the
   object, not as a sticker.
6. **Not the only way to read the kind**: silhouettes tell the kind (Warrior vs Brave), the colour tells the tribe.
   Never use colour to tell kinds apart.

### Units
- Every follower and the Shaman carry it; **wildmen do not** (neutral, no tribe).
- The **Spy** must carry as much tribe colour as the others, even if sneaky: its disguise is that colour.
- The Shaman's tribe colour should be her strongest: she leads the tribe and is the most watched unit.

### Buildings
- Every wood-built building carries it on a part visible from all sides and from above (bands around walls, roof
  tips, banners, painted posts), and through **all construction and damage stages**: from the bare frame on, a
  tribe-coloured element (a banner on a post, painted pegs of the plan) shows whose site it is
  ([building-states.md](building-states.md)).
- The **reincarnation site** stones carry the owner's colour ([landmarks.md](landmarks.md)).
- **Vault, totems, obelisk**: no owner, no tribe element (neutral) [ours: their gifts go to whoever prays].
- **Neutral (unowned) buildings and vehicles**: the tribe element shown in a neutral undyed colour (bone, natural
  fibre) [ours].

### Vehicles
Boats and balloons carry it on a large surface (sail, hull band, balloon envelope): they change owner when another
tribe's people board an empty one.

## Technical delivery (production)

- **Units**: the tribe element is painted with the 4-step magenta key ramp, the only magenta in the art:

  | Key | Meaning |
  |---|---|
  | `#FF80FF` | highlight |
  | `#FF00FF` | base |
  | `#B000B0` | shade |
  | `#600060` | deep shade |

  The game's sprite baker renders the tribe material in this key and swaps it for each tribe's ramp.
- **Buildings and vehicles**: the tribe element is a separate material named `Tribe` (light neutral base), tinted
  per tribe by the game; every other material keeps its colour.
- Generated models (Tripo3D) bake one texture: the tribe element must be split into its own material in cleanup
  ([generation-pipeline.md](generation-pipeline.md) "Game delivery"). Concepts with the element in one flat blue make
  that split easy; a blue that also appears elsewhere makes it hard.

## Checking it

- `<x>.tribes.recolour` (step 4 of each universe's prompts): the approved Brave, Shaman and hut edited to red, yellow
  and green by changing **only** the blue parts. If anything else changes, or a tribe vanishes against the terrain,
  the tribe element is not well isolated.
- [visual-evaluation.md](visual-evaluation.md) test 3 (tribe recolour).

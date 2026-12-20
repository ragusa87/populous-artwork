# Universe F — Hidepaint

**Status:** exploration. Not selected, not rejected. Added on 2026-12-20 from the owner's request: "totally
different, more isometric, colourful, with raw tribal materials". Prompts: [prompts/](prompts/). Outputs:
[generated/](generated/), images in the [gallery](generated/images/README.md). Board: [board/](board/README.md).

## 1. Manifesto
A sunny land of **braided rivers**: wide shallow turquoise water splitting around pale gravel bars, flower meadows,
lone giant shade trees. Its people build only with **raw materials**: logs left in their bark, stretched rawhide
stitched with sinew, bone, horn and river stones, nothing sawn, nothing smoothed. Then they **paint every hide**: the
whole village is a field of big bold bands, dots and triangles in four mineral pigments (chalk white, charcoal,
ochre, malachite). Colourful, raw and cheerful. Magic is pigment too: **glowing violet dust** that paints the world
for a moment, as if by an invisible hand.

## 2. Mood and atmosphere
Clear midday light, crisp shadows, saturated but controlled colour; lively and hand-made. Degree of stylisation:
**high** — chunky toy-like shapes, like a diorama built from real wood, hide and pebbles.

**Camera**: concepts are shown from high above with very little perspective (near-isometric), as asked. The game's
camera is a high, rotating **perspective** camera ([gameplay-constraints.md](../../../specifications/gameplay-constraints.md)):
every building is designed to read from all sides, and the near-isometric look is a presentation choice, not a
change of camera.

## 3. Palette

| Name | HEX | Role |
|---|---|---|
| Meadow | `#A3B84E` | grass, lowland |
| Deep Meadow | `#5F8A3A` | groves, shade |
| River Turquoise | `#3FB5A8` | shallow water |
| Deep Channel | `#2A6E7A` | deep water |
| Gravel Grey | `#C9C4B5` | gravel bars, paths |
| Bark Brown | `#6E5038` | raw logs, earth |
| Rawhide Cream | `#E3CFA6` | hides, unpainted |
| Chalk White | `#F2EEE3` | pigment |
| Charcoal | `#2B2824` | pigment |
| Ochre | `#C98A2E` | pigment |
| Malachite | `#2E9E7E` | pigment |
| Spell Violet | `#8456FF` | magic primary (spells only) |
| Violet Glow | `#C9B3FF` | magic glow (spells only) |

**The colour rule**: the world is colourful through the land (turquoise, gravel, meadows, white and orange flowers)
and the four pigments. **Blue, red, yellow and bright green are tribe colours**: they never appear in decoration or
flowers, only as the tribe element. Ochre stays earthy next to the yellow tribe, malachite blue-green next to the
green tribe. Never magenta (the tribe key); violet only in spells.

## 4. Terrain direction
- **Height ramp** (deep to high): deep channel `#2A6E7A` → river turquoise `#3FB5A8` → gravel grey `#C9C4B5` →
  meadow `#A3B84E` → deep meadow `#5F8A3A` → bark-brown earth `#7A5E44` → grey rock `#8E8A82` with ochre layers.
- **Brightness**: crisp, high sun; short soft shadows.
- **Detail noise**: flower dots (white, orange) and grass tufts, low contrast.
- **Cliffs** (slope remap): layered grey-and-ochre rock.
- **Water**: braided channels, shallow turquoise over gravel, deep channel blue-green in the middle.
- **Vegetation (wood)**: lone giant shade trees and groves of white-barked river poplars; willows on the banks.
- **Stamps/patterns**: gravel bars, flower meadows, boulder fields.
- **Biome stretch**: dry (gravel and ochre, few flowers), snow (white gravel, frozen channels), volcanic (black
  gravel, rust rock): braided rivers exist in all of them.

## 5. Materials
- **Wood**: raw logs with their bark on, bent raw poles; notched, lashed with sinew. Never sawn planks.
- **Hide**: stretched rawhide stitched with sinew, painted with the four pigments; the tribe colour as dyed hide.
- **Bone and horn**: finials, headdresses, ribs of the vault, tools.
- **Stone**: river stones and boulders, set in mud; painted with dots. **Metal**: none.

## 6. Characters
- **Proportions**: about 5 heads, chunky, painted skin (white dots, charcoal and ochre bands).
- **Brave**: rawhide tunic laced with sinew, a short blue dyed hide cape and a blue headband, chalk-white dots on the
  arms, bare feet; a stone axe when cutting.
- **Warrior**: the broadest; thick rawhide plates laced with sinew, a rawhide cap with a bone ridge (no horns), a big
  oval rawhide shield with a blue face, a knobbed raw-wood club, a blue sash.
- **Fire Warrior**: lean, chest painted with charcoal and ochre bands, blue loincloth and arm bands; **no weapon**: a
  small flame above each open palm.
- **Preacher**: a long robe of stitched hides dyed blue with chalk-white bands, a tall headdress of stacked bone
  discs, a hide frame drum.
- **Spy**: crouched in a cloak of shaggy unpainted hide, a hood lined in blue, a bone knife.
- **Shaman**: a young slender woman, a **half-mask of white-painted bone** over brow, eyes and cheekbones (mouth and
  chin visible), an upright crest of white, charcoal and ochre feathers with blue tips standing above her head, a long
  blue hide cloak with white dots, a raw branch staff hung with horn and painted pebbles.

## 7. Buildings
Raw logs and painted hides; one door at ground level in the middle of the front wall, open ground in front, no steps
or platforms. Tribe colour: a big dyed hide banner on a pole on the roof and a band around the wall; all other paint
in the four pigments. Construction shows the raw-log frame, then hides tied on, then the paint last.
- **Hut**: a round dome of painted rawhide over bent poles, weighted by a ring of river stones; two and three domes
  joined.
- **Warrior Training Hut**: a long low hall of bark-on logs with notched corners, a hide roof, hide-wrapped posts.
- **Temple**: a large round hall of upright bark-on logs under a tall pointed roof of overlapping painted hides,
  crowned with a bundle of horns, on the ground.
- **Fire Warrior Training Hut**: a squat round hut of river stones in mud and logs, a smoke hole, an ember pit.
- **Spy Training Hut**: a low hide dome under a willow, painted in grass-green and charcoal stripes.
- **Guard Tower**: a tall solid crib of crossed logs filled with river stones, door at its foot, a hide roof and a
  horn at the top (no ladder, no outside stairs).
- **Boat Hut**: a long log-and-hide shed on a gravel bar, door and floor on land, a short log jetty; dugout canoes.
- **Balloon Hut**: a hide workshop on the ground, a log frame behind it holding a balloon of stitched painted hides.
- **Vault of knowledge** (the pyramid): an ancient mound of huge grey boulders, a stone door that slides up, a crown
  of giant bone ribs, standing while fresh, folded down when spent.
- **Totems** (a clear ring of ground all round): shaman's totem = painted boulders stacked slightly out of line,
  settling straight when completed; stone head = a round boulder head with chalk-white eyes (not a long-faced island
  statue), nodding while active; totem pole = a raw log hung with horns and painted stones (no carved faces); death
  totem = a charcoal standing stone with ochre bands.
- **Landmarks** ([specifications/landmarks.md](../../../specifications/landmarks.md)): reincarnation site = eight
  painted river boulders with a blue band on an octagon of levelled gravel; obelisk = a tall standing stone with
  white dots; campfire = a ring of river stones with crossed logs.

**Sizes and states** ([specifications/building-states.md](../../../specifications/building-states.md)): three hut
sizes as one home growing by domes; construction as frame, hides, then paint (a building under construction is
unpainted); damage as torn hides, snapped poles, scorch marks; burning at the door; ashes when destroyed.

## 8. Magic
**Pigment that glows**: clouds of violet dust blow from the caster, settle into big glowing painted strokes on the
ground, water or people, and the spell happens along them; then the glow fades and the dust settles. Bright violet
with a pale violet glow, a colour nobody can make with their four pigments. Example: **Land Bridge** = violet dust
across the river paints a glowing path on the water, earth and gravel rise along it into a bridge no wider than a hut.

## 9. UI
Stretched painted rawhide panels on raw-log frames, white and charcoal bands, blue tabs, bold rounded lettering,
pictogram icons painted in ochre and white.

## 10. Avoid
- **Tribe colours as decoration**: blue, red, yellow and bright green only as the tribe element (v01 painted all four
  everywhere, which hides who owns what).
- Copying real peoples' patterns and regalia: Native American, Plains, Pacific Northwest, Amazonian, Aztec, Maya,
  Maori; feather war bonnets, tipis, totem poles, carved faces on buildings. Keep the patterns to big simple bands,
  dots and triangles.
- Skulls, grim trophies; metal; horned helmets; torches and braziers (glow is for spells).
- Stairs, stone platforms, porches, raised doors, stilts, decks over water.
- A full-face mask on the Shaman; weapons on the Fire Warrior.

## Tribe colour

The same designs for all four tribes; only the **tribe element** changes colour
([specifications/tribe-colour.md](../../../specifications/tribe-colour.md)). Drawn in flat blue in concepts.

| Who | Tribe element |
|---|---|
| Brave | hide cape and headband |
| Warrior | shield face and sash |
| Fire Warrior | loincloth and arm bands |
| Preacher | the whole robe |
| Spy | hood lining (the disguise colour) |
| Shaman | hide cloak and feather tips |
| Buildings | dyed hide banner on the roof and a band around the wall; from the bare frame on, the banner on its pole |
| Vehicles | canoe bow band; balloon panels |
| Reincarnation site | a band on each boulder |

Wildmen, the vault, the totems and the obelisk carry none.

## Readability
Strong shapes and bright light read well at 34 px. The risk is noise: painted patterns everywhere can drown the tribe
colour and the people; the four-pigment rule and big simple patterns (no fine detail) are what keep it readable, and
the tribe recolour test checks it first.

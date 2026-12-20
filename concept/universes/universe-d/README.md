# Universe D — Windloom

**Status:** exploration. Not selected, not rejected. Added on 2026-12-19 by the owner's decision (a retro late-90s
look), after A, B and C. Prompts: [prompts/](prompts/). Outputs: [generated/](generated/), images in the [gallery](generated/images/README.md). Board: [board/](board/README.md).

## 1. Manifesto
A high plateau where **the wind never stops**. The grass lies combed in one direction, the trees grow bent with flat
fan crowns, and the pale limestone is carved into pillars and arches pierced with holes that whistle. Its people are
**wind-weavers**: they weave everything from reed and cloth, tie every house down with ropes to stone pegs, crown it
with a cloth **wind rotor** spinning on a vertical post, and wear long **streamers** that fly downwind. Their world
moves all the time, so stillness means danger: when a spell is cast, **the wind drops** and every streamer hangs.

It is drawn like a **late-1990s real-time 3D strategy game**: low-polygon faceted models, small textures with
visible chunky pixels, a 256-colour palette with light dithering, blob shadows, hard edges. That is an era's
technique, not any one game: nothing is taken from a particular game's art (see "Clean room" below).

## 2. Mood and atmosphere
Bright, breezy, clean air under a big pale sky, a little distance fog. Restless and alive, never grim: everything
flutters, spins and leans. Degree of stylisation: **high** — the faceting and pixel textures are the style, and
shapes are simple enough to model with a few hundred polygons.

## 3. Palette

| Name | HEX | Role |
|---|---|---|
| Comb Grass | `#8FA65A` | grass, lowland |
| Deep Sward | `#5E7A44` | deeper grass, groves |
| Vanewood Bark | `#6B4A2F` | trees, posts, timber frames |
| Hoodoo Bone | `#D9CFB8` | limestone pillars, cliffs, high ground |
| Hoodoo Shadow | `#9C8F7A` | limestone in shade, summits |
| Umber Soil | `#7A5A3E` | shore soil, paths |
| Lake Indigo | `#2B3F66` | deep water |
| Wind Foam | `#CFD9D6` | streaked foam on water, distance fog |
| Reed Ochre | `#C2A66A` | reed weave, undyed sailcloth, clothing |
| Dusk Rust | `#A8553A` | cliff bands, death totem |
| Sprite Cyan | `#3CEBEB` | magic primary (spells only) |
| Flare White | `#FFFFFF` | magic cores (spells only) |

Never magenta (the tribe key). Grass is a sage yellow-green, well below the green tribe's saturation; lake indigo is
dark and grey next to the blue tribe; reed ochre is dull next to the yellow tribe; dusk rust appears only in thin
bands. Cyan and pure white are kept for spells.

## 4. Terrain direction
- **Height ramp** (shore to peak): lake indigo `#2B3F66` → foam-streaked shallows `#4F6A7A` → umber soil `#7A5A3E`
  → comb grass `#8FA65A` → deep sward `#5E7A44` → reed ochre patches `#C2A66A` → hoodoo bone `#D9CFB8` → hoodoo
  shadow `#9C8F7A`.
- **Brightness**: flat-shaded facets, a few clear steps of light per slope, ordered dithering between steps
  (the engine's height x brightness lookup, read through a small palette).
- **Detail noise**: long streaks all running one way, like grass combed by the wind: the map has a wind direction.
- **Cliffs** (slope remap): pale limestone with thin dusk-rust bands and small round wind holes.
- **Water**: lake indigo with wind-streaked foam lines; lakes sit in round sinkholes.
- **Vegetation**: vanewood trees, thin bent trunks with one flat fan-shaped crown, all leaning downwind: a clear
  wood source, cheap in polygons. Tall combed grass tufts.
- **Stamps/patterns**: limestone pillars and arches (hoodoos), sinkhole lakes, reed beds.
- **Biome stretch**: dry plateau (ochre grass, more limestone) and snow (white with indigo shade) keep the wind;
  tropical and volcanic would need new ramps.

## 5. Materials
- **Wood**: bent vanewood poles for every frame; posts and rotor masts; lashed with cord.
- **Reed and cloth**: tightly woven reed basketry for walls and roofs; undyed reed-ochre sailcloth; tribe colour as
  woven bands, rotor sails and streamers.
- **Rope**: twisted fibre guy ropes to stone pegs, at the sides and back of every building (never in front of a door).
- **Stone**: pale limestone pitted with round holes, only for landmarks, pegs and hearths: no stone buildings.
- **Bone**: hollow bone chimes, toggles. **Metal**: none.
- **Texture rule**: textures are small (64 or 128 px) with visible pixels, read through the palette; no normal maps.

## 6. Characters
- **Proportions**: about 4.5 heads, chunky, big hands, simple blocky faces; a few hundred polygons each. Every
  figure wears **long cloth streamers** (flat quads) that fly downwind and carry the tribe colour.
- **Brave**: cord-bound reed-ochre tunic, blue shoulder wrap with two long streamers, a woven reed cap with a short
  brim, wrapped shins, empty hands (a stone axe when cutting).
- **Warrior**: the broadest figure; layered reed-mat armour bound with cord, a big round shield built like a wind
  rotor with blue sail segments, a heavy wooden staff-club; no helmet but a tall stiff woven crest tied into his hair (nothing like a knight).
- **Fire Warrior**: lean, chest wrap, blue kilt, long streamers from both **wrists**; **no weapon**: a small chunky
  flame whirls above each open palm, fed by the wind.
- **Preacher**: long blue robe, a deep hood stiffened like a sail, a crown of hollow bone wind chimes, a tall whistle
  staff pierced with holes that sings in the wind.
- **Spy**: crouched, wrapped in sage cloth with grass tufts tied on so it ripples like the combed grass; a blue hood
  lining and short blue tassels; a small stone knife.
- **Shaman**: a young slender woman, long dark hair blown sideways, a **pale carved wooden half-mask** over brow and
  eyes (mouth and chin visible); a fan of upright feathers and small kite-shaped cloth vanes standing above her head
  (the preferred concept's feathers, kept upright); a long blue sail-cloak; a vanewood staff topped with a small
  cloth rotor (it does not glow).

## 7. Buildings
Low round **drums of woven reed** on bent-pole frames, low smooth domed roofs of woven reed (never straw thatch cones), held down by guy ropes to stone pegs at the
sides and back, each crowned with a **cloth wind rotor on a vertical post** whose sails are tribe-coloured (visible
from every side, and turning: an animation, not magic). One door at ground level in the middle of the front wall,
open ground in front. Construction shows the pole frame, then the weave, then the roof, then the rotor and ropes.
- **Hut**: one drum; grows into two and three joined drums on the ground, each with its own rotor.
- **Warrior Training Hut**: an oval woven hall with a low domed roof and a large rotor, padded reed practice posts beside it.
- **Temple**: a tall round woven hall on a ring of bent posts, on the ground (no platform or steps), crowned by a great
  slow rotor of eight sails with streamers from their tips.
- **Fire Warrior Training Hut**: a squat drum of clay-daubed weave with a woven wind scoop turned into the wind, feeding a
  glowing ember pit by the door.
- **Spy Training Hut**: a low drum half hidden in tall grass, its roof shrouded in loose grass thatch.
- **Guard Tower**: a tall tapering stack of woven reed drums, each narrower than the one below, built solid from the
  ground, its door at its foot, braced with ropes, a bone whistle at the top (not a stone turret, no battlements, no crow's nest).
- **Boat Hut**: a low oval woven shed with a domed roof on the lake shore, door and floor on land, a short pole jetty; crescent-shaped boats of
  bundled reeds with a kite-shaped tribe sail on a bent pole.
- **Balloon Hut**: a round workshop on the ground with a timber gantry behind it holding a stitched sailcloth balloon:
  this people's pride.
- **Vault of knowledge** (the pyramid; the Shaman goes in, door in the middle of the front wall at ground level): an
  ancient wind-carved limestone mound pitted with holes, a stone door that slides up, a ring of thin stone fins on top,
  standing while fresh, folded flat when spent.
- **Totems** (prayed around, a clear ring of ground all round), four looks told apart at a glance: shaman's totem = a
  stack of pierced limestone discs slightly out of line that settle into a straight column when completed; stone head =
  a weathered head carved from a limestone pillar, its eyes and mouth round holes the wind blows through (not a
  long-faced island statue), nodding while active; totem pole = stacked small woven drums with long streamers; death
  totem = a black stone fin with dusk-rust bands.
- **Landmarks** ([specifications/landmarks.md](../../../specifications/landmarks.md)):
  - reincarnation site: eight thin wind-shaped stone fins, each with a long tribe streamer on a peg, on an octagon of
    levelled ground; each fin can rise out of the ground;
  - obelisk: a tall limestone needle pierced with a line of holes (scenery until the game gives it a mechanic);
    campfire: a ring of stones with crossed logs and a low woven windbreak.

**Sizes and states** ([specifications/building-states.md](../../../specifications/building-states.md)): three hut
sizes as one home growing by drums; construction stages as pole frame, weave, roof, rotor; the same stages showing
damage (torn weave, snapped poles, slack ropes, a broken rotor, scorch marks), burning at the door with smoke blown
sideways, ashes on the ground when destroyed.

## 8. Magic
The world's constant is motion, so magic is shown first by **stillness**: when a spell starts, the wind drops near it,
streamers hang and rotors stop. Then the effect: **additive glow sprites with hard pixel edges**, white-hot cores,
sprite cyan, **bands of light cycling colour like an old palette animation**, star-shaped flares, square pixel dust.
Terrain spells break the ground into visible faceted plates. When it ends, the wind comes back. Example:
**Earthquake** = a ring of cyan sparks, the ground cracking into faceted plates along cycling bands of light, a hut
tilting with its rotor snapped, then the light gone and the ground left lower in steps of bare limestone.

## 9. UI
Chunky bevelled buttons with a woven-reed texture and pixel grain, a small crisp bitmap font, 16-colour pixel icons,
tribe-coloured cloth tabs with short streamers. Late-90s in technique, our own in every shape.

## 10. Avoid
- Copying any particular game: the retro look is low polygons, pixel textures, dithering and blob shadows, never a
  specific game's characters, buildings, interface or colours. Never attach or describe a screenshot of one.
- European windmills with four arms (the rotors are cloth sails on a vertical post), strings of small flags or prayer
  flags, any real people's dress or sacred designs.
- Anything medieval (v01): stone buildings, battlements, cannons, knights and helmets, plank walls and barns,
  barrels, square sails, plank boats, metal axes. They are a stone-age people: weave, poles, cloth, bone.
- Ropes, pegs or windbreaks in front of doors; ladders, stilts, raised doors.
- Modern rendering creeping in: smooth gradients, soft shadows, bloom, high-resolution textures; or the opposite,
  hand-drawn 2D pixel art or voxels.
- Cyan or glow outside spells; magenta anywhere (tribe key).
- Weapons on the Fire Warrior; a full-face mask on the Shaman.

## Tribe colour

The same designs for all four tribes; only the **tribe element** (garments and accessories) changes colour
([specifications/tribe-colour.md](../../../specifications/tribe-colour.md)). Drawn in flat blue in concepts. The
streamers move, so they are always backed by a fixed garment area: a streamer alone can hide behind a body.

| Who | Tribe element |
|---|---|
| Brave | shoulder wrap and its two streamers |
| Warrior | shield sail segments, sash and streamers |
| Fire Warrior | kilt and wrist streamers |
| Preacher | the whole robe |
| Spy | hood lining and tassels (the disguise colour) |
| Shaman | sail-cloak and the tips of her vanes |
| Buildings | rotor sails and a woven band around the wall; from the bare frame on, a streamer on the rotor post |
| Vehicles | boat sail; balloon panels |
| Reincarnation site | a streamer on a peg by each fin |

Wildmen, the vault, the totems and the obelisk carry none.

## Readability
Strong at small size: low-poly models have few, large shapes, and pixel textures already sit at the scale of a
34 px sprite, so little is lost when baking. The rotors make every building readable as "ours or theirs" from any
angle. Risks: streamers are thin and may vanish at 34 px (hence the fixed garment area); the retro look can read as
cheap instead of deliberate if the palette and faceting are not consistent; and a busy, always-moving village could
compete with spells, which is why magic stops the wind.

## Clean room
The original game is itself a late-90s 3D game, so this direction carries the highest risk of drifting toward it.
Rules on top of the repository's: describe only techniques (polygons, texture size, palette, dithering) and our own
invented content; never name or describe the original or any other game in a prompt; never attach anything but our
own approved images; judge the results on our criteria only ([specifications/visual-evaluation.md](../../../specifications/visual-evaluation.md)).

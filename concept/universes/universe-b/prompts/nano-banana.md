# Universe B — Mistwood: Nano Banana prompts

2D prompts for Nano Banana (Google AI Studio). Rules, naming, sizes and the sidecar every output needs:
[specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md). The direction these
prompts serve: [../README.md](../README.md).

**How to send a prompt:** style preamble + the entry's prompt + negative list, in that order, as one message.
Pass the listed references (selected outputs from `../generated/images/`) as images in the same message.
Suggested order: palette card, then the Shaman and Brave turnarounds (they become references for the others),
then the rest, then the master board.

## Style preamble

```
Original concept art for an original tribal god game. Painterly semi-realistic surfaces with elongated stylised proportions and crisp angular shapes, overcast soft morning light, light mist, cool muted earthy colours. Palette: moss, fern, lichen sage, slate grey, wet basalt, cedar rust, birch bark white, antler bone, fjord teal, deep fjord blue; frost white and pale cyan with ink-dark smoke only for magic. Invented culture of tall lean highland forest people who build steep timber lodges.
```

## Negative list

```
Avoid: horned or antlered helmets on warriors, dragon-headed longships, runes, chain mail or any metal, Pacific Northwest formline art or totem poles, Celtic knotwork, real-world sacred designs, glowing runes or crystals, lit-up buildings, grimdark, mist hiding the subject, photorealism, logos, text, watermarks, any existing game's characters or style, weapons in the fire warrior's hands, a full-face mask on the shaman, gold coins, food stores, stone blocks as resources.
```

## Board

### `b.board.master`
- **Shows:** the master concept board: the whole direction on one page
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.palette.card`, `b.unit.lineup`, building and spell images, if any
- **Prompt:**

  ```
  A single art-direction presentation board for an original real-time god game, laid out in clean panels on a dark slate background. Panels: (1) a wide environment view of the terrain from a high strategy-game camera; (2) a lineup of six tribal characters full body, front view, same scale: worker, warrior, fire warrior conjuring fireballs in bare hands, preacher, spy, young female shaman with a half-mask and feathers; (3) three to four village buildings; (4) one spell effect; (5) a colour palette strip of twelve swatches and three material samples. Small clean labels. Spell shown: a thin branching white-cyan lightning strike with ink-dark smoke and a frost ring.
  ```

- **Check:** all four required parts present; same style across panels; Fire Warrior unarmed; Shaman's mask partial; no gold/food/stone stockpiles.

## Palette, materials, terrain, environment

### `b.palette.card`
- **Shows:** the 12 named colours as painted swatches with small material hints
- **Aspect / size:** 1:1, 1024 px or more
- **References:** none
- **Prompt:**

  ```
  A colour palette card: twelve large rounded swatches in a 4 x 3 grid, each painted in the style, in these colours: moss #5E7F4A, fern #7FA05A, lichen sage #A9B88F, slate #4E5A63, wet basalt #2C3236, cedar rust #A0522D, birch bark #E4DED0, antler bone #CFC2A3, fjord teal #2F6A6E, deep fjord #1C3E4A, spirit frost #DDF6FF, wisp cyan #7FE3F0. Plain background, no text other than tiny hex labels.
  ```

- **Check:** colours close to the README's HEX values (sample them).

### `b.material.card`
- **Shows:** wood, building walls/roofs, cloth, and the universe's special materials
- **Aspect / size:** 4:3, 1024 px or more
- **References:** selected `b.palette.card`
- **Prompt:**

  ```
  A material sample sheet of six square tiles, evenly lit, seen flat: split cedar planks with carved spiral grooves; bark shingles with moss; slate slabs and a basalt column; grey felt with a flat-blue felt band; bark-fibre weave with hide straps; antler and bone beads.
  ```

- **Check:** materials match section 5 of the README; no metal unless listed.

### `b.terrain.bands`
- **Shows:** the terrain height ramp, cliffs and water as the engine needs them
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.palette.card`
- **Prompt:**

  ```
  A top-down terrain study, straight down from above, flat even light: a smooth slope from deep sea through shallows and shore up to the highest ground, showing in order: deep fjord blue water, teal shallows with crisp white foam lines, a dark pebble shore, sedge, fern green, moss, dark conifer floor, pale lichen heath, grey slate scree, frost-dusted rock at the top; cliffs as vertical wet basalt columns with moss on top; elongated streaks of runoff along the slopes. A steep cliff cut across the slope shows the cliff colouring. No buildings, no people.
  ```

- **Check:** bands blend without mud; calm detail; usable as a reference for the height x brightness ramp.

### `b.env.overview`
- **Shows:** the world from the game camera, with a small village and people
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.terrain.bands`, `b.palette.card`
- **Prompt:**

  ```
  A wide landscape seen from a high strategy-game camera, about 50 degrees down: a misty highland of deep sea inlets, tall spire conifers, giant ferns and mossy boulders, basalt cliffs dropping into dark teal water, light mist in the far valleys. A small village of round huts, tiny people walking, a few trees being cut, logs piled. Terrain colourful and lush, calm detail so the people stand out.
  ```

- **Check:** people and buildings readable at this distance; terrain lush; no resources other than wood.

## Characters

One turnaround per kind: front, side, back (and 3/4), full body, A-pose, same scale, plain light-grey background, even light, no shadow. Tribe-coloured parts in **flat saturated blue** (they are recoloured later). The first selected Brave and Shaman sheets are references for every other kind.

### `b.unit.brave.turnaround`
- **Shows:** the Brave: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `b.palette.card`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the brave: a tall lean male worker, about seven and a half heads tall, a belted bark-fibre tunic, a flat-blue felt shoulder cape, wrapped shins, a long braid, empty hands, light birch-coloured accents. Plain light-grey background, even flat lighting.
  ```

- **Check:** still readable when tiny despite the lean body (cape and braid help).

### `b.unit.warrior.turnaround`
- **Shows:** the Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `b.unit.brave.turnaround`, `b.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the warrior: the bulkiest figure of a lean people: layered slatted-wood and bone lamellar armour over felt, a flat-blue felt sash, a tall wooden plank shield, a heavy wooden maul, a carved wooden helmet with a forward-curving crest, no horns or antlers. Plain light-grey background, even flat lighting.
  ```

- **Check:** the bulkiest silhouette; no horns or antlers; no metal.

### `b.unit.firewarrior.turnaround`
- **Shows:** the Fire Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `b.unit.brave.turnaround`, `b.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the fire warrior: a lean sleeveless fighter with hide straps across the chest, a flat-blue felt kilt, fingertips blackened with soot. No weapon of any kind: a white-hot fire with a rust-orange edge forms between his open hands. Plain light-grey background, even flat lighting.
  ```

- **Check:** no weapon at all; fire only between open hands; the only warm light.

### `b.unit.preacher.turnaround`
- **Shows:** the Preacher: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `b.unit.brave.turnaround`, `b.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the preacher: a tall solemn figure in a long grey felt robe to the ground with a flat-blue felt mantle, strings of bone beads, a tall crown of antler tines, a carved wooden speaking horn held to the mouth. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `b.unit.spy.turnaround`
- **Shows:** the Spy: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `b.unit.brave.turnaround`, `b.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the spy: a stooped figure in a slate-grey cloak with a moss-fringed hood that blends with the forest, face in shadow, a thin flat-blue lining at the hem, a small bone knife. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `b.unit.shaman.turnaround`
- **Shows:** the Shaman: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** `references/existing-concepts/shaman-preferred.png` (when present)
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the shaman: a young woman, tall and graceful, long braided hair; a birch-bark half-mask over brow and eyes with frost-white painted lines, leaving the mouth and chin visible; a high crest of long dark and white feathers with flat-blue tips; a fringed flat-blue felt cloak over a grey dress; a twisted driftwood staff with a hanging clear crystal that does not glow. The most distinctive figure of the tribe. Plain light-grey background, even flat lighting.
  ```

- **Check:** half-mask (mouth and chin visible), feather crest dominates, young and feminine; not a full-face mask.

### `b.unit.lineup`
- **Shows:** the six kinds side by side, then tiny, for the silhouette test
- **Aspect / size:** 16:9, largest offered
- **References:** the six selected turnarounds
- **Prompt:**

  ```
  Six characters standing side by side in front view at the same scale, in this order: worker, warrior, fire warrior, preacher, spy, shaman, matching the reference sheets exactly. Below them, the same six repeated very small (as seen in a strategy game, about 34 pixels tall) and again as solid black silhouettes. Plain light background.
  ```

- **Check:** each kind nameable from the small black silhouettes (visual-evaluation test 1).

## Buildings and landmarks

One sheet per building: front, three-quarter and top views, plus its three construction stages (timber frame, half built, complete) in a row. Tribe-coloured parts in flat blue. Plain light background.

### `b.building.hut`
- **Shows:** the Hut (small, medium, large): shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal hut (small, medium, large) in a village: a steep A-frame lodge of split cedar planks on a slate plinth, a bark-shingle roof with moss, a smoke hole, carved gable posts with a painted flat-blue gable board; the medium and large versions are longer, with two and three bays. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `b.building.warrior`
- **Shows:** the Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`, `b.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal warrior training hut in a village: a long timber hall with carved posts and a fenced yard of practice stakes, a flat-blue felt banner. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `b.building.temple`
- **Shows:** the Temple: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`, `b.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal temple in a village: a tall timber hall with three stepped bark-shingle roofs on carved posts, slate steps, blue gable boards. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `b.building.firewarrior`
- **Shows:** the Fire Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`, `b.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal fire warrior training hut in a village: a slate-walled hall built around a central fire pit, a tall stone chimney, a blue gable board. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `b.building.spy`
- **Shows:** the Spy Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`, `b.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal spy training hut in a village: a low turf-roofed earth lodge half hidden by giant ferns, a narrow dark entrance. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `b.building.tower`
- **Shows:** the Guard Tower: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`, `b.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal guard tower in a village: a tall slender log lookout on four splayed legs, a ladder, a small shingle roof, a horn at the top. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `b.building.boat`
- **Shows:** the Boat Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`, `b.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal boat hut in a village: a long plank boat shed at the shore with a log slipway into dark water. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `b.building.balloon`
- **Shows:** the Balloon Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`, `b.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal balloon hut in a village: a tall pole frame with a stitched hide balloon envelope held down by ropes. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `b.building.hut.sizes`
- **Shows:** the three hut sizes (small, medium, large) as one home growing; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.building.hut`
- **Prompt:**

  ```
  Three versions of the same family home side by side, small, medium and large, three-quarter view from a high strategy-game camera, same style as the reference: steep A-frame plank lodges. The medium one adds a room or a second roof to the small one, the large one adds a third and a small yard with a log pile; same materials, same flat-blue band. The three sizes must be told apart at a glance from far away. Plain light background.
  ```

- **Check:** sizes obvious at small scale; growth reads as the same home, not three different buildings.

### `b.building.states`
- **Shows:** one building through every state of the wood mechanic; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.building.warrior`
- **Prompt:**

  ```
  A state sheet of one training hut from the reference, three-quarter view from a high strategy-game camera, in two rows. Top row, being built, left to right: a marked outline of pegs and cords on flattened ground with a small pile of logs by the door; bare frame of posts and beams; frame with walls started; walls closed and half the roof; almost finished; complete with its flat-blue band. Construction order: squared post-and-beam frame, then planks, then bark shingles. Bottom row, the same building: damaged back to the half-built stage, with split planks, missing shingles, scorch marks and a puff of dark smoke; burning, with a fire at the door and smoke over the roof; destroyed, only a dark charred patch of ashes on the ground. Plain light background.
  ```

- **Check:** the damaged stage is the same shape as the matching construction stage but clearly hurt; parts are added in a clear order.

### `b.landmark.site`
- **Shows:** the reincarnation site, the tribe's home where the Shaman is reborn; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`
- **Prompt:**

  ```
  A sacred tribal home site seen from a high strategy-game camera: eight tall slate standing slabs, each with a flat-blue painted band, on levelled moss, standing on an octagon around an empty levelled centre, all facing the centre, the young masked shaman standing in the middle. Beside it, three small frames of one stone rising out of the ground with a burst of dust and rock at the ground line. Plain light background around the scene.
  ```

- **Check:** 8 stones, empty centre, tribe colour strong; reads as "home" from far away.

### `b.landmark.totems`
- **Shows:** the four totem looks and their states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`
- **Prompt:**

  ```
  A sheet of four prayer landmarks of the same tribal world, three-quarter view, plain light background, top row side by side: (1) a stack of rough slate slabs, slightly out of line, that settle into a straight column when completed; (2) a moss-covered basalt face on a slab base, its head nodding while active; (3) a tall post of stacked antlers and bone rings with one swinging antler; (4) a bleached driftwood post with ink-black bands. Bottom row, the stone head in four states: half risen out of the ground with rock dust bursting around it; standing, with a ring of small tribespeople kneeling around it in prayer; the gift given, a burst of magic light above it; sinking into the ground with dust.
  ```

- **Check:** the four looks distinct at small size; a clear ring of ground for the people praying; looks fine half buried.

### `b.landmark.vault`
- **Shows:** the vault of knowledge in its four states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`
- **Prompt:**

  ```
  A sheet of one ancient sacred vault in four states, three-quarter view, plain light background: a turf-covered stone mound with a slab door that slides up and a ring of carved timber leaves around its top, open while fresh, closed inward when spent. (1) fresh: door closed, top open, the young masked shaman kneeling in prayer at the door; (2) the door half open; (3) door fully open, the shaman walking in; (4) spent: door closed and the top folded shut, clearly used up.
  ```

- **Check:** fresh and spent clearly different from far away; the door slides; the vault looks older than the village.

### `b.landmark.set`
- **Shows:** every landmark together (site, four totems, vault, obelisk, campfire) for the master board
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.material.card`
- **Prompt:**

  ```
  A sheet of all the ritual landmarks of the same tribal world, three-quarter view, plain light background: the reincarnation site, eight tall slate standing slabs, each with a flat-blue painted band, on levelled moss; the shaman's totem, a stack of rough slate slabs, slightly out of line, that settle into a straight column when completed; the stone head, a moss-covered basalt face on a slab base, its head nodding while active; the totem pole, a tall post of stacked antlers and bone rings with one swinging antler; the death totem, a bleached driftwood post with ink-black bands; the vault of knowledge, a turf-covered stone mound with a slab door that slides up and a ring of carved timber leaves around its top, open while fresh, closed inward when spent; an obelisk, a basalt column carved with spirals; a campfire, a slate ring and a log teepee.
  ```

- **Check:** older and stranger than the village, but same materials and shape language.

## Magic

### `b.spell.lightning`
- **Shows:** one spell as keyframes: Lightning
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.env.overview`
- **Prompt:**

  ```
  Four keyframes left to right of a magic spell effect seen from a high strategy-game camera over the terrain of the references: (1) an ink-dark cloud gathers above a point, (2) a thin branching white-cyan bolt strikes the ground, (3) frost-white crystalline sparks fly and a ring of rime spreads on the moss, (4) ink-dark smoke drifts away and a frosted scar remains. Cold light briefly lifts the colours around the strike.
  ```

- **Check:** the loudest thing in the image; readable at distance; nothing else glows.

### `b.spell.sheet`
- **Shows:** small thumbnails of several spells in the same language
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.spell.lightning`
- **Prompt:**

  ```
  A sheet of eight small magic effect thumbnails on dark neutral tiles, same visual language as the reference: lightning strike, insect swarm, whirlwind, firestorm, swamp, land bridge rising, earthquake crack, conversion of a person. Frost white and pale cyan, thin sharp branching lines and wisps, crystalline sparks, ink-dark smoke.
  ```

- **Check:** each spell distinct from the others by shape, not only colour.

## UI

### `b.ui.panel`
- **Shows:** the game side panel and a few spell icons
- **Aspect / size:** 16:9, largest offered
- **References:** selected `b.palette.card`, `b.spell.sheet`
- **Prompt:**

  ```
  A strategy-game interface mock-up: a vertical side panel with a small round map, a grid of spell icons, a row of building icons, a mana bar, follower counts by kind, over a blurred game view. Dark carved wood panels with birch inlay lines, thin antler-bone frames, spell icons as white line engravings on slate discs, flat-blue felt tabs, slim heavy-weight lettering in birch white.
  ```

- **Check:** icons readable at 32-48 px; tribe colour on tabs only; text legible.

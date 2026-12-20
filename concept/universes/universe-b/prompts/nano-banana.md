# Universe B — Mistwood: Nano Banana prompts

2D prompts for Nano Banana (Google AI Studio). The direction these prompts serve: [../README.md](../README.md). Rules,
naming, sizes, sidecars and the order of work: [specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md)
"Order of work" and "References and attachments".

**Work in the steps below, in order.** Approve each step's outputs (sidecar `status: selected`) before the next: later
prompts build on them. Magic comes last; the master board is assembled from approved images, never generated in one
shot.

**How to send a prompt:** style preamble + the entry's prompt + negative list, as one message.
**Attach** only what the entry's *Attach* line says:
- *none*: a new image from text alone. "Builds on" lists the approved images it must match: their look is carried by
  the preamble, the palette and the descriptions, not by attaching them (an attached image gets edited, not imitated).
- *edit*: attach that one image and ask for one change at a time.
- *combine*: attach the approved images and keep the prompt's opening "A new image, not an edit, combining...".
If a new image drifts in style, retry with one approved image attached and start with "A new image, not an edit, in
the same style as the attached:".

## Style preamble

```
Original concept art for an original tribal god game: a 3D render of stylised game models with painterly textures, like a high-quality real-time strategy game seen from above. Elongated stylised proportions and crisp angular shapes, overcast soft morning light, a light mist only in the far distance, cool muted earthy colours. Not a 2D drawing or illustration, no outlines, not photorealistic. Palette: moss, fern, lichen sage, slate grey, wet basalt, cedar rust, birch bark white, antler bone, fjord teal, deep fjord blue; frost white and pale cyan with ink-dark smoke are reserved for spells: do not use them anywhere else. Invented culture of tall lean highland forest people who build steep timber lodges. No magic, spell effects or magical light unless the prompt asks for a spell.
```

## Negative list

```
Avoid: 2D illustration, drawn outlines, flat painting, metal axes or blades, temples on platforms or steps, walls or fences around doors, feather war bonnets, cyan or frost-white clothing, ladders, raised doors, buildings on stilts or legs, horned or antlered helmets on warriors, dragon-headed longships, runes, chain mail or any metal, Pacific Northwest formline art or totem poles, Celtic knotwork, real-world sacred designs, glowing runes or crystals, lit-up buildings, grimdark, mist hiding the subject, photorealism, logos, text, watermarks, any existing game's characters or style, weapons in the fire warrior's hands, a full-face mask on the shaman, gold coins, food stores, stone blocks as resources.
```

## Step 1 — Palette and materials

Fixes the colours every later image follows, including the colours reserved for magic.

### `b.palette.card`
- **Shows:** the 12 named colours as painted swatches with small material hints
- **Aspect / size:** 1:1, 1024 px or more
- **Builds on:** none
- **Attach:** none
- **Prompt:**

  ```
  A colour palette card: twelve large rounded swatches in a 4 x 3 grid, each painted in the style, in these colours: moss #5E7F4A, fern #7FA05A, lichen sage #A9B88F, slate #4E5A63, wet basalt #2C3236, cedar rust #A0522D, birch bark #E4DED0, antler bone #CFC2A3, fjord teal #2F6A6E, deep fjord #1C3E4A, spirit frost #DDF6FF, wisp cyan #7FE3F0. Plain background, no text other than tiny hex labels.
  ```

- **Check:** colours close to the README's HEX values (sample them).

### `b.material.card`
- **Shows:** wood, building walls/roofs, cloth, and the universe's special materials
- **Aspect / size:** 4:3, 1024 px or more
- **Builds on:** approved `b.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A material sample sheet of six square tiles, evenly lit, seen flat: split cedar planks with carved spiral grooves; bark shingles with moss; slate slabs and a basalt column; grey felt with a flat-blue felt band; bark-fibre weave with hide straps; antler and bone beads.
  ```

- **Check:** materials match section 5 of the README; no metal unless listed.

## Step 2 — Terrain

Most of the screen is terrain: it is the background every later step is judged against.

### `b.terrain.bands`
- **Shows:** the terrain height ramp, cliffs and water as the engine needs them
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A top-down terrain study, straight down from above, flat even light: a smooth slope from deep sea through shallows and shore up to the highest ground, showing in order: deep fjord blue water, teal shallows with crisp white foam lines, a dark pebble shore, sedge, fern green, moss, dark conifer floor, pale lichen heath, grey slate scree, frost-dusted rock at the top; cliffs as vertical wet basalt columns with moss on top; elongated streaks of runoff along the slopes. A steep cliff cut across the slope shows the cliff colouring. No buildings, no people.
  ```

- **Check:** bands blend without mud; calm detail; usable as a reference for the height x brightness ramp.

### `b.env.empty`
- **Shows:** the terrain alone from the game camera: the background everything else is judged against
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.terrain.bands`, `b.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A wide empty landscape seen from a high strategy-game camera, about 50 degrees down: a misty highland of deep sea inlets, tall spire conifers, giant ferns and mossy boulders, basalt cliffs dropping into dark teal water, light mist in the far valleys. No buildings, no people, only terrain, water and trees. Terrain colourful and lush, calm low-contrast detail, so that small figures and huts would stand out on it.
  ```

- **Check:** calm enough to be a background; bands and cliffs match the terrain study; lush.

## Step 3 — Buildings and landmarks

The hut in its three sizes first, then the other buildings (the totems and the vault included), the construction and damage states, the landmarks. One building per image, plain light background. Its tribe element (see the universe README "Tribe colour") in flat saturated blue, visible from every side.

### `b.building.hut`
- **Shows:** the Hut (small, medium, large): shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal hut (small, medium, large) in a village: a steep A-frame lodge of split cedar planks on a slate plinth, a bark-shingle roof with moss, a smoke hole, carved gable posts with a painted flat-blue gable board; the medium and large versions are longer, with two and three bays. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `b.building.hut.sizes`
- **Shows:** the three hut sizes (small, medium, large) as one home growing; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Three versions of the same family home side by side, small, medium and large, three-quarter view from a high strategy-game camera, same style as the reference: steep A-frame plank lodges. The medium one adds a room or a second roof to the small one, the large one adds a third and a small yard with a log pile; same materials, same flat-blue band, each with one door at ground level in the middle of its front wall. The three sizes must be told apart at a glance from far away. Plain light background.
  ```

- **Check:** sizes obvious at small scale; growth reads as the same home, not three different buildings.

### `b.building.warrior`
- **Shows:** the Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`, `b.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal warrior training hut in a village: a long timber hall with carved posts and a fenced yard of practice stakes, a flat-blue felt banner. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `b.building.temple`
- **Shows:** the Temple: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`, `b.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal temple in a village: a tall timber hall with three stepped bark-shingle roofs on carved posts, on a slate plinth flush with the ground, no steps, blue gable boards. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `b.building.firewarrior`
- **Shows:** the Fire Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`, `b.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal fire warrior training hut in a village: a slate-walled hall built around a central fire pit, a tall stone chimney, a blue gable board. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `b.building.spy`
- **Shows:** the Spy Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`, `b.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal spy training hut in a village: a low turf-roofed earth lodge half hidden by giant ferns, a narrow dark entrance. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `b.building.tower`
- **Shows:** the Guard Tower: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`, `b.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal guard tower in a village: a tall square plank tower built solid on a slate plinth, a door at its foot, a small shingle roof and a horn at the top. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `b.building.boat`
- **Shows:** the Boat Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`, `b.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal boat hut in a village: a long plank boat shed at the shore with a log slipway into dark water. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `b.building.balloon`
- **Shows:** the Balloon Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`, `b.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal balloon hut in a village: a round timber workshop with no roof, open to the sky, a stitched hide balloon envelope being made inside it, ready to rise out through the open top. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `b.building.totems`
- **Shows:** the four totem looks and their states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of four prayer landmarks of the same tribal world, three-quarter view, plain light background, top row side by side: (1) a stack of rough slate slabs, slightly out of line, that settle into a straight column when completed; (2) a moss-covered basalt face on a slab base, its head nodding while active; (3) a tall post of stacked antlers and bone rings with one swinging antler; (4) a bleached driftwood post with ink-black bands. Bottom row, the stone head in four states (no spell effects): half risen out of the ground with rock dust bursting around it; standing, with a ring of small tribespeople kneeling around it in prayer; the gift given, the people standing up and the head still; sinking into the ground with dust.
  ```

- **Check:** the four looks distinct at small size; a clear ring of ground for the people praying; looks fine half buried.


### `b.building.vault`
- **Shows:** the vault of knowledge in its four states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of one ancient sacred vault in four states, three-quarter view, plain light background, its one door at ground level in the middle of the front wall with open ground in front: a turf-covered stone mound with a slab door that slides up and a ring of carved timber leaves around its top, open while fresh, closed inward when spent. (1) fresh: door closed, top open, the young masked shaman kneeling in prayer at the door; (2) the door half open; (3) door fully open, the shaman walking in; (4) spent: door closed and the top folded shut, clearly used up.
  ```

- **Check:** fresh and spent clearly different from far away; the door slides, centred on the front at ground level; the vault looks older than the village.


### `b.building.states`
- **Shows:** one building through every state of the wood mechanic; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.building.warrior`
- **Attach:** none
- **Prompt:**

  ```
  A state sheet of one training hut from the reference, three-quarter view from a high strategy-game camera, in two rows. Top row, being built, left to right: a marked outline of pegs and cords on flattened ground with a small pile of logs by the door; bare frame of posts and beams; frame with walls started; walls closed and half the roof; almost finished; complete with its flat-blue band. Construction order: squared post-and-beam frame, then planks, then bark shingles. Bottom row, the same building: damaged back to the half-built stage, with split planks, missing shingles, scorch marks and a puff of dark smoke; burning, with a fire at the door and smoke over the roof; destroyed, only a dark charred patch of ashes on the ground. Plain light background.
  ```

- **Check:** the damaged stage is the same shape as the matching construction stage but clearly hurt; parts are added in a clear order.

### `b.building.attack`
- **Shows:** a hut attacked and destroyed from inside; see [building-states.md](../../../../specifications/building-states.md) section 4
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.building.hut`, `b.unit.warrior.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  A sequence of four separate panels side by side, each with a thin border, the same high strategy-game camera on the same small hut with one door at ground level and open ground in front of it: (1) a tall warrior with a wooden maul of the red tribe hacks at the door while three blue villagers rush out of the door to fight him on the ground in front of it; (2) the warrior alone inside, the hut shaking and squashed sideways as if punched from within, dust bursting from the walls; (3) parts of the planks and shingles gone, the warrior clearly visible inside standing on the ground, hacking; (4) the hut gone, a dark charred patch of ashes on the ground where it stood, the warrior standing on it.
  ```

- **Check:** door at ground level with open ground in front; the attacker visible inside once walls are gone; no ladder, no stilts; ashes left.

### `b.landmark.site`
- **Shows:** the reincarnation site, the tribe's home where the Shaman is reborn; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sacred tribal home site seen from a high strategy-game camera: eight tall slate standing slabs, each with a flat-blue painted band, on levelled moss, standing on an octagon around an empty levelled centre, all facing the centre, the young masked shaman standing in the middle. Beside it, three small frames of one stone rising out of the ground with a burst of dust and rock at the ground line. Plain light background around the scene.
  ```

- **Check:** 8 stones, empty centre, tribe colour strong; reads as "home" from far away.

### `b.landmark.set`
- **Shows:** every landmark together (site, four totems, vault, obelisk, campfire) for the master board
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of all the ritual landmarks of the same tribal world, three-quarter view, plain light background: the reincarnation site, eight tall slate standing slabs, each with a flat-blue painted band, on levelled moss; the shaman's totem, a stack of rough slate slabs, slightly out of line, that settle into a straight column when completed; the stone head, a moss-covered basalt face on a slab base, its head nodding while active; the totem pole, a tall post of stacked antlers and bone rings with one swinging antler; the death totem, a bleached driftwood post with ink-black bands; the vault of knowledge, a turf-covered stone mound with a slab door that slides up and a ring of carved timber leaves around its top, open while fresh, closed inward when spent; an obelisk, a basalt column carved with spirals; a campfire, a slate ring and a log teepee.
  ```

- **Check:** older and stranger than the village, but same materials and shape language.

## Step 4 — Units

One turnaround per kind: front, side, back (and 3/4), full body, A-pose, same scale, plain light-grey background, even light, no shadow. Tribe-coloured parts in **flat saturated blue** (recoloured later). Brave and Shaman first; their approved sheets fix the proportions the other four follow.

### `b.unit.brave.turnaround`
- **Shows:** the Brave: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `b.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the brave: a tall lean male worker, about seven and a half heads tall, a belted bark-fibre tunic, a flat-blue felt shoulder cape, wrapped shins, a long braid, empty hands, light birch-coloured accents. Plain light-grey background, even flat lighting.
  ```

- **Check:** still readable when tiny despite the lean body (cape and braid help).

### `b.unit.shaman.turnaround`
- **Shows:** the Shaman: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** `references/existing-concepts/shaman-preferred.png` (when present)
- **Attach:** `references/existing-concepts/shaman-preferred.png` when present (combine: a new turnaround of that character in this universe's style)
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the shaman: a young woman, tall and graceful, long braided hair; a birch-bark half-mask over brow and eyes with frost-white painted lines, leaving the mouth and chin visible; a high crest of long dark and white feathers with flat-blue tips; a fringed flat-blue felt cloak over a grey dress; a twisted driftwood staff with a hanging clear crystal that does not glow. The most distinctive figure of the tribe. Plain light-grey background, even flat lighting.
  ```

- **Check:** half-mask (mouth and chin visible), feather crest dominates, young and feminine; not a full-face mask.

### `b.unit.warrior.turnaround`
- **Shows:** the Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `b.unit.brave.turnaround`, `b.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the warrior: the bulkiest figure of a lean people: layered slatted-wood and bone lamellar armour over felt, a flat-blue felt sash, a tall wooden plank shield, a heavy wooden maul, a carved wooden helmet with a forward-curving crest, no horns or antlers. Plain light-grey background, even flat lighting.
  ```

- **Check:** the bulkiest silhouette; no horns or antlers; no metal.

### `b.unit.firewarrior.turnaround`
- **Shows:** the Fire Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `b.unit.brave.turnaround`, `b.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the fire warrior: a lean sleeveless fighter with hide straps across the chest, a flat-blue felt kilt, fingertips blackened with soot. No weapon of any kind: a white-hot fire with a rust-orange edge forms between his open hands. Plain light-grey background, even flat lighting.
  ```

- **Check:** no weapon at all; fire only between open hands; the only warm light.

### `b.unit.preacher.turnaround`
- **Shows:** the Preacher: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `b.unit.brave.turnaround`, `b.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the preacher: a tall solemn figure in a long grey felt robe to the ground with a flat-blue felt mantle, strings of bone beads, a tall crown of antler tines, a carved wooden speaking horn held to the mouth. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `b.unit.spy.turnaround`
- **Shows:** the Spy: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `b.unit.brave.turnaround`, `b.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the spy: a stooped figure in a slate-grey cloak with a moss-fringed hood that blends with the forest, face in shadow, a flat-blue lining to the hood and the open cloak, a small bone knife. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `b.unit.lineup`
- **Shows:** the six kinds side by side, then tiny, for the silhouette test
- **Aspect / size:** 16:9, largest offered
- **Builds on:** the six selected turnarounds
- **Attach:** the six approved turnarounds (combine)
- **Prompt:**

  ```
  A new image, not an edit: six characters standing side by side in front view at the same scale, in this order: worker, warrior, fire warrior, preacher, spy, shaman, matching the reference sheets exactly. Below them, the same six repeated very small (as seen in a strategy game, about 34 pixels tall) and again as solid black silhouettes. Background: a strip of the approved terrain's main colours, to test them against the ground.
  ```

- **Check:** each kind nameable from the small black silhouettes (visual-evaluation test 1).

### `b.tribes.recolour`
- **Shows:** that the tribe element alone changes between tribes; see [tribe-colour.md](../../../../specifications/tribe-colour.md)
- **Aspect / size:** as the attached image
- **Builds on:** approved `b.unit.brave.turnaround`, `b.unit.shaman.turnaround`, `b.building.hut`
- **Attach:** one of those approved images (edit); run three times per image: red, yellow, green
- **Prompt:**

  ```
  Edit the attached image: change only the flat blue parts to flat saturated red #E62619, keeping their light and shadow. Keep everything else identical: shapes, other colours, background.
  ```
  (then yellow #F2D926, then green #33BF33)

- **Check:** only the tribe element changed; each colour still reads at small size and against the terrain colours; save as `b_tribes_recolour_<subject>_<colour>_v<nn>.png`.

## Step 5 — Mixed scene

Terrain, village and people together from the game camera, no magic: the coherence check.

### `b.env.overview`
- **Shows:** the mixed scene: approved terrain, village and people together from the game camera (the coherence check)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.env.empty`, `b.building.hut.sizes`, `b.building.warrior`, `b.unit.lineup`
- **Attach:** those approved images (combine)
- **Prompt:**

  ```
  A new image, not an edit, combining the attached approved landscape, buildings and characters: a wide landscape seen from a high strategy-game camera, about 50 degrees down: a misty highland of deep sea inlets, tall spire conifers, giant ferns and mossy boulders, basalt cliffs dropping into dark teal water, light mist in the far valleys. A small village of the attached buildings (huts of three sizes, one training hut), the characters of the attached lineup, small and in their tribe colour among villagers, a few trees being cut, logs piled. No spell, no magic. Terrain colourful and lush, calm detail so the people stand out.
  ```

- **Check:** units read against the ground; tribe colour stands out; people small next to huts; no magic; no resources other than wood.

### `b.env.overview.text`
- **Shows:** the whole direction in one image, text only: a quick check, not a replacement for the steps
- **Aspect / size:** 16:9, largest offered
- **Builds on:** Universe A's lessons ([../../universe-a/prompts/lessons.md](../../universe-a/prompts/lessons.md))
- **Attach:** none
- **Prompt:** complete as below (preamble and avoid list included, do not add them again)

  ```
  Original concept art for an original tribal god game: a 3D render of stylised game models with painterly textures, like a high-quality real-time strategy game seen from above. Elongated stylised proportions and crisp angular shapes, overcast soft morning light, a light mist only in the far distance, cool muted earthy colours. Not a 2D drawing or illustration, no outlines, not photorealistic. Palette: moss, fern, lichen sage, slate grey, wet basalt, cedar rust, birch bark white, antler bone, fjord teal, deep fjord blue; frost white and pale cyan with ink-dark smoke are reserved for spells: do not use them anywhere else. Invented culture of tall lean highland forest people who build steep timber lodges. No magic, spell effects or magical light unless the prompt asks for a spell.

  A wide view of a tribal village in a misty highland of deep sea inlets, seen from a high strategy-game camera about 50 degrees down, far enough that people are small next to the lodges. Terrain: dark teal water with crisp white foam lines along the shore, a dark pebble shore, sedge, fern-green slopes, moss and dark conifer floor, tall spire-shaped conifers, giant ferns and mossy boulders, pale lichen heath higher up, vertical wet basalt cliffs with moss on top dropping into the water, light mist only in the far valleys. Calm, muted, low-contrast ground so people and buildings stand out.

  Buildings, all standing directly on the ground, each with exactly one door at ground level in the middle of its front wall and open ground in front of that door, nothing in front of any door, each with painted flat saturated blue gable boards at both ends and a small blue felt banner:
  - three family lodges of three sizes: a small steep A-frame lodge of split cedar planks on a slate plinth flush with the ground, bark-shingle roof with moss, a smoke hole, carved gable posts; a medium one, longer, with two bays; a large one with three bays and a log pile beside it;
  - a warrior training hall: a long timber hall with carved posts and practice stakes beside it, not blocking the door;
  - a temple: a tall timber hall with three stepped bark-shingle roofs on carved posts, on a slate plinth flush with the ground, no platform, no steps;
  - a guard tower: a tall square plank tower built solid on a slate plinth, its door at its foot, a small shingle roof and a horn at the top;
  - a boat hut: a long plank shed standing on the shore, its door and floor on land, a log slipway into the dark water, a plank boat beside it.

  People, small at this distance, tall and lean (about seven and a half heads tall), every one of them wearing their tribe colour as flat saturated blue:
  - braves in belted bark-fibre tunics with a blue felt shoulder cape, wrapped shins, a long braid: two cutting a conifer with stone axes on wooden hafts, one carrying split logs on his shoulder, one walking into a lodge through its door;
  - a warrior, the bulkiest figure, layered slatted-wood and bone lamellar armour over felt, a blue felt sash, a tall wooden plank shield with a blue painted face, a heavy wooden maul, a carved wooden helmet with a forward-curving crest, no horns or antlers;
  - a fire warrior, lean and sleeveless, hide straps across the chest, a blue felt kilt and blue felt wrist bands, fingertips blackened with soot, no weapon of any kind, a small white-hot fire with a rust-orange edge between his open hands;
  - a preacher in a long grey felt robe with a blue felt mantle, strings of bone beads, a tall crown of antler tines with blue ribbons, a carved wooden speaking horn;
  - a spy, stooped, a slate-grey cloak with a moss-fringed hood, face in shadow, the hood and the open cloak lined with blue, a small bone knife;
  - in the foreground, clearly visible and slightly larger than the others, the shaman, a young woman, tall and graceful, long braided hair, a birch-bark half-mask covering only brow and eyes with frost-white painted lines, her mouth and chin clearly visible, a high crest of long dark and white feathers with blue tips standing upright behind her head (not a headband or a bonnet trailing down her back), a fringed blue felt cloak over a grey dress, a twisted driftwood staff with blue ribbons and a hanging clear crystal that does not glow.

  No spell, no magic effect anywhere in the image.

  Avoid: 2D illustration, drawn outlines, flat painting, metal axes or blades, temples on platforms or steps, walls or fences around doors, feather war bonnets, cyan or frost-white clothing, ladders, raised doors, buildings on stilts or legs, horned or antlered helmets on warriors, dragon-headed longships, runes, chain mail or any metal, Pacific Northwest formline art or totem poles, Celtic knotwork, real-world sacred designs, glowing runes or crystals, lit-up buildings, grimdark, mist hiding the subject, photorealism, logos, text, watermarks, any existing game's characters or style, weapons in the fire warrior's hands, a full-face mask on the shaman, gold coins, food stores, stone blocks as resources.
  ```

- **Check:** a 3D render, not a drawing; all seven kinds with blue on the body, not only in hands; the Shaman present
  with mouth and chin visible and an upright crest; every door centred at ground level with nothing in front; temple
  on the ground; stone axes; no ladder or stilts; mist not hiding anyone; no magic beyond the Fire Warrior's fire.

## Step 6 — Magic and UI

Last, against the finished scene: a spell must be the loudest thing on screen.

### `b.spell.lightning`
- **Shows:** the Lightning spell as four separate keyframes
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.env.overview`
- **Attach:** none
- **Prompt:**

  ```
  Four separate panels side by side, each with a thin border, showing four moments of a magic spell effect, each panel the same high strategy-game camera over a small patch of the approved terrain: (1) a small ink-dark cloud gathers above one spot of moss; (2) a thin branching white-cyan bolt strikes the ground; (3) frost-white crystalline sparks fly, a ring of rime spreads on the moss, nearby people thrown down; (4) ink-dark smoke drifts away and a frosted scar remains. The effect is never wider than two lodges.
  ```

- **Check:** four distinct moments, not merged into one; sized against huts and people; the loudest thing; nothing else glows.

### `b.spell.lightning.scene`
- **Shows:** the Lightning spell inside the approved mixed scene
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.env.overview`
- **Attach:** the approved `b.env.overview` (edit)
- **Prompt:**

  ```
  Edit the attached image: add only one magic spell effect, the strike: a thin branching white-cyan bolt hitting the moss beside a lodge out of a small ink-dark cloud, frost sparks and a ring of rime on the ground, two or three people thrown down. Keep everything else in the image identical.
  ```

- **Check:** the spell is the loudest thing in the scene and stays readable at this distance; nothing else changed.

### `b.spell.sheet`
- **Shows:** small thumbnails of several spells in the same language
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.spell.lightning`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of eight small magic effect thumbnails on dark neutral tiles, same visual language as the approved Lightning keyframes: lightning strike, insect swarm, whirlwind, firestorm, swamp, land bridge rising, earthquake crack, conversion of a person. Frost white and pale cyan, thin sharp branching lines and wisps, crystalline sparks, ink-dark smoke.
  ```

- **Check:** each spell distinct from the others by shape, not only colour.

### `b.ui.panel`
- **Shows:** the game side panel and a few spell icons
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `b.palette.card`, `b.spell.sheet`
- **Attach:** none
- **Prompt:**

  ```
  A strategy-game interface mock-up: a vertical side panel with a small round map, a grid of spell icons, a row of building icons, a mana bar, follower counts by kind, over a blurred game view. Dark carved wood panels with birch inlay lines, thin antler-bone frames, spell icons as white line engravings on slate discs, flat-blue felt tabs, slim heavy-weight lettering in birch white.
  ```

- **Check:** icons readable at 32-48 px; tribe colour on tabs only; text legible.

## Step 7 — Master board (assembled, not generated)

Assemble `b_board_master_v<nn>.png` in any layout tool from approved images only, and list each one in its sidecar
(see [../board/README.md](../board/README.md)). It must show: the empty terrain or the mixed scene, Brave, Warrior,
Fire Warrior and Shaman (the lineup), at least three buildings (the three hut sizes count as one), one spell, the
palette and material cards. No new generation at this step: if a piece is missing, go back to its step.

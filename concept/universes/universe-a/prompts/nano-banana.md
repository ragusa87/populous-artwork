# Universe A — Sunfired Clay: Nano Banana prompts

2D prompts for Nano Banana (Google AI Studio). The direction these prompts serve: [../README.md](../README.md). Rules,
naming, sizes, sidecars and the order of work: [specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md)
"Order of work" and "References and attachments".

**Work in the steps below, in order.** Approve each step's outputs (sidecar `status: selected`) before the next: later
prompts build on them. Magic comes last; the master board is assembled from approved images, never generated in one
shot.

**How to send a prompt:** style preamble + the entry's prompt + negative list, as one message. For the units of step 4, use the **unit
preamble** instead: buildings are clay, people are not (owner, 2026-12-31).
**Attach** only what the entry's *Attach* line says:
- *none*: a new image from text alone. "Builds on" lists the approved images it must match: their look is carried by
  the preamble, the palette and the descriptions, not by attaching them (an attached image gets edited, not imitated).
- *edit*: attach that one image and ask for one change at a time.
- *combine*: attach the approved images and keep the prompt's opening "A new image, not an edit, combining...".
If a new image drifts in style, retry with one approved image attached and start with "A new image, not an edit, in
the same style as the attached:".

## Style preamble

```
Original concept art for an original tribal god game: a 3D render of a miniature clay diorama, like a stop-motion set photographed from above. Every building and tree is sculpted from matte modelling clay with visible soft finger-pressed shapes and rounded edges, thick simple volumes. Every person is a high-quality stylised 3D game character, not clay: realistic adult anatomy with slightly simplified shapes, natural skin, real woven cloth with sharp natural folds. Soft warm late-afternoon light with gentle shadows. Not a 2D drawing or illustration, no outlines, no cel shading. Palette: sunbaked ochre, terracotta, thatch straw, kiln umber, valley green, deep meadow green, river jade, deep lagoon blue, bone cream; golden light and turquoise are reserved for spells: do not use them anywhere else. Invented culture of river-valley people who build with clay, reed, thatch and timber. No magic, spell effects or magical light unless the prompt asks for a spell.
```

## Unit preamble

```
Original character concept art for an original tribal god game: a high-quality stylised 3D game character render, like a polished modern fantasy strategy game. Realistic adult anatomy with slightly simplified shapes, crisp clean modelling, natural skin with subtle muscle and bone definition, real woven cloth with sharp natural folds and thin edges. Semi-matte materials, fine hand-painted colour shading. Not clay, not plasticine, not a toy. Not a 2D drawing or illustration, no outlines, no cel shading. Palette: warm brown skin, dark umber hair, natural off-white linen, charcoal, tan and brown hide, flat saturated blue as the only tribe colour. Invented culture of river-valley people. No magic or magical light.

Avoid also: clay, plasticine, claymation, fingerprints, dents, lumpy surfaces, thick doughy edges, plastic toy, vinyl figure, chibi proportions, big head.
```

## Negative list

```
Avoid: 2D illustration, drawn outlines, flat painting, metal axes or blades, ladders, raised doors, buildings on stilts or legs, metal armour or tools, stone castles, ruins, glowing buildings or clothes, neon colours, photorealism, fine noisy texture, real-world ethnic regalia or sacred symbols, logos, text, watermarks, any existing game's characters or style, weapons in the fire warrior's hands, a full-face mask on the shaman, gold coins, food stores, stone blocks as resources.
```

## Step 1 — Palette and materials

Fixes the colours every later image follows, including the colours reserved for magic.

### `a.palette.card`
- **Shows:** the 12 named colours as painted swatches with small material hints
- **Aspect / size:** 1:1, 1024 px or more
- **Builds on:** none
- **Attach:** none
- **Prompt:**

  ```
  A colour palette card: twelve large rounded swatches in a 4 x 3 grid, each painted in the style, in these colours: sunbaked ochre #D9893B, terracotta #B5532E, thatch straw #D8B76A, kiln umber #4A2A18, valley green #6FA543, deep meadow #4F8A3C, river jade #3E9C8E, deep lagoon #1F5E74, bone cream #F2E3C6, magic gold #FFB627, spirit turquoise #3CE0D0, ember rose #E8664A. Plain background, no text other than tiny hex labels.
  ```

- **Check:** colours close to the README's HEX values (sample them).

### `a.material.card`
- **Shows:** wood, building walls/roofs, cloth, and the universe's special materials
- **Aspect / size:** 4:3, 1024 px or more
- **Builds on:** approved `a.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A material sample sheet of six square tiles, evenly lit, seen flat: rounded bark-on timber lashed with reed rope; smooth finger-pressed adobe clay with fine cracks and a painted band; thick layered thatch; coarse woven cloth with a zig-zag band in flat blue; hardened rounded hide plates; sandstone with soft worn edges.
  ```

- **Check:** materials match section 5 of the README; no metal unless listed.

## Step 2 — Terrain

Most of the screen is terrain: it is the background every later step is judged against.

### `a.terrain.bands`
- **Shows:** the terrain height ramp, cliffs and water as the engine needs them
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A top-down terrain study, straight down from above, flat even light: a smooth slope from deep sea through shallows and shore up to the highest ground, showing in order: deep lagoon blue water, jade shallows, a pale sand rim, reed-green, bright valley grass, deep meadow with round trees, red earth, ochre sandstone, pale sandstone at the top; cliffs show horizontal red and ochre strata; soft round mud-like blotches as surface detail. A steep cliff cut across the slope shows the cliff colouring. No buildings, no people.
  ```

- **Check:** bands blend without mud; calm detail; usable as a reference for the height x brightness ramp.

### `a.env.empty`
- **Shows:** the terrain alone from the game camera: the background everything else is judged against
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.terrain.bands`, `a.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A wide empty landscape seen from a high strategy-game camera, about 50 degrees down: a lush river valley with a winding jade river, flat-topped umbrella trees and round trees, red-earth slopes and low ochre sandstone mesas in the distance, warm sun. No buildings, no people, only terrain, water and trees. Terrain colourful and lush, calm low-contrast detail, so that small figures and huts would stand out on it.
  ```

- **Check:** calm enough to be a background; bands and cliffs match the terrain study; lush.

## Step 3 — Buildings and landmarks

The hut in its three sizes first, then the other buildings (the totems and the vault included), the construction and damage states, the landmarks. One building per image, plain light background. Its tribe element (see the universe README "Tribe colour") in flat saturated blue, visible from every side.

### `a.building.hut`
- **Shows:** the Hut (small, medium, large): shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal hut (small, medium, large) in a village: a drum-shaped adobe hut on a timber frame with a thick thatch cone roof and a painted blue band; the medium version adds a second drum joined to the first; the large version is the medium one with a third drum on top as a second floor, on the same ground area. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `a.building.hut.sizes`
- **Shows:** the three hut sizes (small, medium, large) as one home growing; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Three versions of the same family home side by side, small, medium and large, three-quarter view from a high strategy-game camera, same style as the reference: drum-shaped clay huts with thatch cones. The medium one adds a second drum joined to the small one, the large one is the medium one with a third drum on top as a second floor, on the same ground area, no ladder or stairs; same materials, same flat-blue band, each with one door at ground level in the middle of its front wall. The three sizes must be told apart at a glance from far away. Plain light background.
  ```

- **Check:** sizes obvious at small scale; growth reads as the same home, not three different buildings.

### `a.building.warrior`
- **Shows:** the Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`, `a.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal warrior training hut in a village: a long oval adobe hall with a low thatch roof, a row of padded wooden sparring posts in front. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `a.building.temple`
- **Shows:** the Temple: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`, `a.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal temple in a village: a tall round clay hall standing directly on the ground under a high layered thatch roof, a ring of wooden posts holding the eaves, cream dash paintings on the walls, a blue band under the roof; no platform, no steps. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `a.building.firewarrior`
- **Shows:** the Fire Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`, `a.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal fire warrior training hut in a village: a kiln-like clay dome with a short chimney glowing at the top, two brazier posts at the low door, a blue band. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `a.building.spy`
- **Shows:** the Spy Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`, `a.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal spy training hut in a village: a half-sunken clay dome with a reed screen hiding a low door, a few dark cloth hangings. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `a.building.tower`
- **Shows:** the Guard Tower: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`, `a.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal guard tower in a village: a squat tapering clay tower built solid from the ground, a door at its foot, a drum lookout under a small thatch hat at the top. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `a.building.boat`
- **Shows:** the Boat Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`, `a.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal boat hut in a village: an open thatched shed standing on the shore, its door and floor on land, only a short reed jetty on posts running into the water on the side opposite the door, an empty boat cradle inside, no boat. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `a.building.balloon`
- **Shows:** the Balloon Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`, `a.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal balloon hut in a village: a ground-level timber workshop with no roof, open to the sky, a woven balloon envelope being assembled inside it, ready to rise out through the open top. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `a.building.totems`
- **Shows:** the four totem looks and their states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of four prayer landmarks of the same tribal world, three-quarter view, plain light background, top row side by side: (1) a stack of rounded sandstone discs, slightly out of line, that settle into a straight column when completed; (2) a weathered sandstone face on a low plinth, its head nodding while active; (3) a pole of stacked carved round heads with a swinging fringe of clay beads; (4) a blackened kiln-clay pillar with bone-white bands. Bottom row, the stone head in four states (no spell effects): half risen out of the ground with rock dust bursting around it; standing, with a ring of small tribespeople kneeling around it in prayer; the gift given, the people standing up and the head still; sinking into the ground with dust.
  ```

- **Check:** the four looks distinct at small size; a clear ring of ground for the people praying; looks fine half buried.


### `a.building.vault`
- **Shows:** the vault of knowledge in its four states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of one ancient sacred vault in four states, three-quarter view, plain light background, its one door at ground level in the middle of the front wall with open ground in front: a beehive stone dome with a slab door that slides up and a crown of clay petals, open while fresh, folded shut when spent. (1) fresh: door closed, top open, the young masked shaman kneeling in prayer at the door; (2) the door half open; (3) door fully open, the shaman walking in; (4) spent: door closed and the top folded shut, clearly used up.
  ```

- **Check:** fresh and spent clearly different from far away; the door slides, centred on the front at ground level; the vault looks older than the village.


### `a.building.states`
- **Shows:** one building through every state of the wood mechanic; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.building.warrior`
- **Attach:** none
- **Prompt:**

  ```
  A state sheet of one training hut from the reference, three-quarter view from a high strategy-game camera, in two rows. Top row, being built, left to right: a marked outline of pegs and cords on flattened ground with a small pile of logs by the door; bare frame of posts and beams; frame with walls started; walls closed and half the roof; almost finished; complete with its flat-blue band. Construction order: clay walls on a timber and reed-lattice frame, thatch last. Bottom row, the same building: damaged back to the half-built stage, with cracked clay, torn thatch, scorch marks and a puff of dark smoke; burning, with a fire at the door and smoke over the roof; destroyed, only a dark charred patch of ashes on the ground. Plain light background.
  ```

- **Check:** the damaged stage is the same shape as the matching construction stage but clearly hurt; parts are added in a clear order.

### `a.building.attack`
- **Shows:** a hut attacked and destroyed from inside; see [building-states.md](../../../../specifications/building-states.md) section 4
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.building.hut`, `a.unit.warrior.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  A sequence of four separate panels side by side, each with a thin border, the same high strategy-game camera on the same small hut with one door at ground level and open ground in front of it: (1) a broad warrior with a wooden club of the red tribe hacks at the door while three blue villagers rush out of the door to fight him on the ground in front of it; (2) the warrior alone inside, the hut shaking and squashed sideways as if punched from within, dust bursting from the walls; (3) parts of the clay walls and thatch gone, the warrior clearly visible inside standing on the ground, hacking; (4) the hut gone, a dark charred patch of ashes on the ground where it stood, the warrior standing on it.
  ```

- **Check:** door at ground level with open ground in front; the attacker visible inside once walls are gone; no ladder, no stilts; ashes left.

### `a.landmark.site`
- **Shows:** the reincarnation site, the tribe's home where the Shaman is reborn; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sacred tribal home site seen from a high strategy-game camera: eight rounded sandstone standing stones, each with a flat-blue painted band, on flattened red earth, standing on an octagon around an empty levelled centre, all facing the centre, the young masked shaman standing in the middle. Beside it, three small frames of one stone rising out of the ground with a burst of dust and rock at the ground line. Plain light background around the scene.
  ```

- **Check:** 8 stones, empty centre, tribe colour strong; reads as "home" from far away.

### `a.landmark.set`
- **Shows:** every landmark together (site, four totems, vault, obelisk, campfire) for the master board
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of all the ritual landmarks of the same tribal world, three-quarter view, plain light background: the reincarnation site, eight rounded sandstone standing stones, each with a flat-blue painted band, on flattened red earth; the shaman's totem, a stack of rounded sandstone discs, slightly out of line, that settle into a straight column when completed; the stone head, a weathered sandstone face on a low plinth, its head nodding while active; the totem pole, a pole of stacked carved round heads with a swinging fringe of clay beads; the death totem, a blackened kiln-clay pillar with bone-white bands; the vault of knowledge, a beehive stone dome with a slab door that slides up and a crown of clay petals, open while fresh, folded shut when spent; an obelisk, a tall rounded clay-and-stone cone with bands; a campfire, a stone ring with logs.
  ```

- **Check:** older and stranger than the village, but same materials and shape language.

## Step 4 — Units

One turnaround per kind: front, side, back (and 3/4), full body, A-pose, same scale, plain light-grey background, even light, no shadow. Tribe-coloured parts in **flat saturated blue** (recoloured later). Brave and Shaman first; their approved sheets fix the proportions the other four follow.

### `a.unit.brave.turnaround`
- **Shows:** the Brave: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `a.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the brave: a humble, strong male worker with natural adult proportions, about six and a half heads tall, long arms, bare chest, a wrap around the hips in flat blue with a zig-zag hem, hair tied in a topknot, empty hands, barefoot. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `a.unit.shaman.turnaround`
- **Shows:** the Shaman: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** `references/existing-concepts/shaman-preferred.png` (when present)
- **Attach:** `references/existing-concepts/shaman-preferred.png` when present (combine: a new turnaround of that character in this universe's style)
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the shaman: a slender young woman, long dark hair; a turquoise half-mask covering brow, eyes and cheekbones, leaving the mouth and chin visible; a tall fan-shaped crown of feathers in flat blue, cream and ember red; a flat-blue wrap dress with a zig-zag hem; a wooden staff topped with a round turquoise stone. The most distinctive figure of the tribe. Plain light-grey background, even flat lighting.
  ```

- **Check:** half-mask (mouth and chin visible), feathers dominate the silhouette, young and feminine; not a full-face mask.

### `a.unit.warrior.turnaround`
- **Shows:** the Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `a.unit.brave.turnaround`, `a.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the warrior: the broadest, sturdiest fighter: a vest of rounded hardened hide plates in rings, a flat-blue sash across the chest, a round woven cap with a short blue bristle crest, a stout wooden club bound with rope, barefoot. Plain light-grey background, even flat lighting.
  ```

- **Check:** the widest silhouette; club is wooden, no metal.

**Variant for the 3D model** (T-pose, empty hands, muscular; three views to cut apart for Tripo3D; complete, nothing to add):

  ```
  Original character concept art for an original tribal god game: a high-quality stylised 3D game character render, like a polished modern fantasy strategy game. Realistic adult anatomy with slightly simplified shapes, crisp clean modelling, natural skin with subtle muscle and bone definition, real woven cloth with sharp natural folds and thin edges. Semi-matte materials, fine hand-painted colour shading. Not clay, not plasticine, not a toy. Not a 2D drawing or illustration, no outlines, no cel shading. Palette: warm brown skin, dark umber hair, tan and brown hide, bone cream, flat saturated blue as the only tribe colour.

  Character turnaround sheet of one single character, the warrior, the strongest fighter of the tribe. Three full-body views side by side in one row, well spaced so that no arms touch or overlap between views, all at the same scale with the feet on the same line: front, exact left side, back. Exactly the same character, clothes and accessories in every view.

  Proportions, very important: a tall, very muscular adult man, about six and a half heads tall, with a small head, a thick neck, very broad shoulders, a big chest, thick powerful arms with clearly sculpted biceps and forearms, a narrower waist, and strong thighs and calves. His arms are long: with the arms stretched out, the width from fingertip to fingertip equals his height. His legs make up half of his height. Heroic and athletic, not fat, not a dwarf, not chibi.

  Pose, identical in every view: a strict T-pose, standing straight, both arms stretched out horizontally to the sides at shoulder height, elbows straight, palms facing down, fingers straight and slightly apart, legs straight and clearly apart, head level and looking forward. Both hands are completely empty: he holds nothing, and there is no weapon, shield or other object anywhere in the image.

  The warrior:
  - barefoot, with a calm, fierce, determined face, clean-shaven, fully visible;
  - a round, close-fitting woven cap with one short, thick bristle crest in flat saturated blue running from the front to the back;
  - a short sleeveless vest of hardened hide, made of a few large rounded plates set in rings around the chest and back, tight to the body, leaving the shoulders and arms completely bare;
  - one wide flat saturated blue sash across the chest and the back, from the left shoulder to the right hip, tight to the body, with no loose ends;
  - a flat saturated blue cloth wrap around the hips, ending above the knees, with a plain hem and a simple brown hide belt; nothing hangs from the belt;
  - one plain brown hide band around each wrist, tight to the skin.

  The broad shoulders, the blue crest and the blue hip wrap must still be recognisable when the figure is very small. Plain light-grey background, even flat lighting, no cast shadow.

  Avoid: weapons, club, axe, sword, spear, shield, held objects, props, bent arms, lowered arms, A-pose, closed fists, overlapping views, a three-quarter view, short arms, short legs, a big head, childlike or chibi proportions, a fat or stocky body, shoulder pads, sleeves, capes, loose cloth, hanging straps, pouches, a feather headdress, horns, skulls, bones, a mask, a beard, long hair, metal, gold, jewellery, shoes, tattoos, red, yellow, green or turquoise clothing, real-world ethnic regalia or sacred symbols, 2D illustration, drawn outlines, photorealism, fine noisy texture, neon colours, glowing parts, scenery, other characters, different outfits between views, cropped hands, feet or crest, text, labels, logos, watermarks, any existing game's characters or style.
  ```

- **Check:** arms as long as the figure is tall, hands empty, legs apart, blue on sash and hip wrap in all views.
- **Result:** [a_unit_warrior_turnaround_v01](../generated/images/a_unit_warrior_turnaround_v01.md); the owner then removed the helmet with the edit `remove helmet`.

### `a.unit.firewarrior.turnaround`
- **Shows:** the Fire Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `a.unit.brave.turnaround`, `a.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the fire warrior: a lean fighter with bare arms, soot-darkened cloth wraps on the forearms, flared spiky hair, ember-red face paint, a flat-blue wrap and shoulder strap. No weapon of any kind: a ball of golden fire floats above each open palm. Plain light-grey background, even flat lighting.
  ```

- **Check:** no weapon at all; fire only in open hands; distinct from the warrior's width.

**Variant for the 3D model** (T-pose, empty hands, no fire: the game adds it; three views to cut apart for Tripo3D; complete, nothing to add):

  ```
  Original character concept art for an original tribal god game: a high-quality stylised 3D game character render, like a polished modern fantasy strategy game. Realistic adult anatomy with slightly simplified shapes, crisp clean modelling, natural skin with subtle muscle and bone definition, real woven cloth with sharp natural folds and thin edges. Semi-matte materials, fine hand-painted colour shading. Not clay, not plasticine, not a toy. Not a 2D drawing or illustration, no outlines, no cel shading. Palette: warm brown skin, dark umber hair, charcoal black, a little ember orange, flat saturated blue as the only tribe colour.

  Character turnaround sheet of one single character, the fire warrior, who throws fire with his bare hands. Three full-body views side by side in one row, well spaced so that no arms touch or overlap between views, all at the same scale with the feet on the same line: front, exact left side, back. Exactly the same character, clothes and accessories in every view.

  Proportions, very important: a tall, lean, wiry adult man, about six and a half heads tall, with a small head, a slim waist, a flat stomach and long, thin but athletic arms and legs. Clearly slimmer than a heavy fighter: quick and agile, not bulky. His arms are long: with the arms stretched out, the width from fingertip to fingertip equals his full height. His legs make up half of his height. Not a child, not a dwarf, not chibi.

  Pose, identical in every view: a strict T-pose, standing straight, both arms stretched out horizontally to the sides at shoulder height, elbows straight, palms facing down, fingers straight and slightly apart, legs straight and clearly apart, head level and looking forward. Both hands are completely empty: he holds nothing, and there is no fire, flame, smoke, weapon or other object anywhere in the image.

  The fire warrior:
  - barefoot, with a sharp, intense, focused face, clean-shaven, fully visible;
  - thick dark umber hair swept up and back into five or six large, chunky, pointed locks, like a flame, with ember orange tips; the hair does not cover his face or hang on his shoulders;
  - one wide stripe of ember orange face paint across the eyes and cheekbones;
  - a bare chest and bare shoulders, with one wide flat saturated blue strap across the chest and the back, from the right shoulder to the left hip, tight to the body, with no loose ends;
  - a flat saturated blue cloth wrap around the hips, ending just above the knees, with a plain charcoal hem and a simple charcoal cloth belt; nothing hangs from the belt;
  - charcoal black cloth wraps on both forearms, from the wrists to just below the elbows, tight to the skin; the hands are bare, with fingertips slightly darkened by soot.

  The flame-shaped hair, the slim body, the black forearms and the blue hip wrap must still be recognisable when the figure is very small. Plain light-grey background, even flat lighting, no cast shadow. No magic, no glow: the paint and the hair are matte.

  Avoid: fire, flames, fireballs, sparks, smoke, embers, burning hair, glowing hands, glowing eyes, weapons, club, axe, sword, spear, staff, torch, shield, held objects, props, bent arms, lowered arms, A-pose, closed fists, gloves, overlapping views, a three-quarter view, short arms, short legs, a big head, childlike or chibi proportions, a bulky or bodybuilder body, a helmet, a cap, a headband, a mask, a feather headdress, horns, a beard, long hair on the shoulders, thin hair strands, a vest, armour, shoulder pads, sleeves, capes, loose cloth, hanging straps, pouches, skulls, bones, metal, gold, jewellery, shoes, tattoos, red, yellow, green or turquoise clothing, real-world ethnic regalia or sacred symbols, 2D illustration, drawn outlines, photorealism, fine noisy texture, neon colours, scenery, other characters, different outfits between views, cropped hands, feet or hair, text, labels, logos, watermarks, any existing game's characters or style.
  ```

- **Check:** hands empty and no fire anywhere, slimmer than the warrior, arms as long as he is tall, blue on strap and hip wrap in all views.
- **Result:** [a_unit_firewarrior_turnaround_v01](../generated/images/a_unit_firewarrior_turnaround_v01.md); the owner then asked for longer arms and no colours in the hair.

### `a.unit.preacher.turnaround`
- **Shows:** the Preacher: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `a.unit.brave.turnaround`, `a.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the preacher: a calm, commanding woman: a rounded hood with a short shoulder mantle and a sleeveless dress to the middle of the shins in flat blue, a wide cream sash and a cream band across the chest, charcoal forearm wraps, barefoot, a closed plain brown book in one hand, no sign or symbol anywhere. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `a.unit.spy.turnaround`
- **Shows:** the Spy: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `a.unit.brave.turnaround`, `a.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the spy: a hunched, low, sneaky figure: a dark umber hood of reed and cloth, a cloth band across the lower face, a flat-blue hood lining and a wide flat-blue waist sash, a small black stone knife. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `a.unit.wildman.turnaround`
- **Shows:** the Wildman, neutral: no tribe colour
- **Aspect / size:** 16:9, largest offered
- **Builds on:** none
- **Attach:** none
- **Send it alone**, without the preamble or the negative list, as for the last Brave and the Spy. Bare feet on purpose: the shoes are added in 3D.
- **Prompt:**

  ```
  3D game character turnaround of one lean, wiry adult wild man: front, left side and back views in a row, wide 16:9 image, plain light-grey background.

  Strict T-pose in all views: both arms straight out to the sides, horizontal at shoulder height, palms down, empty hands. Long arms, arm span equal to body height. Legs slightly apart. Empty space around each view.

  Long messy dark brown hair to the shoulders, short rough beard, alert friendly eyes, warm brown skin with a little dust.

  Short ragged brown animal-hide kilt to mid-thigh, tied with a plain cord, and one simple strip of hide across the chest. Only natural browns: no blue, no bright colours, no patterns. Bare arms, bare legs, bare feet. No weapons, no jewellery, no feathers, no symbols.

  Stylised realistic 3D render, natural skin, real hide, even lighting, no shadows.
  ```

- **Check:** no blue anywhere; arms level; not to be confused with the Brave from behind.

### `a.unit.lineup`
- **Shows:** the six kinds side by side, then tiny, for the silhouette test
- **Aspect / size:** 16:9, largest offered
- **Builds on:** the six selected turnarounds
- **Attach:** the six approved turnarounds (combine)
- **Prompt:**

  ```
  A new image, not an edit: six characters standing side by side in front view at the same scale, in this order: worker, warrior, fire warrior, preacher, spy, shaman, matching the reference sheets exactly. Below them, the same six repeated very small (as seen in a strategy game, about 34 pixels tall) and again as solid black silhouettes. Background: a strip of the approved terrain colours (grass, sand, red earth), to test them against the ground.
  ```

- **Check:** each kind nameable from the small black silhouettes (visual-evaluation test 1).

### `a.tribes.recolour`
- **Shows:** that the tribe element alone changes between tribes; see [tribe-colour.md](../../../../specifications/tribe-colour.md)
- **Aspect / size:** as the attached image
- **Builds on:** approved `a.unit.brave.turnaround`, `a.unit.shaman.turnaround`, `a.building.hut`
- **Attach:** one of those approved images (edit); run three times per image: red, yellow, green
- **Prompt:**

  ```
  Edit the attached image: change only the flat blue parts to flat saturated red #E62619, keeping their light and shadow. Keep everything else identical: shapes, other colours, background.
  ```
  (then yellow #F2D926, then green #33BF33)

- **Check:** only the tribe element changed; each colour still reads at small size and against the terrain colours; save as `a_tribes_recolour_<subject>_<colour>_v<nn>.png`.

## Step 5 — Mixed scene

Terrain, village and people together from the game camera, no magic: the coherence check.

### `a.env.overview`
- **Shows:** the mixed scene: approved terrain, village and people together from the game camera (the coherence check)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.env.empty`, `a.building.hut.sizes`, `a.building.warrior`, `a.unit.lineup`
- **Attach:** those approved images (combine)
- **Prompt:**

  ```
  A new image, not an edit, combining the attached approved landscape, buildings and characters: a wide landscape seen from a high strategy-game camera, about 50 degrees down: a lush river valley with a winding jade river, flat-topped umbrella trees and round trees, red-earth slopes and low ochre sandstone mesas in the distance, warm sun. A small village of the attached buildings (huts of three sizes, one training hut), the characters of the attached lineup, small and in their tribe colour among villagers, a few trees being cut, logs piled. No spell, no magic. Terrain colourful and lush, calm detail so the people stand out.
  ```

- **Check:** units read against the ground; tribe colour stands out; people small next to huts; no magic; no resources other than wood.

### `a.env.overview.text`
- **Shows:** the whole direction in one image, text only: a quick check, not a replacement for the steps
- **Aspect / size:** 16:9, largest offered
- **Builds on:** `a_env_overview_v04.jpg` (its prompt, with the fixes from [lessons.md](lessons.md))
- **Attach:** none
- **Prompt:** complete as below (preamble and avoid list included, do not add them again)

  ```
  Original concept art for an original tribal god game: a 3D render of a miniature clay diorama, like a stop-motion set photographed from above. Every building and tree is sculpted from matte modelling clay with visible soft finger-pressed shapes and rounded edges, thick simple volumes. Every person is a high-quality stylised 3D game character, not clay: realistic adult anatomy with slightly simplified shapes, natural skin, real woven cloth with sharp natural folds. Soft warm late-afternoon light with gentle shadows. Not a 2D drawing or illustration, no outlines, no cel shading. Palette: sunbaked ochre, terracotta, thatch straw, kiln umber, valley green, deep meadow green, river jade, deep lagoon blue, bone cream; golden light and turquoise are reserved for spells: do not use them anywhere else. Invented culture of river-valley people who build with clay, reed, thatch and timber. No magic, spell effects or magical light unless the prompt asks for a spell.

  A wide view of a tribal village in a lush river valley, seen from a high strategy-game camera about 50 degrees down, far enough that people are small next to the huts. Terrain: a winding jade river with deep blue water in the middle, a pale sand rim, bright valley grass, deep meadow with flat-topped umbrella trees and round trees, red-earth slopes and low ochre sandstone mesas in the distance with horizontal red and ochre strata on their cliffs. Calm, low-contrast ground so people and buildings stand out.

  Buildings, all standing directly on the ground, each with exactly one door at ground level in the middle of its front wall and open ground in front of that door, each with a painted flat saturated blue band around its walls and a small blue pennant on the roof tip:
  - three family huts of three sizes: a small drum-shaped adobe hut with a thick thatch cone roof, a medium one with a second drum joined to it, a large one that is the medium one with a third drum on top as a second floor, on the same ground area, no wall or fence in front of any door;
  - a long oval warrior training hall with a low thatch roof and padded wooden sparring posts beside it, not blocking the door;
  - a temple: a tall round clay hall standing directly on the ground under a high layered thatch roof, a ring of wooden posts holding the eaves, no platform, no steps;
  - a guard tower: a squat tapering clay tower built solid from the ground, its door at its foot, a drum lookout under a small thatch hat at the top;
  - a boat hut: an open thatched shed standing on the river bank, its door and floor on land, only a short reed jetty on posts running into the water, reed boats beside it.

  People, small at this distance, with natural adult proportions, barefoot, every one of them wearing their tribe colour as flat saturated blue:
  - braves with a blue hip wrap with a zig-zag hem, bare chest, topknot: two cutting a tree with stone axes on wooden hafts, one carrying logs on his shoulder, one walking into a hut through its door;
  - a warrior, the broadest figure, hide-plate vest, blue chest sash, round woven cap with a blue bristle crest, a wooden club with a blue rope binding;
  - a fire warrior, lean, bare arms with soot-dark forearm wraps, blue hip wrap and shoulder strap, no weapon of any kind, a small ball of golden fire above each open palm;
  - a preacher, a woman in a rounded blue hood and a blue dress to the shins with a cream sash, holding an open plain brown book;
  - a spy, hunched and low, dark umber hood with a blue lining, a wide blue waist sash, a cloth over the lower face;
  - in the foreground, clearly visible and slightly larger than the others, the shaman, a young slender woman with long dark hair, a turquoise half-mask covering only brow, eyes and cheekbones with her mouth and chin clearly visible, a fan-shaped crown of upright feathers in blue, cream and ember red standing above her head (not a headband or a bonnet trailing down her back), a blue wrap dress with a zig-zag hem, a wooden staff with blue ribbons and a round turquoise stone.

  No spell, no magic effect anywhere in the image.

  Avoid: 2D illustration, drawn outlines, flat painting, metal axes or blades, temples on platforms or steps, walls or fences around doors, ladders, raised doors, buildings on stilts or legs, metal armour or tools, stone castles, ruins, glowing buildings or clothes, neon colours, photorealism, fine noisy texture, real-world ethnic regalia or sacred symbols, feather war bonnets, a full-face mask on the shaman, teal or turquoise clothing, weapons in the fire warrior's hands, gold coins, food stores, stone blocks as resources, pottery piles that look like food storage, logos, text, watermarks, any existing game's characters or style.
  ```

- **Check:** the fixes of [lessons.md](lessons.md) "Still open"; the Shaman present; temple on the ground; stone axes;
  nothing blocking a door.

### `a.env.buildings.text`
- **Shows:** every building of the universe in one village, no people, text only: a quick check, not a replacement for Step 3
- **Aspect / size:** 16:9, largest offered
- **Builds on:** `a.env.overview.text` and the Step 3 building entries
- **Attach:** none
- **Prompt:** complete as below (preamble and avoid list included, do not add them again)

  ```
  Original concept art for an original tribal god game: a 3D render of a miniature clay diorama, like a stop-motion claymation set photographed from above. Every building and tree is sculpted from matte modelling clay with visible soft finger-pressed shapes and rounded edges, thick simple volumes, soft warm late-afternoon light with gentle shadows. Not a 2D drawing or illustration, no outlines, no cel shading. Palette: sunbaked ochre, terracotta, thatch straw, kiln umber, valley green, deep meadow green, river jade, deep lagoon blue, bone cream; do not use golden light or bright turquoise anywhere. Invented culture of river-valley builders who use clay, reed, thatch and timber.

  An empty village with no people and no animals: only buildings, terrain, water and trees. A wide view of a lush river valley, seen from a high strategy-game camera about 50 degrees down, far enough to show the whole village. Terrain: a winding jade river with deep blue water in the middle, a pale sand rim, bright valley grass, deep meadow with flat-topped umbrella trees and round trees, red-earth slopes and low ochre sandstone mesas in the distance with horizontal red and ochre strata on their cliffs. Calm, low-contrast ground so the buildings stand out.

  Exactly twelve structures, well spaced, none hidden behind another, each with a clearly different silhouette.

  Ten village buildings, all standing directly on the ground, each with exactly one door at ground level in the middle of its front wall, facing the camera, with open ground in front of it. Each has a painted flat saturated blue band around its walls and a small blue pennant on its highest point:
  1. a small family hut: one drum-shaped adobe hut with a thick thatch cone roof;
  2. a medium family hut: the same hut with a second drum joined to it;
  3. a large family hut: the same hut with three joined drums around a small open yard, a log pile at its side;
  4. a warrior training hut: a long oval adobe hall with a low thatch roof, a row of padded wooden sparring posts to one side of the door;
  5. a temple: a tall round clay hall under a high layered thatch roof, a ring of wooden posts holding the eaves, cream dash paintings on the walls, no platform, no steps;
  6. a fire warrior training hut: a kiln-like clay dome with a short soot-blackened chimney giving off a thin wisp of smoke, one brazier post with small ember-red coals on each side of the door;
  7. a spy training hut: a low, half-sunken clay dome with a low door level with the ground outside, a reed screen standing to one side of the door without blocking it, a few dark umber cloth hangings;
  8. a guard tower: a squat tapering clay tower built solid from the ground, its door at its foot, a drum lookout under a small thatch hat at the top;
  9. a boat hut: an open thatched shed on the river bank, its door and whole floor on dry land, only a short reed jetty on posts running into the water, two empty reed boats beside it;
  10. a balloon hut: a round timber workshop with no roof at all, its open top showing a half-sewn woven balloon envelope with blue bands lying folded inside, its pennant on a tall post. It is the only building without a roof; no finished or flying balloon.

  Two ancient landmarks at the edge of the village, older and stranger than the huts, in soft-edged sandstone, with no blue band and no pennant:
  11. a vault of knowledge: a beehive-shaped stone dome, one closed stone slab door at ground level in the middle of its front, a crown of clay petals folded shut on its top;
  12. a stone head totem: a weathered sandstone face on a low plinth, with a wide clear ring of flat ground all around it.

  No spell, no magic effect, no people anywhere in the image.

  Avoid: people, figures, villagers, animals, extra buildings, 2D illustration, drawn outlines, flat painting, temples on platforms or steps, walls or fences around doors, ladders, raised doors, buildings on stilts or legs, metal, stone castles, ruins, glowing buildings, neon colours, photorealism, fine noisy texture, real-world sacred symbols, turquoise paint, gold coins, food stores, stone blocks as resources, pottery piles that look like food storage, logos, text, labels, watermarks, any existing game's characters or style.
  ```

- **Check:** all twelve present and distinct; no people; one ground-level door each, nothing blocking it; only the balloon
  hut open on top; boat hut floor on land. If some are missing or merged, split it into two images (1-6, then 7-12).

## Step 6 — Magic and UI

Last, against the finished scene: a spell must be the loudest thing on screen.

### `a.spell.blast`
- **Shows:** the Blast spell as four separate keyframes
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.env.overview`
- **Attach:** none
- **Prompt:**

  ```
  Four separate panels side by side, each with a thin border, showing four moments of a magic spell effect, each panel the same high strategy-game camera over a small patch of the approved terrain: (1) the young masked shaman thrusts her staff forward and a small ball of golden light leaves its tip; (2) the ball flies in a low arc over the grass, small and bright; (3) impact beside a hut: a flat ring-shaped shockwave of golden light spreads on the ground, its outer edge a thin turquoise line, clods of earth and clay thrown outward, nearby people knocked back; (4) low round dust puffs settle and a scorched ring stays on the grass with a faint gold rim. The effect is never larger than two huts across; no liquid, no stream, no pouring.
  ```

- **Check:** four distinct moments, not merged into one; sized against huts and people; the loudest thing; nothing else glows.

### `a.spell.blast.scene`
- **Shows:** the Blast spell inside the approved mixed scene
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.env.overview`
- **Attach:** the approved `a.env.overview` (edit)
- **Prompt:**

  ```
  Edit the attached image: add only one magic spell effect, the moment of impact: a flat ring-shaped shockwave of golden light with a thin turquoise outer edge, spreading on the grass beside a hut, clods of earth thrown outward, two or three people knocked back, no larger than two huts across. Keep everything else in the image identical.
  ```

- **Check:** the spell is the loudest thing in the scene and stays readable at this distance; nothing else changed.

### `a.spell.sheet`
- **Shows:** small thumbnails of several spells in the same language
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.spell.blast`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of eight small magic effect thumbnails on dark neutral tiles, same visual language as the approved Blast keyframes: lightning strike, insect swarm, whirlwind, firestorm, swamp, land bridge rising, earthquake crack, conversion of a person. Gold light with thin turquoise edges: flat ground shockwaves, rings, thrown earth, soft round dust; never liquid.
  ```

- **Check:** each spell distinct from the others by shape, not only colour.

### `a.ui.panel`
- **Shows:** the game side panel and a few spell icons
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `a.palette.card`, `a.spell.sheet`
- **Attach:** none
- **Prompt:**

  ```
  A strategy-game interface mock-up: a vertical side panel with a small round map, a grid of spell icons, a row of building icons, a mana bar, follower counts by kind, over a blurred game view. Rounded clay-tablet panels in bone cream with umber outlines, spell icons pressed into round clay medallions, woven ribbon tabs in flat blue, large rounded lettering.
  ```

- **Check:** icons readable at 32-48 px; tribe colour on tabs only; text legible.

## Step 7 — Master board (assembled, not generated)

Assemble `a_board_master_v<nn>.png` in any layout tool from approved images only, and list each one in its sidecar
(see [../board/README.md](../board/README.md)). It must show: the empty terrain or the mixed scene, Brave, Warrior,
Fire Warrior and Shaman (the lineup), at least three buildings (the three hut sizes count as one), one spell, the
palette and material cards. No new generation at this step: if a piece is missing, go back to its step.

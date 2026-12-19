# Universe A — Sunfired Clay: Nano Banana prompts

2D prompts for Nano Banana (Google AI Studio). Rules, naming, sizes and the sidecar every output needs:
[specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md). The direction these
prompts serve: [../README.md](../README.md).

**How to send a prompt:** style preamble + the entry's prompt + negative list, in that order, as one message.
Pass the listed references (selected outputs from `../generated/images/`) as images in the same message.
Suggested order: palette card, then the Shaman and Brave turnarounds (they become references for the others),
then the rest, then the master board.

## Style preamble

```
Original concept art for an original tribal god game. Stylised, rounded, hand-sculpted look like painted clay figures, soft hand-painted surfaces, thick simple volumes, warm late-afternoon sunlight, dark umber outlines on shapes. Palette: sunbaked ochre, terracotta, thatch straw, kiln umber, valley green, deep meadow green, river jade, deep lagoon blue, bone cream; molten gold and turquoise only for magic. Invented culture of river-valley people who build with clay, reed, thatch and timber.
```

## Negative list

```
Avoid: metal armour or tools, stone castles, ruins, glowing buildings or clothes, neon colours, photorealism, fine noisy texture, real-world ethnic regalia or sacred symbols, logos, text, watermarks, any existing game's characters or style, weapons in the fire warrior's hands, a full-face mask on the shaman, gold coins, food stores, stone blocks as resources.
```

## Board

### `a.board.master`
- **Shows:** the master concept board: the whole direction on one page
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.palette.card`, `a.unit.lineup`, building and spell images, if any
- **Prompt:**

  ```
  A single art-direction presentation board for an original real-time god game, laid out in clean panels on a warm cream background. Panels: (1) a wide environment view of the terrain from a high strategy-game camera; (2) a lineup of six tribal characters full body, front view, same scale: worker, warrior, fire warrior conjuring fireballs in bare hands, preacher, spy, young female shaman with a half-mask and feathers; (3) three to four village buildings; (4) one spell effect; (5) a colour palette strip of twelve swatches and three material samples. Small clean labels. Spell shown: a molten-gold blast with a turquoise ring wave.
  ```

- **Check:** all four required parts present; same style across panels; Fire Warrior unarmed; Shaman's mask partial; no gold/food/stone stockpiles.

## Palette, materials, terrain, environment

### `a.palette.card`
- **Shows:** the 12 named colours as painted swatches with small material hints
- **Aspect / size:** 1:1, 1024 px or more
- **References:** none
- **Prompt:**

  ```
  A colour palette card: twelve large rounded swatches in a 4 x 3 grid, each painted in the style, in these colours: sunbaked ochre #D9893B, terracotta #B5532E, thatch straw #D8B76A, kiln umber #4A2A18, valley green #6FA543, deep meadow #4F8A3C, river jade #3E9C8E, deep lagoon #1F5E74, bone cream #F2E3C6, molten gold #FFB627, spirit turquoise #3CE0D0, ember rose #E8664A. Plain background, no text other than tiny hex labels.
  ```

- **Check:** colours close to the README's HEX values (sample them).

### `a.material.card`
- **Shows:** wood, building walls/roofs, cloth, and the universe's special materials
- **Aspect / size:** 4:3, 1024 px or more
- **References:** selected `a.palette.card`
- **Prompt:**

  ```
  A material sample sheet of six square tiles, evenly lit, seen flat: rounded bark-on timber lashed with reed rope; smooth finger-pressed adobe clay with fine cracks and a painted band; thick layered thatch; coarse woven cloth with a zig-zag band in flat blue; hardened rounded hide plates; sandstone with soft worn edges.
  ```

- **Check:** materials match section 5 of the README; no metal unless listed.

### `a.terrain.bands`
- **Shows:** the terrain height ramp, cliffs and water as the engine needs them
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.palette.card`
- **Prompt:**

  ```
  A top-down terrain study, straight down from above, flat even light: a smooth slope from deep sea through shallows and shore up to the highest ground, showing in order: deep lagoon blue water, jade shallows, a pale sand rim, reed-green, bright valley grass, deep meadow with round trees, red earth, ochre sandstone, pale sandstone at the top; cliffs show horizontal red and ochre strata; soft round mud-like blotches as surface detail. A steep cliff cut across the slope shows the cliff colouring. No buildings, no people.
  ```

- **Check:** bands blend without mud; calm detail; usable as a reference for the height x brightness ramp.

### `a.env.overview`
- **Shows:** the world from the game camera, with a small village and people
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.terrain.bands`, `a.palette.card`
- **Prompt:**

  ```
  A wide landscape seen from a high strategy-game camera, about 50 degrees down: a lush river valley with a winding jade river, flat-topped umbrella trees and round trees, red-earth slopes and low ochre sandstone mesas in the distance, warm sun. A small village of round huts, tiny people walking, a few trees being cut, logs piled. Terrain colourful and lush, calm detail so the people stand out.
  ```

- **Check:** people and buildings readable at this distance; terrain lush; no resources other than wood.

## Characters

One turnaround per kind: front, side, back (and 3/4), full body, A-pose, same scale, plain light-grey background, even light, no shadow. Tribe-coloured parts in **flat saturated blue** (they are recoloured later). The first selected Brave and Shaman sheets are references for every other kind.

### `a.unit.brave.turnaround`
- **Shows:** the Brave: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `a.palette.card`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the brave: a humble stocky male worker, about five heads tall, big hands and feet, bare chest, a wrap around the hips in flat blue with a zig-zag hem, hair tied in a topknot, empty hands, barefoot. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `a.unit.warrior.turnaround`
- **Shows:** the Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `a.unit.brave.turnaround`, `a.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the warrior: the broadest, sturdiest fighter: a vest of rounded hardened hide plates in rings, a flat-blue sash across the chest, a round woven cap with a short blue bristle crest, a stout wooden club bound with rope, barefoot. Plain light-grey background, even flat lighting.
  ```

- **Check:** the widest silhouette; club is wooden, no metal.

### `a.unit.firewarrior.turnaround`
- **Shows:** the Fire Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `a.unit.brave.turnaround`, `a.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the fire warrior: a lean fighter with bare arms, soot-darkened cloth wraps on the forearms, flared spiky hair, ember-red face paint, a flat-blue wrap and shoulder strap. No weapon of any kind: a ball of molten golden fire floats above each open palm. Plain light-grey background, even flat lighting.
  ```

- **Check:** no weapon at all; fire only in open hands; distinct from the warrior's width.

### `a.unit.preacher.turnaround`
- **Shows:** the Preacher: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `a.unit.brave.turnaround`, `a.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the preacher: a calm robed figure: a tall rounded hood and a bell-shaped robe to the ground in flat blue, a cream band at the waist, a small clay rattle held in one hand; non-violent, the tallest rounded shape. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `a.unit.spy.turnaround`
- **Shows:** the Spy: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `a.unit.brave.turnaround`, `a.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the spy: a hunched, low, sneaky figure: a dark umber hood of reed and cloth, a cloth band across the lower face, a thin flat-blue stripe down the front, a small black stone knife. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `a.unit.shaman.turnaround`
- **Shows:** the Shaman: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** `references/existing-concepts/shaman-preferred.png` (when present)
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the shaman: a young woman, slender among stocky people, long dark hair; a turquoise half-mask covering brow, eyes and cheekbones, leaving the mouth and chin visible; a tall fan-shaped crown of feathers in flat blue, cream and ember red; a flat-blue wrap dress with a zig-zag hem; a wooden staff topped with a round turquoise stone. The most distinctive figure of the tribe. Plain light-grey background, even flat lighting.
  ```

- **Check:** half-mask (mouth and chin visible), feathers dominate the silhouette, young and feminine; not a full-face mask.

### `a.unit.lineup`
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

### `a.building.hut`
- **Shows:** the Hut (small, medium, large): shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal hut (small, medium, large) in a village: a drum-shaped adobe hut on a timber frame with a thick thatch cone roof and a painted blue band; the medium and large versions add a second and third drum around a shared yard. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `a.building.warrior`
- **Shows:** the Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`, `a.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal warrior training hut in a village: a long oval adobe hall with a low thatch roof, a row of padded wooden sparring posts in front. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `a.building.temple`
- **Shows:** the Temple: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`, `a.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal temple in a village: a two-step clay platform with an open thatched pavilion on wooden posts on top, cream dash paintings on the steps, a blue band under the roof. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `a.building.firewarrior`
- **Shows:** the Fire Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`, `a.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal fire warrior training hut in a village: a kiln-like clay dome with a short chimney glowing at the top, two brazier posts at the low door, a blue band. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `a.building.spy`
- **Shows:** the Spy Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`, `a.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal spy training hut in a village: a half-sunken clay dome with a reed screen hiding a low door, a few dark cloth hangings. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `a.building.tower`
- **Shows:** the Guard Tower: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`, `a.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal guard tower in a village: a tapering clay tower on timber legs, a drum platform at the top under a small thatch hat. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `a.building.boat`
- **Shows:** the Boat Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`, `a.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal boat hut in a village: an open thatched shed on timber stilts over the shallows, reed boats hanging inside. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `a.building.balloon`
- **Shows:** the Balloon Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`, `a.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal balloon hut in a village: a tall timber gantry under a woven-reed canopy, a woven balloon envelope being assembled. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `a.building.hut.sizes`
- **Shows:** the three hut sizes (small, medium, large) as one home growing; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.building.hut`
- **Prompt:**

  ```
  Three versions of the same family home side by side, small, medium and large, three-quarter view from a high strategy-game camera, same style as the reference: drum-shaped clay huts with thatch cones. The medium one adds a room or a second roof to the small one, the large one adds a third and a small yard with a log pile; same materials, same flat-blue band. The three sizes must be told apart at a glance from far away. Plain light background.
  ```

- **Check:** sizes obvious at small scale; growth reads as the same home, not three different buildings.

### `a.building.states`
- **Shows:** one building through every state of the wood mechanic; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.building.warrior`
- **Prompt:**

  ```
  A state sheet of one training hut from the reference, three-quarter view from a high strategy-game camera, in two rows. Top row, being built, left to right: a marked outline of pegs and cords on flattened ground with a small pile of logs by the door; bare frame of posts and beams; frame with walls started; walls closed and half the roof; almost finished; complete with its flat-blue band. Construction order: clay walls on a timber and reed-lattice frame, thatch last. Bottom row, the same building: damaged back to the half-built stage, with cracked clay, torn thatch, scorch marks and a puff of dark smoke; burning, with a fire at the door and smoke over the roof; destroyed, only a dark charred patch of ashes on the ground. Plain light background.
  ```

- **Check:** the damaged stage is the same shape as the matching construction stage but clearly hurt; parts are added in a clear order.

### `a.landmark.site`
- **Shows:** the reincarnation site, the tribe's home where the Shaman is reborn; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`
- **Prompt:**

  ```
  A sacred tribal home site seen from a high strategy-game camera: eight rounded sandstone standing stones, each with a flat-blue painted band, on flattened red earth, standing on an octagon around an empty levelled centre, all facing the centre, the young masked shaman standing in the middle. Beside it, three small frames of one stone rising out of the ground with a burst of dust and rock at the ground line. Plain light background around the scene.
  ```

- **Check:** 8 stones, empty centre, tribe colour strong; reads as "home" from far away.

### `a.landmark.totems`
- **Shows:** the four totem looks and their states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`
- **Prompt:**

  ```
  A sheet of four prayer landmarks of the same tribal world, three-quarter view, plain light background, top row side by side: (1) a stack of rounded sandstone discs, slightly out of line, that settle into a straight column when completed; (2) a weathered sandstone face on a low plinth, its head nodding while active; (3) a pole of stacked carved round heads with a swinging fringe of clay beads; (4) a blackened kiln-clay pillar with bone-white bands. Bottom row, the stone head in four states: half risen out of the ground with rock dust bursting around it; standing, with a ring of small tribespeople kneeling around it in prayer; the gift given, a burst of magic light above it; sinking into the ground with dust.
  ```

- **Check:** the four looks distinct at small size; a clear ring of ground for the people praying; looks fine half buried.

### `a.landmark.vault`
- **Shows:** the vault of knowledge in its four states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`
- **Prompt:**

  ```
  A sheet of one ancient sacred vault in four states, three-quarter view, plain light background: a beehive stone dome with a slab door that slides up and a crown of clay petals, open while fresh, folded shut when spent. (1) fresh: door closed, top open, the young masked shaman kneeling in prayer at the door; (2) the door half open; (3) door fully open, the shaman walking in; (4) spent: door closed and the top folded shut, clearly used up.
  ```

- **Check:** fresh and spent clearly different from far away; the door slides; the vault looks older than the village.

### `a.landmark.set`
- **Shows:** every landmark together (site, four totems, vault, obelisk, campfire) for the master board
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.material.card`
- **Prompt:**

  ```
  A sheet of all the ritual landmarks of the same tribal world, three-quarter view, plain light background: the reincarnation site, eight rounded sandstone standing stones, each with a flat-blue painted band, on flattened red earth; the shaman's totem, a stack of rounded sandstone discs, slightly out of line, that settle into a straight column when completed; the stone head, a weathered sandstone face on a low plinth, its head nodding while active; the totem pole, a pole of stacked carved round heads with a swinging fringe of clay beads; the death totem, a blackened kiln-clay pillar with bone-white bands; the vault of knowledge, a beehive stone dome with a slab door that slides up and a crown of clay petals, open while fresh, folded shut when spent; an obelisk, a tall rounded clay-and-stone cone with bands; a campfire, a stone ring with logs.
  ```

- **Check:** older and stranger than the village, but same materials and shape language.

## Magic

### `a.spell.blast`
- **Shows:** one spell as keyframes: Blast
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.env.overview`
- **Prompt:**

  ```
  Four keyframes left to right of a magic spell effect seen from a high strategy-game camera over the terrain of the references: (1) a heavy drop of molten gold falls from the sky, (2) it splashes on the ground, (3) a ring wave of gold with a turquoise rim spreads and throws chunks of clay and earth, (4) soft round dust settles and a scorched gold-rimmed mark stays. The spell lights the ground around it.
  ```

- **Check:** the loudest thing in the image; readable at distance; nothing else glows.

### `a.spell.sheet`
- **Shows:** small thumbnails of several spells in the same language
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.spell.blast`
- **Prompt:**

  ```
  A sheet of eight small magic effect thumbnails on dark neutral tiles, same visual language as the reference: lightning strike, insect swarm, whirlwind, firestorm, swamp, land bridge rising, earthquake crack, conversion of a person. Molten gold and turquoise, liquid heavy shapes, chunky earth debris, soft round smoke.
  ```

- **Check:** each spell distinct from the others by shape, not only colour.

## UI

### `a.ui.panel`
- **Shows:** the game side panel and a few spell icons
- **Aspect / size:** 16:9, largest offered
- **References:** selected `a.palette.card`, `a.spell.sheet`
- **Prompt:**

  ```
  A strategy-game interface mock-up: a vertical side panel with a small round map, a grid of spell icons, a row of building icons, a mana bar, follower counts by kind, over a blurred game view. Rounded clay-tablet panels in bone cream with umber outlines, spell icons pressed into round clay medallions, woven ribbon tabs in flat blue, large rounded lettering.
  ```

- **Check:** icons readable at 32-48 px; tribe colour on tabs only; text legible.

# Universe C — Reef Lacquer: Nano Banana prompts

2D prompts for Nano Banana (Google AI Studio). Rules, naming, sizes and the sidecar every output needs:
[specifications/generation-pipeline.md](../../../../specifications/generation-pipeline.md). The direction these
prompts serve: [../README.md](../README.md).

**How to send a prompt:** style preamble + the entry's prompt + negative list, in that order, as one message.
Pass the listed references (selected outputs from `../generated/images/`) as images in the same message.
Suggested order: palette card, then the Shaman and Brave turnarounds (they become references for the others),
then the rest, then the master board.

## Style preamble

```
Original concept art for an original tribal god game. Bold graphic style: flat colours, thick dark outlines, two-tone cel shading, simplified readable shapes, bright midday light. Big-headed expressive characters (about three and a half heads tall) with oversized props. Palette: coral sand, lagoon turquoise, deep reef blue, jungle teal, palm leaf green, basalt black, coral rock orange, hibiscus orange, lacquer brown, shell white; flare coral and lime only for magic. Invented culture of archipelago people who build with lacquered wood, giant leaves, woven fibre, shell and basalt.
```

## Negative list

```
Avoid: magenta or pink, Polynesian, Maori or Hawaiian tattoos, tiki carvings, moai statues, real sacred designs, cute or childish tone, thin outlines, gradients and glows on buildings, realistic textures, metal, photorealism, logos, text, watermarks, any existing game's characters or style, weapons in the fire warrior's hands, a full-face mask on the shaman, gold coins, food stores, stone blocks as resources.
```

## Board

### `c.board.master`
- **Shows:** the master concept board: the whole direction on one page
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.palette.card`, `c.unit.lineup`, building and spell images, if any
- **Prompt:**

  ```
  A single art-direction presentation board for an original real-time god game, laid out in clean panels on a shell white background. Panels: (1) a wide environment view of the terrain from a high strategy-game camera; (2) a lineup of six tribal characters full body, front view, same scale: worker, warrior, fire warrior conjuring fireballs in bare hands, preacher, spy, young female shaman with a half-mask and feathers; (3) three to four village buildings; (4) one spell effect; (5) a colour palette strip of twelve swatches and three material samples. Small clean labels. Spell shown: a coral and lime spiral-ribbon whirlwind lifting leaves and people.
  ```

- **Check:** all four required parts present; same style across panels; Fire Warrior unarmed; Shaman's mask partial; no gold/food/stone stockpiles.

## Palette, materials, terrain, environment

### `c.palette.card`
- **Shows:** the 12 named colours as painted swatches with small material hints
- **Aspect / size:** 1:1, 1024 px or more
- **References:** none
- **Prompt:**

  ```
  A colour palette card: twelve large rounded swatches in a 4 x 3 grid, each painted in the style, in these colours: coral sand #F6E7C8, lagoon turquoise #22C3C9, deep reef #0E6E8C, jungle teal #1E9E7A, palm leaf #7DB548, basalt black #22212B, coral rock #E0785A, hibiscus orange #F28C28, lacquer brown #7A2E1E, shell white #FFF8EE, flare coral #FF5E57, lime spark #D4F542. Plain background, no text other than tiny hex labels.
  ```

- **Check:** colours close to the README's HEX values (sample them).

### `c.material.card`
- **Shows:** wood, building walls/roofs, cloth, and the universe's special materials
- **Aspect / size:** 4:3, 1024 px or more
- **References:** selected `c.palette.card`
- **Prompt:**

  ```
  A material sample sheet of six square tiles, evenly lit, seen flat: smooth lacquered brown wood with painted stripes; overlapping giant leaves; woven palm mat and coconut-fibre rope; black basalt dotted with white paint; painted bark cloth with a bold flat-blue pattern; lacquered gourd and shell.
  ```

- **Check:** materials match section 5 of the README; no metal unless listed.

### `c.terrain.bands`
- **Shows:** the terrain height ramp, cliffs and water as the engine needs them
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.palette.card`
- **Prompt:**

  ```
  A top-down terrain study, straight down from above, flat even light: a smooth slope from deep sea through shallows and shore up to the highest ground, showing in order: deep reef blue water, turquoise shallows with a white surf ring and coral reefs, coral sand, dune grass, palm-leaf green, jungle teal, dark canopy, ochre highland, black basalt, ash grey at the top; cliffs of coral-orange rock with white bands turning to black basalt higher up; large flat patches with clean edges as surface detail, two-tone shading. A steep cliff cut across the slope shows the cliff colouring. No buildings, no people.
  ```

- **Check:** bands blend without mud; calm detail; usable as a reference for the height x brightness ramp.

### `c.env.overview`
- **Shows:** the world from the game camera, with a small village and people
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.terrain.bands`, `c.palette.card`
- **Prompt:**

  ```
  A wide landscape seen from a high strategy-game camera, about 50 degrees down: a sunny archipelago of turquoise lagoons, white sand, dense jungle of palms and broadleaf trees with huge simple crowns, black lava-rock fields and a dormant volcano in the distance. A small village of round huts, tiny people walking, a few trees being cut, logs piled. Terrain colourful and lush, calm detail so the people stand out.
  ```

- **Check:** people and buildings readable at this distance; terrain lush; no resources other than wood.

## Characters

One turnaround per kind: front, side, back (and 3/4), full body, A-pose, same scale, plain light-grey background, even light, no shadow. Tribe-coloured parts in **flat saturated blue** (they are recoloured later). The first selected Brave and Shaman sheets are references for every other kind.

### `c.unit.brave.turnaround`
- **Shows:** the Brave: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `c.palette.card`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the brave: a humble male worker with a big round head, about three and a half heads tall, bowl-cut hair, a woven palm skirt in flat blue, a shell necklace, empty hands, barefoot. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `c.unit.warrior.turnaround`
- **Shows:** the Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `c.unit.brave.turnaround`, `c.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the warrior: a barrel-chested fighter in coconut-fibre armour, a lacquered gourd helmet, a big round woven shield with a flat-blue rim, a broad flat lacquered wooden club, a flat-blue sash. Plain light-grey background, even flat lighting.
  ```

- **Check:** the widest silhouette with the round shield; no metal.

### `c.unit.firewarrior.turnaround`
- **Shows:** the Fire Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `c.unit.brave.turnaround`, `c.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the fire warrior: a slim fighter with a flame-shaped topknot and a flat-blue sash and skirt. No weapon of any kind: flat graphic fireballs, an orange spiral with a white core, spin above both open hands. Plain light-grey background, even flat lighting.
  ```

- **Check:** no weapon at all; fireballs above open hands; flame topknot distinct from the shaman's feathers.

### `c.unit.preacher.turnaround`
- **Shows:** the Preacher: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `c.unit.brave.turnaround`, `c.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the preacher: a calm figure under a huge flat leaf-shaped hat, a long flat-blue robe with white dot patterns, a large conch shell held as a speaking trumpet. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `c.unit.spy.turnaround`
- **Shows:** the Spy: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** selected `c.unit.brave.turnaround`, `c.unit.shaman.turnaround`
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the spy: a crouched figure under a poncho of leaf camouflage, a bark-cloth face wrap showing only the eyes, a flat-blue cord at the waist, a small shell knife. Plain light-grey background, even flat lighting.
  ```

- **Check:** reads as a sneaky figure, not as a bush, at small size.

### `c.unit.shaman.turnaround`
- **Shows:** the Shaman: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **References:** `references/existing-concepts/shaman-preferred.png` (when present)
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the shaman: a young woman with big expressive eyes behind a black lacquered half-mask with white dots over brow and cheekbones, leaving the mouth and chin visible; an enormous fan of long tail feathers in flat blue and hibiscus orange; a flower garland; a flat-blue skirt; a driftwood staff ending in a shell spiral. The most distinctive figure of the tribe. Plain light-grey background, even flat lighting.
  ```

- **Check:** half-mask (mouth and chin visible), feather fan dominates, young and feminine; not a full-face mask.

### `c.unit.lineup`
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

### `c.building.hut`
- **Shows:** the Hut (small, medium, large): shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal hut (small, medium, large) in a village: a round dome of overlapping giant leaves on short stilts, lacquered posts with flat-blue painted stripes, rope lashings; the medium and large versions are clusters of two and three domes on one platform. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `c.building.warrior`
- **Shows:** the Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`, `c.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal warrior training hut in a village: an open-sided pavilion with a leaf roof and a ring of rope-wrapped practice posts, blue striped posts. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `c.building.temple`
- **Shows:** the Temple: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`, `c.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal temple in a village: a tall cone roof of layered leaves on a painted platform, large shells along the eaves, blue stripes. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `c.building.firewarrior`
- **Shows:** the Fire Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`, `c.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal fire warrior training hut in a village: a black basalt-and-clay dome with a flame-shaped finial and an ember pit at the door, blue stripes. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `c.building.spy`
- **Shows:** the Spy Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`, `c.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal spy training hut in a village: a small hut hidden under giant leaves behind a curtain of hanging vines. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `c.building.tower`
- **Shows:** the Guard Tower: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`, `c.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal guard tower in a village: a tall lashed-pole tower with a crow's nest and a conch horn, blue striped poles. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `c.building.boat`
- **Shows:** the Boat Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`, `c.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal boat hut in a village: a stilted shed over the lagoon with outrigger canoes underneath. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `c.building.balloon`
- **Shows:** the Balloon Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`, `c.building.hut`
- **Prompt:**

  ```
  Building design sheet for a primitive tribal balloon hut in a village: a pole frame holding a patchwork balloon envelope of painted bark cloth. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; the door is clear; function guessable.

### `c.building.hut.sizes`
- **Shows:** the three hut sizes (small, medium, large) as one home growing; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.building.hut`
- **Prompt:**

  ```
  Three versions of the same family home side by side, small, medium and large, three-quarter view from a high strategy-game camera, same style as the reference: round leaf domes on short stilts. The medium one adds a room or a second roof to the small one, the large one adds a third and a small yard with a log pile; same materials, same flat-blue band. The three sizes must be told apart at a glance from far away. Plain light background.
  ```

- **Check:** sizes obvious at small scale; growth reads as the same home, not three different buildings.

### `c.building.states`
- **Shows:** one building through every state of the wood mechanic; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.building.warrior`
- **Prompt:**

  ```
  A state sheet of one training hut from the reference, three-quarter view from a high strategy-game camera, in two rows. Top row, being built, left to right: a marked outline of pegs and cords on flattened ground with a small pile of logs by the door; bare frame of posts and beams; frame with walls started; walls closed and half the roof; almost finished; complete with its flat-blue band. Construction order: lashed pole frame, then woven mats, then giant leaves. Bottom row, the same building: damaged back to the half-built stage, with torn leaves, snapped poles, scorch marks and a puff of dark smoke; burning, with a fire at the door and smoke over the roof; destroyed, only a dark charred patch of ashes on the ground. Plain light background.
  ```

- **Check:** the damaged stage is the same shape as the matching construction stage but clearly hurt; parts are added in a clear order.

### `c.landmark.site`
- **Shows:** the reincarnation site, the tribe's home where the Shaman is reborn; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`
- **Prompt:**

  ```
  A sacred tribal home site seen from a high strategy-game camera: eight black basalt standing stones dotted with white paint and a flat-blue stripe, on levelled sand, standing on an octagon around an empty levelled centre, all facing the centre, the young masked shaman standing in the middle. Beside it, three small frames of one stone rising out of the ground with a burst of dust and rock at the ground line. Plain light background around the scene.
  ```

- **Check:** 8 stones, empty centre, tribe colour strong; reads as "home" from far away.

### `c.landmark.totems`
- **Shows:** the four totem looks and their states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`
- **Prompt:**

  ```
  A sheet of four prayer landmarks of the same tribal world, three-quarter view, plain light background, top row side by side: (1) a stack of black basalt discs with white dots, slightly out of line, that settle into a straight column when completed; (2) a round smiling basalt head on a short base (not a long-faced island statue), nodding while active; (3) a pole of stacked lacquered gourds with painted faces and a swinging shell chime; (4) a black basalt pillar with coral-red bands. Bottom row, the stone head in four states: half risen out of the ground with rock dust bursting around it; standing, with a ring of small tribespeople kneeling around it in prayer; the gift given, a burst of magic light above it; sinking into the ground with dust.
  ```

- **Check:** the four looks distinct at small size; a clear ring of ground for the people praying; looks fine half buried.

### `c.landmark.vault`
- **Shows:** the vault of knowledge in its four states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`
- **Prompt:**

  ```
  A sheet of one ancient sacred vault in four states, three-quarter view, plain light background: a spiral-shell-shaped stone mound with a door that slides up and a crown of giant stone leaves, open while fresh, folded shut when spent. (1) fresh: door closed, top open, the young masked shaman kneeling in prayer at the door; (2) the door half open; (3) door fully open, the shaman walking in; (4) spent: door closed and the top folded shut, clearly used up.
  ```

- **Check:** fresh and spent clearly different from far away; the door slides; the vault looks older than the village.

### `c.landmark.set`
- **Shows:** every landmark together (site, four totems, vault, obelisk, campfire) for the master board
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.material.card`
- **Prompt:**

  ```
  A sheet of all the ritual landmarks of the same tribal world, three-quarter view, plain light background: the reincarnation site, eight black basalt standing stones dotted with white paint and a flat-blue stripe, on levelled sand; the shaman's totem, a stack of black basalt discs with white dots, slightly out of line, that settle into a straight column when completed; the stone head, a round smiling basalt head on a short base (not a long-faced island statue), nodding while active; the totem pole, a pole of stacked lacquered gourds with painted faces and a swinging shell chime; the death totem, a black basalt pillar with coral-red bands; the vault of knowledge, a spiral-shell-shaped stone mound with a door that slides up and a crown of giant stone leaves, open while fresh, folded shut when spent; an obelisk, a striped coral column; a campfire, a basalt ring with crossed logs.
  ```

- **Check:** older and stranger than the village, but same materials and shape language.

## Magic

### `c.spell.whirlwind`
- **Shows:** one spell as keyframes: Whirlwind
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.env.overview`
- **Prompt:**

  ```
  Four keyframes left to right of a magic spell effect seen from a high strategy-game camera over the terrain of the references: (1) outlined dust puffs and leaves start to circle on the ground, (2) a funnel of flat coral and lime spiral ribbons rises, (3) it lifts leaves, logs and small people into the air, (4) it unravels into ribbons and the lifted things fall. Flat shapes, thick outlines, white cores, a graphic ground shadow.
  ```

- **Check:** the loudest thing in the image; readable at distance; nothing else glows.

### `c.spell.sheet`
- **Shows:** small thumbnails of several spells in the same language
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.spell.whirlwind`
- **Prompt:**

  ```
  A sheet of eight small magic effect thumbnails on dark neutral tiles, same visual language as the reference: lightning strike, insect swarm, whirlwind, firestorm, swamp, land bridge rising, earthquake crack, conversion of a person. Flat coral and lime shapes with white cores and outlines: spirals, petals, starbursts, ribbons.
  ```

- **Check:** each spell distinct from the others by shape, not only colour.

## UI

### `c.ui.panel`
- **Shows:** the game side panel and a few spell icons
- **Aspect / size:** 16:9, largest offered
- **References:** selected `c.palette.card`, `c.spell.sheet`
- **Prompt:**

  ```
  A strategy-game interface mock-up: a vertical side panel with a small round map, a grid of spell icons, a row of building icons, a mana bar, follower counts by kind, over a blurred game view. Flat lacquered tiles with rounded corners and thick black outlines, shell white and lacquer brown, flat-blue stripes, chunky rounded lettering, bold two-tone pictogram icons.
  ```

- **Check:** icons readable at 32-48 px; tribe colour on tabs only; text legible.

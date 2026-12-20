# Universe C — Reef Lacquer: Nano Banana prompts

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
Original concept art for an original tribal god game. Bold graphic style: flat colours, thick dark outlines, two-tone cel shading, simplified readable shapes, bright midday light. Big-headed expressive characters (about three and a half heads tall) with oversized props. Palette: coral sand, lagoon turquoise, deep reef blue, jungle teal, palm leaf green, basalt black, coral rock orange, hibiscus orange, lacquer brown, shell white; flare coral and lime are reserved for spells: do not use them anywhere else. Invented culture of archipelago people who build with lacquered wood, giant leaves, woven fibre, shell and basalt. No magic, spell effects or magical light unless the prompt asks for a spell.
```

## Negative list

```
Avoid: ladders, raised doors, buildings on stilts or legs, magenta or pink, Polynesian, Maori or Hawaiian tattoos, tiki carvings, moai statues, real sacred designs, cute or childish tone, thin outlines, gradients and glows on buildings, realistic textures, metal, photorealism, logos, text, watermarks, any existing game's characters or style, weapons in the fire warrior's hands, a full-face mask on the shaman, gold coins, food stores, stone blocks as resources.
```

## Short start (2026-12-20)

The way of working since G and H ([generation-pipeline.md](../../../../specifications/generation-pipeline.md) "Short
prompts"): buildings and their rules first, people later in the same conversation. The steps below stay the
reference for each subject.

### `c.buildings.short`
- **Shows:** the buildings alone and their hard rules; new conversation, nothing attached; 16:9
- **Prompt:**

  ```
  Video game view from high above, graphic style: flat colours, thick dark outlines, two-tone shading. Buildings only, no people. An invented tribal village on a tropical island: white sand, a turquoise lagoon, palms, black volcanic rocks.
  Buildings: three family huts of growing size (one round leaf dome, two joined, three joined), a temple (the largest building, where preachers train), a warrior training hut, a fire warrior training hut, a spy training hut, a guard tower, a boat hut on the sand with a short jetty and a canoe, a roofless balloon hut, open to the sky, the vault of knowledge (an ancient stone pyramid), four totems each with open ground around it (stacks of painted stones and shells, no carved faces), and a ring of exactly eight standing stones around an empty centre.
  Rules for every building: it stands directly on the sand, its floor on the ground: no stilts, legs, decks, ladders or steps; exactly one door, at ground level, in the middle of its front wall, open ground in front of it; no fences; a blue banner on it, and no other blue except the water. Each training building's banner carries its unit's sign, in a lighter tone of the banner: an open eye on the spy training hut, a flame on the fire warrior training hut, an open hand with rays on the temple, a club crossed with a round shield on the warrior training hut.
  Avoid: tiki or moai statues, Polynesian or Hawaiian carvings, feather war bonnets, food, fruit, fish, nets, pots and baskets.
  ```

- **Check:** flat colour and outlines; no stilts, ladders or fences; one door each; blue only on banners; no tiki,
  moai or bonnet; no food, nets or pots; eight stones in a ring.

### The v01 conversation (Gemini, 2026-12-20)

Follow-ups sent in the conversation of [c_env_overview_v01](../generated/images/c_env_overview_v01.md), whose first
prompt was not recorded. Each is the owner's summary; paste the exact wording when kept.

#### `c.env.overview.variation`
- **Result:** [c_env_overview_v02](../generated/images/c_env_overview_v02.md)
- **Prompt (summary):** a variation with the reincarnation centre and tribe symbols on the buildings.

#### `c.env.overview.fix-stairs`
- **Result:** [c_env_overview_v03](../generated/images/c_env_overview_v03.md)
- **Prompt (summary):** fix it by removing the stairs.

#### `c.env.overview.cleanup`
- **Result:** [c_env_overview_v04](../generated/images/c_env_overview_v04.md)
- **Prompt (summary):** the four fixes proposed after v03, one message each, plus the people removed:

  ```
  Edit the image: remove the stone statue and the carved faces on the posts; keep everything else.
  Edit the image: remove the baskets, the fruit, the pots, the straw bundles, the boulder and the hanging rack; keep everything else.
  Edit the image: remove all the fences; keep everything else.
  Edit the image: around the pool keep exactly eight grey standing stones, all facing it, with no glow, runes or torches; keep everything else.
  ```

  The flower garlands on the pool's stones were kept on purpose.

#### Next additions, one message each, in this order
- `c.env.overview.add-boat`: `Edit the image: add a boat hut on the sand next to the canoe, its floor on the ground, one door in the middle of its front, a blue banner; keep everything else.`
- `c.env.overview.add-temple`: `Edit the image: add a temple, the largest building, on the open sand at the bottom left, its floor on the ground, one door in the middle of its front, no steps, blue marks like the huts; keep everything else.`
- `c.env.overview.add-hall-tower`: `Edit the image: add a warrior training hut and a guard tower, both standing on the ground with one door at ground level in the middle of the front, blue marks like the huts; keep everything else.`
- `c.env.overview.add-training`: `Edit the image: add a fire warrior training hut and a spy training hut, each its own shape, standing on the ground with one door at ground level in the middle of the front, blue marks like the huts; keep everything else.`
- `c.env.overview.add-balloon`: `Edit the image: add a balloon hut with no roof, open to the sky, its balloon made inside and rising out through the open top, standing on the ground with one door at ground level in the middle of the front, a blue banner; keep everything else.`
- `c.env.overview.add-vault-totems`: `Edit the image: add an ancient stone pyramid on the right, and four totems of stacked painted stones and shells with no faces, each on open ground; keep everything else.`
- `c.env.overview.hut-sizes`: `Edit the image: make the huts three sizes: one small round leaf dome, two huts joined, three huts joined, each with exactly one door; keep everything else.`

## Step 1 — Palette and materials

Fixes the colours every later image follows, including the colours reserved for magic.

### `c.palette.card`
- **Shows:** the 12 named colours as painted swatches with small material hints
- **Aspect / size:** 1:1, 1024 px or more
- **Builds on:** none
- **Attach:** none
- **Prompt:**

  ```
  A colour palette card: twelve large rounded swatches in a 4 x 3 grid, each painted in the style, in these colours: coral sand #F6E7C8, lagoon turquoise #22C3C9, deep reef #0E6E8C, jungle teal #1E9E7A, palm leaf #7DB548, basalt black #22212B, coral rock #E0785A, hibiscus orange #F28C28, lacquer brown #7A2E1E, shell white #FFF8EE, flare coral #FF5E57, lime spark #D4F542. Plain background, no text other than tiny hex labels.
  ```

- **Check:** colours close to the README's HEX values (sample them).

### `c.material.card`
- **Shows:** wood, building walls/roofs, cloth, and the universe's special materials
- **Aspect / size:** 4:3, 1024 px or more
- **Builds on:** approved `c.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A material sample sheet of six square tiles, evenly lit, seen flat: smooth lacquered brown wood with painted stripes; overlapping giant leaves; woven palm mat and coconut-fibre rope; black basalt dotted with white paint; painted bark cloth with a bold flat-blue pattern; lacquered gourd and shell.
  ```

- **Check:** materials match section 5 of the README; no metal unless listed.

## Step 2 — Terrain

Most of the screen is terrain: it is the background every later step is judged against.

### `c.terrain.bands`
- **Shows:** the terrain height ramp, cliffs and water as the engine needs them
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A top-down terrain study, straight down from above, flat even light: a smooth slope from deep sea through shallows and shore up to the highest ground, showing in order: deep reef blue water, turquoise shallows with a white surf ring and coral reefs, coral sand, dune grass, palm-leaf green, jungle teal, dark canopy, ochre highland, black basalt, ash grey at the top; cliffs of coral-orange rock with white bands turning to black basalt higher up; large flat patches with clean edges as surface detail, two-tone shading. A steep cliff cut across the slope shows the cliff colouring. No buildings, no people.
  ```

- **Check:** bands blend without mud; calm detail; usable as a reference for the height x brightness ramp.

### `c.env.empty`
- **Shows:** the terrain alone from the game camera: the background everything else is judged against
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.terrain.bands`, `c.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A wide empty landscape seen from a high strategy-game camera, about 50 degrees down: a sunny archipelago of turquoise lagoons, white sand, dense jungle of palms and broadleaf trees with huge simple crowns, black lava-rock fields and a dormant volcano in the distance. No buildings, no people, only terrain, water and trees. Terrain colourful and lush, calm low-contrast detail, so that small figures and huts would stand out on it.
  ```

- **Check:** calm enough to be a background; bands and cliffs match the terrain study; lush.

## Step 3 — Buildings and landmarks

The hut in its three sizes first, then the other buildings (the totems and the vault included), the construction and damage states, the landmarks. One building per image, plain light background. Its tribe element (see the universe README "Tribe colour") in flat saturated blue, visible from every side.

### `c.building.hut`
- **Shows:** the Hut (small, medium, large): shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal hut (small, medium, large) in a village: a round dome of overlapping giant leaves on a low basalt footing, lacquered posts with flat-blue painted stripes, rope lashings; the medium and large versions are clusters of two and three joined domes on the ground. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `c.building.hut.sizes`
- **Shows:** the three hut sizes (small, medium, large) as one home growing; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Three versions of the same family home side by side, small, medium and large, three-quarter view from a high strategy-game camera, same style as the reference: round leaf domes on low basalt footings. The medium one adds a room or a second roof to the small one, the large one adds a third and a small yard with a log pile; same materials, same flat-blue band, each with one door at ground level in the middle of its front wall. The three sizes must be told apart at a glance from far away. Plain light background.
  ```

- **Check:** sizes obvious at small scale; growth reads as the same home, not three different buildings.

### `c.building.warrior`
- **Shows:** the Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`, `c.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal warrior training hut in a village: an open-sided pavilion with a leaf roof and a ring of rope-wrapped practice posts, blue striped posts. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `c.building.temple`
- **Shows:** the Temple: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`, `c.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal temple in a village: a tall cone roof of layered leaves over a round painted hall standing directly on the ground, large shells along the eaves, blue stripes; no platform, no steps. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `c.building.firewarrior`
- **Shows:** the Fire Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`, `c.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal fire warrior training hut in a village: a black basalt-and-clay dome with a flame-shaped finial and an ember pit at the door, blue stripes. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `c.building.spy`
- **Shows:** the Spy Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`, `c.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal spy training hut in a village: a small hut hidden under giant leaves behind a curtain of hanging vines. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `c.building.tower`
- **Shows:** the Guard Tower: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`, `c.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal guard tower in a village: a tall woven-and-lacquered cone tower built solid on a basalt footing, a door at its foot, a conch horn at the top, blue striped bands. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `c.building.boat`
- **Shows:** the Boat Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`, `c.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal boat hut in a village: a leaf-roofed shed standing on the sand at the lagoon's edge, its door and floor on land, only a short jetty on posts into the water, outrigger canoes beside it. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `c.building.balloon`
- **Shows:** the Balloon Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`, `c.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal balloon hut in a village: a round workshop of poles and woven leaf walls with no roof, open to the sky, a patchwork balloon envelope of painted bark cloth being made inside it, ready to rise out through the open top. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `c.building.totems`
- **Shows:** the four totem looks and their states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of four prayer landmarks of the same tribal world, three-quarter view, plain light background, top row side by side: (1) a stack of black basalt discs with white dots, slightly out of line, that settle into a straight column when completed; (2) a round smiling basalt head on a short base (not a long-faced island statue), nodding while active; (3) a pole of stacked lacquered gourds with painted faces and a swinging shell chime; (4) a black basalt pillar with coral-red bands. Bottom row, the stone head in four states (no spell effects): half risen out of the ground with rock dust bursting around it; standing, with a ring of small tribespeople kneeling around it in prayer; the gift given, the people standing up and the head still; sinking into the ground with dust.
  ```

- **Check:** the four looks distinct at small size; a clear ring of ground for the people praying; looks fine half buried.


### `c.building.vault`
- **Shows:** the vault of knowledge in its four states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of one ancient sacred vault in four states, three-quarter view, plain light background, its one door at ground level in the middle of the front wall with open ground in front: a spiral-shell-shaped stone mound with a door that slides up and a crown of giant stone leaves, open while fresh, folded shut when spent. (1) fresh: door closed, top open, the young masked shaman kneeling in prayer at the door; (2) the door half open; (3) door fully open, the shaman walking in; (4) spent: door closed and the top folded shut, clearly used up.
  ```

- **Check:** fresh and spent clearly different from far away; the door slides, centred on the front at ground level; the vault looks older than the village.


### `c.building.states`
- **Shows:** one building through every state of the wood mechanic; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.building.warrior`
- **Attach:** none
- **Prompt:**

  ```
  A state sheet of one training hut from the reference, three-quarter view from a high strategy-game camera, in two rows. Top row, being built, left to right: a marked outline of pegs and cords on flattened ground with a small pile of logs by the door; bare frame of posts and beams; frame with walls started; walls closed and half the roof; almost finished; complete with its flat-blue band. Construction order: lashed pole frame, then woven mats, then giant leaves. Bottom row, the same building: damaged back to the half-built stage, with torn leaves, snapped poles, scorch marks and a puff of dark smoke; burning, with a fire at the door and smoke over the roof; destroyed, only a dark charred patch of ashes on the ground. Plain light background.
  ```

- **Check:** the damaged stage is the same shape as the matching construction stage but clearly hurt; parts are added in a clear order.

### `c.building.attack`
- **Shows:** a hut attacked and destroyed from inside; see [building-states.md](../../../../specifications/building-states.md) section 4
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.building.hut`, `c.unit.warrior.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  A sequence of four separate panels side by side, each with a thin border, the same high strategy-game camera on the same small hut with one door at ground level and open ground in front of it: (1) a barrel-chested warrior with a flat wooden club of the red tribe hacks at the door while three blue villagers rush out of the door to fight him on the ground in front of it; (2) the warrior alone inside, the hut shaking and squashed sideways as if punched from within, dust bursting from the walls; (3) parts of the leaves and woven mats gone, the warrior clearly visible inside standing on the ground, hacking; (4) the hut gone, a dark charred patch of ashes on the ground where it stood, the warrior standing on it.
  ```

- **Check:** door at ground level with open ground in front; the attacker visible inside once walls are gone; no ladder, no stilts; ashes left.

### `c.landmark.site`
- **Shows:** the reincarnation site, the tribe's home where the Shaman is reborn; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sacred tribal home site seen from a high strategy-game camera: eight black basalt standing stones dotted with white paint and a flat-blue stripe, on levelled sand, standing on an octagon around an empty levelled centre, all facing the centre, the young masked shaman standing in the middle. Beside it, three small frames of one stone rising out of the ground with a burst of dust and rock at the ground line. Plain light background around the scene.
  ```

- **Check:** 8 stones, empty centre, tribe colour strong; reads as "home" from far away.

### `c.landmark.set`
- **Shows:** every landmark together (site, four totems, vault, obelisk, campfire) for the master board
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of all the ritual landmarks of the same tribal world, three-quarter view, plain light background: the reincarnation site, eight black basalt standing stones dotted with white paint and a flat-blue stripe, on levelled sand; the shaman's totem, a stack of black basalt discs with white dots, slightly out of line, that settle into a straight column when completed; the stone head, a round smiling basalt head on a short base (not a long-faced island statue), nodding while active; the totem pole, a pole of stacked lacquered gourds with painted faces and a swinging shell chime; the death totem, a black basalt pillar with coral-red bands; the vault of knowledge, a spiral-shell-shaped stone mound with a door that slides up and a crown of giant stone leaves, open while fresh, folded shut when spent; an obelisk, a striped coral column; a campfire, a basalt ring with crossed logs.
  ```

- **Check:** older and stranger than the village, but same materials and shape language.

## Step 4 — Units

One turnaround per kind: front, side, back (and 3/4), full body, A-pose, same scale, plain light-grey background, even light, no shadow. Tribe-coloured parts in **flat saturated blue** (recoloured later). Brave and Shaman first; their approved sheets fix the proportions the other four follow.

### `c.unit.brave.turnaround`
- **Shows:** the Brave: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `c.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the brave: a humble male worker with a big round head, about three and a half heads tall, bowl-cut hair, a woven palm skirt in flat blue, a shell necklace, empty hands, barefoot. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `c.unit.shaman.turnaround`
- **Shows:** the Shaman: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** `references/existing-concepts/shaman-preferred.png` (when present)
- **Attach:** `references/existing-concepts/shaman-preferred.png` when present (combine: a new turnaround of that character in this universe's style)
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the shaman: a young woman with big expressive eyes behind a black lacquered half-mask with white dots over brow and cheekbones, leaving the mouth and chin visible; an enormous fan of long tail feathers in flat blue and hibiscus orange; a flower garland; a flat-blue skirt; a driftwood staff ending in a shell spiral. The most distinctive figure of the tribe. Plain light-grey background, even flat lighting.
  ```

- **Check:** half-mask (mouth and chin visible), feather fan dominates, young and feminine; not a full-face mask.

### `c.unit.warrior.turnaround`
- **Shows:** the Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `c.unit.brave.turnaround`, `c.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the warrior: a barrel-chested fighter in coconut-fibre armour, a lacquered gourd helmet, a big round woven shield with a flat-blue rim, a broad flat lacquered wooden club, a flat-blue sash. Plain light-grey background, even flat lighting.
  ```

- **Check:** the widest silhouette with the round shield; no metal.

### `c.unit.firewarrior.turnaround`
- **Shows:** the Fire Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `c.unit.brave.turnaround`, `c.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the fire warrior: a slim fighter with a flame-shaped topknot and a flat-blue sash and skirt. No weapon of any kind: flat graphic fireballs, an orange spiral with a white core, spin above both open hands. Plain light-grey background, even flat lighting.
  ```

- **Check:** no weapon at all; fireballs above open hands; flame topknot distinct from the shaman's feathers.

### `c.unit.preacher.turnaround`
- **Shows:** the Preacher: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `c.unit.brave.turnaround`, `c.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the preacher: a calm figure under a huge flat leaf-shaped hat, a long flat-blue robe with white dot patterns, a large conch shell held as a speaking trumpet. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `c.unit.spy.turnaround`
- **Shows:** the Spy: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `c.unit.brave.turnaround`, `c.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, of the spy: a crouched figure under a poncho of leaf camouflage, a bark-cloth face wrap showing only the eyes, a flat-blue fringe along the poncho and a wide flat-blue waist sash, a small shell knife. Plain light-grey background, even flat lighting.
  ```

- **Check:** reads as a sneaky figure, not as a bush, at small size.

### `c.unit.lineup`
- **Shows:** the six kinds side by side, then tiny, for the silhouette test
- **Aspect / size:** 16:9, largest offered
- **Builds on:** the six selected turnarounds
- **Attach:** the six approved turnarounds (combine)
- **Prompt:**

  ```
  A new image, not an edit: six characters standing side by side in front view at the same scale, in this order: worker, warrior, fire warrior, preacher, spy, shaman, matching the reference sheets exactly. Below them, the same six repeated very small (as seen in a strategy game, about 34 pixels tall) and again as solid black silhouettes. Background: a strip of the approved terrain's main colours, to test them against the ground.
  ```

- **Check:** each kind nameable from the small black silhouettes (visual-evaluation test 1).

### `c.tribes.recolour`
- **Shows:** that the tribe element alone changes between tribes; see [tribe-colour.md](../../../../specifications/tribe-colour.md)
- **Aspect / size:** as the attached image
- **Builds on:** approved `c.unit.brave.turnaround`, `c.unit.shaman.turnaround`, `c.building.hut`
- **Attach:** one of those approved images (edit); run three times per image: red, yellow, green
- **Prompt:**

  ```
  Edit the attached image: change only the flat blue parts to flat saturated red #E62619, keeping their light and shadow. Keep everything else identical: shapes, other colours, background.
  ```
  (then yellow #F2D926, then green #33BF33)

- **Check:** only the tribe element changed; each colour still reads at small size and against the terrain colours; save as `c_tribes_recolour_<subject>_<colour>_v<nn>.png`.

## Step 5 — Mixed scene

Terrain, village and people together from the game camera, no magic: the coherence check.

### `c.env.overview`
- **Shows:** the mixed scene: approved terrain, village and people together from the game camera (the coherence check)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.env.empty`, `c.building.hut.sizes`, `c.building.warrior`, `c.unit.lineup`
- **Attach:** those approved images (combine)
- **Prompt:**

  ```
  A new image, not an edit, combining the attached approved landscape, buildings and characters: a wide landscape seen from a high strategy-game camera, about 50 degrees down: a sunny archipelago of turquoise lagoons, white sand, dense jungle of palms and broadleaf trees with huge simple crowns, black lava-rock fields and a dormant volcano in the distance. A small village of the attached buildings (huts of three sizes, one training hut), the characters of the attached lineup, small and in their tribe colour among villagers, a few trees being cut, logs piled. No spell, no magic. Terrain colourful and lush, calm detail so the people stand out.
  ```

- **Check:** units read against the ground; tribe colour stands out; people small next to huts; no magic; no resources other than wood.

## Step 6 — Magic and UI

Last, against the finished scene: a spell must be the loudest thing on screen.

### `c.spell.whirlwind`
- **Shows:** the Whirlwind spell as four separate keyframes
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.env.overview`
- **Attach:** none
- **Prompt:**

  ```
  Four separate panels side by side, each with a thin border, showing four moments of a magic spell effect, each panel the same high strategy-game camera over a small patch of the approved terrain: (1) outlined dust puffs and leaves start to circle on the ground; (2) a funnel of flat coral and lime spiral ribbons rises, no taller than three huts; (3) it lifts leaves, logs and small people into the air; (4) it unravels into ribbons and the lifted things fall. Flat shapes, thick outlines, white cores, a graphic ground shadow.
  ```

- **Check:** four distinct moments, not merged into one; sized against huts and people; the loudest thing; nothing else glows.

### `c.spell.whirlwind.scene`
- **Shows:** the Whirlwind spell inside the approved mixed scene
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.env.overview`
- **Attach:** the approved `c.env.overview` (edit)
- **Prompt:**

  ```
  Edit the attached image: add only one magic spell effect, a funnel of flat coral and lime spiral ribbons, no taller than three huts, crossing the village edge and lifting leaves, a log and two small people, thick outlines, a graphic ground shadow. Keep everything else in the image identical.
  ```

- **Check:** the spell is the loudest thing in the scene and stays readable at this distance; nothing else changed.

### `c.spell.sheet`
- **Shows:** small thumbnails of several spells in the same language
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.spell.whirlwind`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of eight small magic effect thumbnails on dark neutral tiles, same visual language as the approved Whirlwind keyframes: lightning strike, insect swarm, whirlwind, firestorm, swamp, land bridge rising, earthquake crack, conversion of a person. Flat coral and lime shapes with white cores and outlines: spirals, petals, starbursts, ribbons.
  ```

- **Check:** each spell distinct from the others by shape, not only colour.

### `c.ui.panel`
- **Shows:** the game side panel and a few spell icons
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `c.palette.card`, `c.spell.sheet`
- **Attach:** none
- **Prompt:**

  ```
  A strategy-game interface mock-up: a vertical side panel with a small round map, a grid of spell icons, a row of building icons, a mana bar, follower counts by kind, over a blurred game view. Flat lacquered tiles with rounded corners and thick black outlines, shell white and lacquer brown, flat-blue stripes, chunky rounded lettering, bold two-tone pictogram icons.
  ```

- **Check:** icons readable at 32-48 px; tribe colour on tabs only; text legible.

## Step 7 — Master board (assembled, not generated)

Assemble `c_board_master_v<nn>.png` in any layout tool from approved images only, and list each one in its sidecar
(see [../board/README.md](../board/README.md)). It must show: the empty terrain or the mixed scene, Brave, Warrior,
Fire Warrior and Shaman (the lineup), at least three buildings (the three hut sizes count as one), one spell, the
palette and material cards. No new generation at this step: if a piece is missing, go back to its step.

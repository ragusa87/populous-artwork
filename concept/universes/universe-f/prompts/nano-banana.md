# Universe F — Hidepaint: Nano Banana prompts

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
Original game art for an original tribal god game: a 3D render of a bright, colourful miniature diorama built from real materials, carved bark-on wood, stitched rawhide, bone, sinew and river pebbles, hand-painted with bold flat mineral colours, photographed from high above in clear midday sunlight with very little perspective, like an isometric strategy game. Not a painting or illustration, no outlines. Chunky readable shapes. Palette: meadow yellow-green, deep meadow, river turquoise, deep channel, gravel grey, bark brown, rawhide cream; the painted decoration uses only four mineral pigments: chalk white, charcoal black, ochre and malachite green-teal, in big simple bands, dots and triangles; violet and pale violet glow are reserved for spells: do not use them anywhere else. Blue, red, yellow and bright green are tribe colours: never use them for decoration, only where the prompt says flat blue. Invented culture of river people who build with raw logs left in their bark, stretched hides, bone, horn and stones, and paint every hide. No magic, spell effects or magical light unless the prompt asks for a spell.
```

## Negative list

```
Avoid: painting, illustration, outlines, blue, red, yellow or bright green decoration or patterns, Native American, Plains, Pacific Northwest, Amazonian, Aztec, Maya or Maori patterns and regalia, feather war bonnets, tipis, totem poles, carved faces on buildings, skulls, a full-face mask on the shaman, stairs, steps, stone platforms, porches, raised doors, buildings on stilts or legs, decks over water, fences in front of doors, metal, metal axes or blades, horned helmets, torches and braziers, glowing buildings, neon, magenta or pink, violet outside spells, gold coins, food stores, stone blocks as resources, logos, text, watermarks, any existing game's characters or style.
```

## Step 1 — Palette and materials

Fixes the colours every later image follows, including the colours reserved for magic.

### `f.palette.card`
- **Shows:** the 12 named colours as painted swatches with small material hints
- **Aspect / size:** 1:1, 1024 px or more
- **Builds on:** none
- **Attach:** none
- **Prompt:**

  ```
  A colour palette card: thirteen large swatches, each a small painted hide or pebble tile, in these colours: meadow #A3B84E, deep meadow #5F8A3A, river turquoise #3FB5A8, deep channel #2A6E7A, gravel grey #C9C4B5, bark brown #6E5038, rawhide cream #E3CFA6, chalk white #F2EEE3, charcoal #2B2824, ochre #C98A2E, malachite #2E9E7E, spell violet #8456FF, violet glow #C9B3FF. Plain background, no text other than tiny hex labels.
  ```

- **Check:** colours close to the README's HEX values (sample them).

### `f.material.card`
- **Shows:** wood, building walls/roofs, cloth, and the universe's special materials
- **Aspect / size:** 4:3, 1024 px or more
- **Builds on:** approved `f.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A material sample sheet of six square tiles, evenly lit, seen flat: raw logs with their bark on; stretched rawhide stitched with sinew and painted with big chalk-white and charcoal triangles; a hide dyed flat blue; bone and horn; river pebbles in mud; ochre and malachite paint dots on hide.
  ```

- **Check:** materials match section 5 of the README; no metal unless listed.

## Step 2 — Terrain

Most of the screen is terrain: it is the background every later step is judged against.

### `f.terrain.bands`
- **Shows:** the terrain height ramp, cliffs and water as the engine needs them
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A top-down terrain study, straight down from above, flat even light: a smooth slope from deep water up to the highest ground, showing in order: deep channel, river turquoise, braided gravel bars in pale grey, meadow yellow-green with scattered white and orange flowers, deep meadow, bark-brown earth, grey rock at the top; cliffs as layered grey-and-ochre rock; soft flower and grass patches as surface detail. A steep cliff cut across the slope shows the cliff colouring. No buildings, no people.
  ```

- **Check:** bands blend without mud; calm detail; usable as a reference for the height x brightness ramp.

### `f.env.empty`
- **Shows:** the terrain alone from the game camera: the background everything else is judged against
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.terrain.bands`, `f.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A wide empty landscape seen from high above with very little perspective, like an isometric strategy game: a sunny land of wide braided turquoise rivers splitting around pale gravel bars, bright yellow-green flower meadows dotted with white and orange flowers, lone giant broad-crowned shade trees and groves of white-barked river poplars, low grey-and-ochre rock ridges. No buildings, no people, only terrain, water and trees. Colourful but calm, low-contrast ground so that small figures and huts would stand out on it.
  ```

- **Check:** calm enough to be a background though colourful; bands and cliffs match the terrain study; no tribe hues in the flowers.

## Step 3 — Buildings and landmarks

The hut in its three sizes first, then the other buildings (the totems and the vault included), the construction and damage states, the landmarks. One building per image, plain light background. Its tribe element (see the universe README "Tribe colour") in flat saturated blue, visible from every side.

### `f.building.hut`
- **Shows:** the Hut (small, medium, large): shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal hut (small, medium, large) in a village: a round dome of painted rawhide stretched over bent raw poles, weighted at its foot by a ring of river stones, big chalk-white, charcoal, ochre and malachite bands, dots and triangles painted on the hides, a big flat-blue dyed hide banner on a pole on the roof and a flat-blue band around the wall; all other paint in chalk white, charcoal, ochre and malachite. The medium and large versions are two and three domes joined side by side on the ground. One door at ground level, in the middle of the front wall, open ground in front of it, no steps. Show front, three-quarter and top views, and a row of three construction stages: bare pole frame, half covered, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; painted only in white, charcoal, ochre and malachite besides its blue banner and band; one ground-level door in the middle of the front wall; function guessable.

### `f.building.hut.sizes`
- **Shows:** the three hut sizes (small, medium, large) as one home growing; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Three family huts side by side, same scale, seen from high above with little perspective: small, a single painted rawhide dome; medium, two domes joined; large, three domes joined with a log pile beside them. Each with a big flat-blue dyed hide banner on a pole on the roof and a flat-blue band around the wall; all other paint in chalk white, charcoal, ochre and malachite. One door at ground level, in the middle of the front wall, open ground in front of it, no steps. Plain light background.
  ```

- **Check:** sizes obvious at small scale; growth reads as the same home, not three different buildings.

### `f.building.warrior`
- **Shows:** the Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`, `f.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a warrior training hut: a long low hall of raw bark-on logs laid with notched corners, roofed with painted hides, a big flat-blue dyed hide banner on a pole on the roof and a flat-blue band around the wall; all other paint in chalk white, charcoal, ochre and malachite. raw-log practice posts wrapped in hide beside it, not blocking the door. One door at ground level, in the middle of the front wall, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; painted only in white, charcoal, ochre and malachite besides its blue banner and band; one ground-level door in the middle of the front wall; function guessable.

### `f.building.temple`
- **Shows:** the Temple: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`, `f.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a temple: a large round hall of upright raw bark-on logs standing directly on the ground, no platform, no steps, under a tall pointed roof of overlapping painted hides crowned with a bundle of horns, a big flat-blue dyed hide banner on a pole on the roof and a flat-blue band around the wall; all other paint in chalk white, charcoal, ochre and malachite. One door at ground level, in the middle of the front wall, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; painted only in white, charcoal, ochre and malachite besides its blue banner and band; one ground-level door in the middle of the front wall; function guessable.

### `f.building.firewarrior`
- **Shows:** the Fire Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`, `f.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a fire warrior training hut: a squat round hut of river stones in mud and raw logs, a smoke hole, a small ember pit beside the door, a big flat-blue dyed hide banner on a pole on the roof and a flat-blue band around the wall; all other paint in chalk white, charcoal, ochre and malachite. One door at ground level, in the middle of the front wall, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; painted only in white, charcoal, ochre and malachite besides its blue banner and band; one ground-level door in the middle of the front wall; function guessable.

### `f.building.spy`
- **Shows:** the Spy Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`, `f.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a spy training hut: a low hide dome under the hanging branches of a willow, its hides painted in grass-green and charcoal stripes, a big flat-blue dyed hide banner on a pole on the roof and a flat-blue band around the wall; all other paint in chalk white, charcoal, ochre and malachite. One door at ground level, in the middle of the front wall, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; painted only in white, charcoal, ochre and malachite besides its blue banner and band; one ground-level door in the middle of the front wall; function guessable.

### `f.building.tower`
- **Shows:** the Guard Tower: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`, `f.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a guard tower: a tall solid tower of raw bark-on logs stacked crosswise in a crib and filled with river stones, built from the ground, its door at its foot, a small painted hide roof and a horn at the top, no ladder, no outside stairs, a big flat-blue dyed hide banner on a pole on the roof and a flat-blue band around the wall; all other paint in chalk white, charcoal, ochre and malachite. One door at ground level, in the middle of the front wall, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; painted only in white, charcoal, ochre and malachite besides its blue banner and band; one ground-level door in the middle of the front wall; function guessable.

### `f.building.boat`
- **Shows:** the Boat Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`, `f.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a boat hut: a long shed of raw logs and painted hides standing on a gravel bar, its door and floor on land, a short raw-log jetty into the water, dugout log canoes beside it, a big flat-blue dyed hide banner on a pole on the roof and a flat-blue band around the wall; all other paint in chalk white, charcoal, ochre and malachite. One door at ground level, in the middle of the front wall, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; painted only in white, charcoal, ochre and malachite besides its blue banner and band; one ground-level door in the middle of the front wall; function guessable.

### `f.building.balloon`
- **Shows:** the Balloon Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`, `f.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a balloon hut: a round hide workshop on the ground with no roof, open to the sky, a balloon of stitched painted hides with flat-blue panels being made inside it, ready to rise out through the open top, a big flat-blue dyed hide banner on a pole at its rim and a flat-blue band around the wall; all other paint in chalk white, charcoal, ochre and malachite. One door at ground level, in the middle of the front wall, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; painted only in white, charcoal, ochre and malachite besides its blue banner and band; one ground-level door in the middle of the front wall; function guessable.

### `f.building.totems`
- **Shows:** the four totem looks and their states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of four tribal totems, three-quarter view, each standing on the ground with a clear ring of open ground all round it, plain light background: the shaman's totem, a stack of big painted river boulders slightly out of line, beside it the same stack settled straight; the stone head, a round boulder head painted with chalk-white eyes (not a long-faced island statue), shown nodding forward; the totem pole, a raw bark-on log hung with horns and painted stones, no carved faces; the death totem, a charcoal-black standing stone with ochre bands.
  ```

- **Check:** the four looks distinct at small size; a clear ring of ground for the people praying; looks fine half buried.


### `f.building.vault`
- **Shows:** the vault of knowledge in its four states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a vault of knowledge: an ancient mound of huge grey river boulders, older than the village, a stone door in the middle of the front wall at ground level that slides up, a crown of giant pale bone ribs on top. Two states side by side: fresh, the door open and the ribs standing; spent, the door closed and the ribs folded down. Show front and three-quarter views.
  ```

- **Check:** fresh and spent clearly different from far away; the door slides, centred on the front at ground level; the vault looks older than the village.


### `f.building.states`
- **Shows:** one building through every state of the wood mechanic; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.building.warrior`
- **Attach:** none
- **Prompt:**

  ```
  A state sheet of one training hut from the reference, three-quarter view from high above, in two rows. Top row, being built, left to right: a marked outline of pegs and cords on flattened ground with a small pile of logs by the door; bare raw-log frame; frame with the first hides tied on; walls covered and half the roof; almost finished, unpainted; complete, painted, with its flat-blue banner. Bottom row, the same building: damaged back to the half-built stage, with torn hides, snapped poles, scorch marks and a puff of dark smoke; burning, with a fire at the door and smoke over the roof; destroyed, only a dark charred patch of ashes on the ground. Plain light background.
  ```

- **Check:** the damaged stage is the same shape as the matching construction stage but clearly hurt; parts are added in a clear order.

### `f.building.attack`
- **Shows:** a hut attacked and destroyed from inside; see [building-states.md](../../../../specifications/building-states.md) section 4
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.building.hut`, `f.unit.warrior.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  A sequence of four separate panels side by side, each with a thin border, the same high camera on the same small painted hide dome with one door at ground level and open ground in front of it: (1) a broad warrior with a red dyed hide cape and a raw-wood club hacks at the door while three villagers in blue capes rush out of the door to fight him on the ground in front of it; (2) the warrior alone inside, the hut shaking and squashed sideways as if punched from within, dust bursting from the hides; (3) hides torn away, the warrior clearly visible inside standing on the ground, hacking; (4) the hut gone, a dark charred patch of ashes on the ground where it stood, the warrior standing on it.
  ```

- **Check:** door at ground level with open ground in front; the attacker visible inside once walls are gone; no ladder, no stilts; ashes left.

### `f.landmark.site`
- **Shows:** the reincarnation site, the tribe's home where the Shaman is reborn; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sacred tribal home site seen from high above: eight big river boulders painted with chalk-white dots and a flat-blue band, on an octagon of levelled gravel around an empty centre, all facing the centre, the young masked shaman standing in the middle. Beside it, three small frames of one boulder rising out of the ground with a burst of dust and gravel at the ground line. Plain light background around the scene.
  ```

- **Check:** 8 stones, empty centre, tribe colour strong; reads as "home" from far away.

### `f.landmark.set`
- **Shows:** every landmark together (site, four totems, vault, obelisk, campfire) for the master board
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of all the ritual landmarks of the same tribal world, three-quarter view, plain light background: the reincarnation site, eight painted river boulders with flat-blue bands on an octagon of levelled gravel; the shaman's totem, a stack of painted boulders slightly out of line; the stone head, a round boulder head with chalk-white eyes (not a long-faced island statue); the totem pole, a raw log hung with horns and painted stones, no carved faces; the death totem, a charcoal standing stone with ochre bands; the vault of knowledge, an ancient boulder mound with a sliding stone door and a crown of giant bone ribs; an obelisk, a tall standing stone painted with chalk-white dots; a campfire, a ring of river stones with crossed logs.
  ```

- **Check:** older and stranger than the village, but same materials and shape language.

## Step 4 — Units

One turnaround per kind: front, side, back (and 3/4), full body, A-pose, same scale, plain light-grey background, even light, no shadow. Tribe-coloured parts in **flat saturated blue** (recoloured later). Brave and Shaman first; their approved sheets fix the proportions the other four follow.

### `f.unit.brave.turnaround`
- **Shows:** the Brave: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `f.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a chunky miniature figure of carved wood, real hide and bone, of the brave: a humble young man, about five heads tall, a rawhide tunic laced with sinew, a short flat-blue dyed hide cape over the shoulders and a flat-blue headband, chalk-white dots painted on the arms, bare feet, empty hands. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `f.unit.shaman.turnaround`
- **Shows:** the Shaman: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** `references/existing-concepts/shaman-preferred.png` (when present)
- **Attach:** `references/existing-concepts/shaman-preferred.png` when present (combine: a new turnaround of that character in this universe's style)
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a chunky miniature figure of carved wood, real hide and bone, of the shaman: a young woman, slender, long dark hair, a half-mask of white-painted bone covering only brow, eyes and cheekbones, leaving the mouth and chin visible; an upright crest of long chalk-white, charcoal and ochre feathers with flat-blue tips standing above her head (not a headband or a bonnet trailing down her back); a long flat-blue dyed hide cloak painted with chalk-white dots; a raw branch staff hung with horn and painted pebbles. The most distinctive figure of the tribe. Plain light-grey background, even flat lighting.
  ```

- **Check:** half-mask (mouth and chin visible), upright feather crest, young and feminine; not a full-face mask, not a war bonnet.

### `f.unit.warrior.turnaround`
- **Shows:** the Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `f.unit.brave.turnaround`, `f.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a chunky miniature figure of carved wood, real hide and bone, of the warrior: the broadest figure, armour of thick rawhide plates laced with sinew, a thick rawhide cap with a bone ridge (no horns), a big oval rawhide shield with a flat-blue face and a chalk-white border, a knobbed raw-wood club, a flat-blue sash. No metal. Plain light-grey background, even flat lighting.
  ```

- **Check:** the widest silhouette with the oval hide shield; no metal, no horns.

### `f.unit.firewarrior.turnaround`
- **Shows:** the Fire Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `f.unit.brave.turnaround`, `f.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a chunky miniature figure of carved wood, real hide and bone, of the fire warrior: lean, bare chest painted with charcoal and ochre bands, a flat-blue loincloth and flat-blue arm bands. No weapon of any kind: a small flame above each open palm. Plain light-grey background, even flat lighting.
  ```

- **Check:** no weapon at all; flames above open hands.

### `f.unit.preacher.turnaround`
- **Shows:** the Preacher: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `f.unit.brave.turnaround`, `f.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a chunky miniature figure of carved wood, real hide and bone, of the preacher: a calm tall figure in a long robe of stitched hides dyed flat blue, painted with chalk-white bands, a tall headdress of stacked pale bone discs, a big flat hide frame drum held in one hand. No feather bonnet. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `f.unit.spy.turnaround`
- **Shows:** the Spy: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `f.unit.brave.turnaround`, `f.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a chunky miniature figure of carved wood, real hide and bone, of the spy: a crouched figure in a cloak of unpainted shaggy hide, a deep hood lined in flat blue, face in shadow, a small bone knife. Plain light-grey background, even flat lighting.
  ```

- **Check:** reads as a sneaky figure, not as an animal, at small size; the blue lining shows.

### `f.unit.lineup`
- **Shows:** the six kinds side by side, then tiny, for the silhouette test
- **Aspect / size:** 16:9, largest offered
- **Builds on:** the six selected turnarounds
- **Attach:** the six approved turnarounds (combine)
- **Prompt:**

  ```
  A new image, not an edit: six characters standing side by side in front view at the same scale, in this order: worker, warrior, fire warrior, preacher, spy, shaman, matching the reference sheets exactly. Below them, the same six repeated very small (as seen in a strategy game from above, about 34 pixels tall) and again as solid black silhouettes. Background: a strip of the approved terrain's main colours, to test them against the ground.
  ```

- **Check:** each kind nameable from the small black silhouettes (visual-evaluation test 1).

### `f.tribes.recolour`
- **Shows:** that the tribe element alone changes between tribes; see [tribe-colour.md](../../../../specifications/tribe-colour.md)
- **Aspect / size:** as the attached image
- **Builds on:** approved `f.unit.brave.turnaround`, `f.unit.shaman.turnaround`, `f.building.hut`
- **Attach:** one of those approved images (edit); run three times per image: red, yellow, green
- **Prompt:**

  ```
  Edit the attached image: change only the flat blue parts to flat saturated red #E62619, keeping their light and shadow. Keep everything else identical: shapes, other colours, background.
  ```
  (then yellow #F2D926, then green #33BF33)

- **Check:** only the tribe element changed; each colour still reads at small size and against the terrain colours; save as `f_tribes_recolour_<subject>_<colour>_v<nn>.png`.

## Step 5 — Mixed scene

Terrain, village and people together from the game camera, no magic: the coherence check.

### `f.env.overview`
- **Shows:** the mixed scene: approved terrain, village and people together from the game camera (the coherence check)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.env.empty`, `f.building.hut.sizes`, `f.building.warrior`, `f.unit.lineup`
- **Attach:** those approved images (combine)
- **Prompt:**

  ```
  A new image, not an edit, combining the attached approved landscape, buildings and characters: a wide landscape seen from high above with little perspective: braided turquoise rivers around pale gravel bars, bright flower meadows, lone shade trees and white-barked poplars. A small village of the attached buildings (huts of three sizes, one training hut), the characters of the attached lineup, small and in their tribe colour among villagers, a few trees being cut, logs piled. No spell, no magic. Colourful but calm ground so the people stand out.
  ```

- **Check:** units read against the ground; tribe colour stands out; people small next to huts; no magic; no resources other than wood.

### `f.env.overview.text`
- **Shows:** the whole direction in one image, text only: a quick check, not a replacement for the steps
- **Aspect / size:** 16:9, largest offered
- **Builds on:** the other universes' lessons (`../../universe-*/prompts/lessons.md`) and F's own ([lessons.md](lessons.md))
- **Attach:** none, and in a **new conversation** (a follow-up in another universe's conversation keeps its layout)
- **Prompt:** complete as below (preamble and avoid list included, do not add them again)

  ```
  Original game art for an original tribal god game: a 3D render of a bright, colourful miniature diorama built from real materials, carved bark-on wood, stitched rawhide, bone, sinew and river pebbles, hand-painted with bold flat mineral colours, photographed from high above in clear midday sunlight with very little perspective, like an isometric strategy game. Not a painting or illustration, no outlines. Chunky readable shapes. Palette: meadow yellow-green, deep meadow, river turquoise, deep channel, gravel grey, bark brown, rawhide cream; the painted decoration uses only four mineral pigments: chalk white, charcoal black, ochre and malachite green-teal, in big simple bands, dots and triangles; violet and pale violet glow are reserved for spells: do not use them anywhere else. Blue, red, yellow and bright green are tribe colours: never use them for decoration, only where the prompt says flat blue. Invented culture of river people who build with raw logs left in their bark, stretched hides, bone, horn and stones, and paint every hide. No magic, spell effects or magical light unless the prompt asks for a spell.

  A wide view of a tribal village on a land of braided rivers, seen from high above with very little perspective, like an isometric strategy game, far enough that people are small next to the huts. Terrain: wide shallow turquoise rivers splitting around pale gravel bars, bright yellow-green meadows dotted with white and orange flowers, lone giant broad-crowned shade trees and groves of white-barked river poplars, low grey-and-ochre rock ridges. Colourful but calm, low-contrast ground so people and buildings stand out.

  Buildings, all standing directly on the ground with no steps or platforms, each with exactly one door at ground level in the middle of its front wall and open ground in front of that door, each with a big flat-blue dyed hide banner on a pole on the roof and a flat-blue band around the wall, every other painted pattern only in chalk white, charcoal black, ochre and malachite green-teal, big simple bands, dots and triangles:
  - three family huts of three sizes: a single round dome of painted rawhide stretched over bent raw poles, weighted at its foot by a ring of river stones; two domes joined; three domes joined with a log pile beside them;
  - a warrior training hall: a long low hall of raw bark-on logs with notched corners, roofed with painted hides, raw-log practice posts wrapped in hide beside it, not blocking the door;
  - a temple: a large round hall of upright raw bark-on logs under a tall pointed roof of overlapping painted hides crowned with a bundle of horns, standing on the ground;
  - a guard tower: a tall solid tower of raw logs stacked crosswise and filled with river stones, its door at its foot, a small painted hide roof and a horn at the top;
  - a boat hut: a long shed of raw logs and painted hides standing on a gravel bar, its door and floor on land, a short raw-log jetty into the water, a dugout log canoe beside it.

  People, small at this distance, chunky (about five heads tall), every one of them wearing flat saturated blue dyed hide:
  - braves in rawhide tunics with a short blue hide cape and a blue headband, chalk-white dots on their arms: two cutting a poplar with stone axes on wooden hafts, one carrying logs on his shoulder, one walking into a hut through its door;
  - a warrior, the broadest figure, thick rawhide plate armour laced with sinew, a rawhide cap with a bone ridge and no horns, a big oval rawhide shield with a blue face, a knobbed raw-wood club;
  - a fire warrior, lean, chest painted with charcoal and ochre bands, blue loincloth and arm bands, no weapon of any kind, a small flame above each open palm;
  - a preacher in a long robe of stitched hides dyed blue with chalk-white bands, a tall headdress of stacked pale bone discs, a hide frame drum in one hand;
  - a spy, crouched, in a cloak of shaggy unpainted hide, a hood lined in blue;
  - in the foreground, clearly visible and slightly larger than the others, the shaman, a young slender woman, long dark hair, a half-mask of white-painted bone covering only brow, eyes and cheekbones, her mouth and chin clearly visible, an upright crest of long white, charcoal and ochre feathers with blue tips standing above her head (not a headband or a bonnet trailing down her back), a long blue hide cloak with chalk-white dots, a raw branch staff hung with horn and painted pebbles.

  No spell, no magic effect anywhere in the image.

  Avoid: painting, illustration, outlines, blue, red, yellow or bright green decoration or patterns, Native American, Plains, Pacific Northwest, Amazonian, Aztec, Maya or Maori patterns and regalia, feather war bonnets, tipis, totem poles, carved faces on buildings, skulls, a full-face mask on the shaman, stairs, steps, stone platforms, porches, raised doors, buildings on stilts or legs, decks over water, fences in front of doors, metal, metal axes or blades, horned helmets, torches and braziers, glowing buildings, neon, magenta or pink, violet outside spells, gold coins, food stores, stone blocks as resources, logos, text, watermarks, any existing game's characters or style.
  ```

- **Check:** colourful, but decoration only in white, charcoal, ochre and malachite; blue only on banners, bands and clothes; no real-world patterns, bonnet or carved faces; the Shaman's half-mask; temple on the ground, no steps anywhere; boat hut floor on land; a new layout, not A's.

## Step 6 — Magic and UI

Last, against the finished scene: a spell must be the loudest thing on screen.

### `f.spell.landbridge`
- **Shows:** the Land Bridge spell as four separate keyframes
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.env.overview`
- **Attach:** none
- **Prompt:**

  ```
  Four separate panels side by side, each with a thin border, showing four moments of a magic spell effect, each panel the same high camera over a small patch of the approved terrain: a river between two banks, a few people: (1) a cloud of glowing violet pigment dust blows from the shaman across the water; (2) where it settles, the dust paints a glowing violet path on the water and big strokes like hand-painted bands; (3) earth and gravel rise along the painted path into a land bridge no wider than a hut; (4) the glow fades, a plain earth bridge remains with violet dust settling. Bright violet with pale violet glow.
  ```

- **Check:** four distinct moments, not merged into one; sized against huts and people; the loudest thing; nothing else glows.

### `f.spell.landbridge.scene`
- **Shows:** the Land Bridge spell inside the approved mixed scene
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.env.overview`
- **Attach:** the approved `f.env.overview` (edit)
- **Prompt:**

  ```
  Edit the attached image: add only one magic spell effect, a land bridge: a cloud of glowing violet pigment dust over the river, painted glowing violet strokes on the water, earth and gravel rising along them into a bridge no wider than a hut. Keep everything else in the image identical.
  ```

- **Check:** the spell is the loudest thing in the scene and stays readable at this distance; nothing else changed.

### `f.spell.sheet`
- **Shows:** small thumbnails of several spells in the same language
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.spell.landbridge`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of eight small magic effect thumbnails on dark neutral tiles, same visual language as the approved Land Bridge keyframes: lightning strike, insect swarm, whirlwind, firestorm, swamp, land bridge rising, earthquake crack, conversion of a person. Each made of glowing violet pigment dust and big glowing painted strokes, like the world painted by an invisible hand.
  ```

- **Check:** each spell distinct from the others by shape, not only colour.

### `f.ui.panel`
- **Shows:** the game side panel and a few spell icons
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `f.palette.card`, `f.spell.sheet`
- **Attach:** none
- **Prompt:**

  ```
  A strategy-game interface mock-up: a vertical side panel with a small round map, a grid of spell icons, a row of building icons, a mana bar, follower counts by kind, over a blurred game view. Stretched painted rawhide panels on raw-log frames, chalk-white and charcoal painted bands, flat-blue tabs, bold rounded lettering, pictogram icons painted in ochre and white.
  ```

- **Check:** icons readable at 32-48 px; tribe colour on tabs only; text legible.

## Step 7 — Master board (assembled, not generated)

Assemble `f_board_master_v<nn>.png` in any layout tool from approved images only, and list each one in its sidecar
(see [../board/README.md](../board/README.md)). It must show: the empty terrain or the mixed scene, Brave, Warrior,
Fire Warrior and Shaman (the lineup), at least three buildings (the three hut sizes count as one), one spell, the
palette and material cards. No new generation at this step: if a piece is missing, go back to its step.

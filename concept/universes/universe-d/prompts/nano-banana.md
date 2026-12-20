# Universe D — Windloom: Nano Banana prompts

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
A 3D render from an original strategy game made with a late-1990s real-time 3D engine, not concept art, not a painting or illustration: very low-polygon models where every flat triangle face is visible, flat-shaded facets, tiny 64 x 64 pixel textures stretched over the faces so each texel shows as a visible square (nearest-neighbour, no smoothing), simple vertex lighting, a 256-colour palette with ordered dithering, round dark blob shadows under people, jagged unsmoothed edges, a little pale distance fog. Chunky low-poly people about four and a half heads tall, with big hands and simple blocky faces. Palette: comb-grass sage, deep sward green, vanewood bark brown, hoodoo bone, hoodoo shadow, umber soil, lake indigo, wind-foam grey, reed ochre, dusk rust; sprite cyan and flare white glows are reserved for spells: do not use them anywhere else. Invented stone-age culture of wind-weavers on a high plateau where the wind never stops, nothing medieval: no stone buildings, no planks, no metal. Everything they build is woven from reed and cloth over bent poles, rounded and soft-edged, tied down with ropes to stone pegs, and topped with a cloth wind rotor spinning on a vertical post; long cloth streamers fly downwind from every person and roof. No magic, spell effects or magical light unless the prompt asks for a spell.
```

## Negative list

```
Avoid: painting, concept-art illustration, brush strokes, modern high-resolution textures, smooth high-polygon models, soft shadows, bloom, depth of field, photorealism, 2D pixel-art sprites drawn by hand, voxels, a modern low-poly indie look with smooth gradients, anything medieval: castles, towers with battlements or crenellations, cannons, knights, helmets, plate or chain armour, timber-framed or plank walls, barns, barrels, crates, square sails, plank-built boats, metal axes or blades, straw thatch cones; ladders, raised doors, buildings on stilts or legs, ropes or pegs in front of doors, Dutch or European windmills with four arms, strings of small flags, prayer flags, real-world sacred designs or dress, feather war bonnets, a full-face mask on the shaman, weapons in the fire warrior's hands, magenta or pink, cyan anywhere outside spells, gold coins, food stores, stone blocks as resources, logos, text, watermarks, any existing game's characters, interface or style.
```

## Step 1 — Palette and materials

Fixes the colours every later image follows, including the colours reserved for magic.

### `d.palette.card`
- **Shows:** the 12 named colours as painted swatches with small material hints
- **Aspect / size:** 1:1, 1024 px or more
- **Builds on:** none
- **Attach:** none
- **Prompt:**

  ```
  A colour palette card: twelve large square swatches in a 4 x 3 grid, each a flat low-resolution tile with visible chunky pixels and light ordered dithering, in these colours: comb grass #8FA65A, deep sward #5E7A44, vanewood bark #6B4A2F, hoodoo bone #D9CFB8, hoodoo shadow #9C8F7A, umber soil #7A5A3E, lake indigo #2B3F66, wind foam #CFD9D6, reed ochre #C2A66A, dusk rust #A8553A, sprite cyan #3CEBEB, flare white #FFFFFF. Plain background, no text other than tiny hex labels.
  ```

- **Check:** colours close to the README's HEX values (sample them).

### `d.material.card`
- **Shows:** wood, building walls/roofs, cloth, and the universe's special materials
- **Aspect / size:** 4:3, 1024 px or more
- **Builds on:** approved `d.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A material sample sheet of six square tiles, each a small 64 x 64 pixel texture shown enlarged so the chunky pixels are visible, evenly lit, seen flat: tightly woven reed basketry; undyed reed-ochre sailcloth with a flat-blue stripe; twisted fibre rope; pale wind-carved limestone pitted with small round holes; bent vanewood bark; knotted cord and bone toggles.
  ```

- **Check:** materials match section 5 of the README; no metal unless listed.

## Step 2 — Terrain

Most of the screen is terrain: it is the background every later step is judged against.

### `d.terrain.bands`
- **Shows:** the terrain height ramp, cliffs and water as the engine needs them
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A top-down terrain study, straight down from above, flat even light, low-polygon faceted ground with small chunky-pixel textures and light dithering: a smooth slope from deep water up to the highest ground, showing in order: lake indigo deep water, wind-foam grey streaks on the shallows, a strip of umber soil, comb-grass sage with long grass combed in one direction, deep sward green, patches of reed ochre, pale hoodoo bone limestone, hoodoo shadow at the top; cliffs of pale limestone with thin dusk-rust bands and small round wind holes; long streaked patches all running the same way as surface detail, like grass combed by the wind. A steep cliff cut across the slope shows the cliff colouring. No buildings, no people.
  ```

- **Check:** bands blend without mud; calm detail; usable as a reference for the height x brightness ramp.

### `d.env.empty`
- **Shows:** the terrain alone from the game camera: the background everything else is judged against
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.terrain.bands`, `d.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A wide empty landscape seen from a high strategy-game camera, about 50 degrees down: a high windswept plateau of long sage grass combed flat in one direction, deep indigo lakes in round sinkholes with wind-streaked foam, tall pale limestone pillars and arches carved by the wind and pierced with round holes, groves of vanewood trees, thin bent trunks each topped by a flat fan-shaped crown, all leaning the same way downwind. Low-polygon faceted hills, chunky-pixel textures, a little pale distance fog. No buildings, no people, only terrain, water and trees. Calm, low-contrast ground so that small figures and huts would stand out on it.
  ```

- **Check:** calm enough to be a background; bands and cliffs match the terrain study; the wind direction reads (grass, trees); reads as low-poly 3D, not a modern render.

## Step 3 — Buildings and landmarks

The hut in its three sizes first, then the other buildings (the totems and the vault included), the construction and damage states, the landmarks. One building per image, plain light background. Its tribe element (see the universe README "Tribe colour") in flat saturated blue, visible from every side.

### `d.building.hut`
- **Shows:** the Hut (small, medium, large): shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal hut (small, medium, large) in a village, as low-polygon faceted game models with small chunky-pixel textures: a low round drum of tightly woven reed basketry with a low smooth dome roof of woven reed (not a straw thatch cone), held down by guy ropes to stone pegs, a flat-blue woven band around the wall and a cloth wind rotor on a vertical post on the roof, its sails flat blue; the medium and large versions are two and three drums joined side by side on the ground, each with its own rotor. One door at ground level, in the middle of the front wall, with open ground in front of it; the guy ropes run only from the sides and back. Show front, three-quarter and top views, and a row of three construction stages: bare timber frame of bent poles, half built, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `d.building.hut.sizes`
- **Shows:** the three hut sizes (small, medium, large) as one home growing; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Three family huts side by side, same scale, seen from a high strategy-game camera, as low-polygon faceted game models with small chunky-pixel textures: small, a single woven reed drum with a low smooth woven dome roof and a cloth wind rotor on a vertical post on the roof, its sails flat blue; medium, two drums joined; large, three drums joined with a log pile beside them. Each with a flat-blue woven band, guy ropes to stone pegs. One door at ground level, in the middle of the front wall, with open ground in front of it; the guy ropes run only from the sides and back. Plain light background.
  ```

- **Check:** sizes obvious at small scale; growth reads as the same home, not three different buildings.

### `d.building.warrior`
- **Shows:** the Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`, `d.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a warrior training hut, as low-polygon faceted game models with small chunky-pixel textures: an oval woven reed hall with a low domed roof, held by guy ropes, a flat-blue band, a large cloth wind rotor on a vertical post on the roof, its sails flat blue, padded reed practice posts beside it, not blocking the door. One door at ground level, in the middle of the front wall, with open ground in front of it; the guy ropes run only from the sides and back. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `d.building.temple`
- **Shows:** the Temple: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`, `d.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a temple, as low-polygon faceted game models with small chunky-pixel textures: a tall round hall of woven reed over a ring of bent vanewood posts, standing directly on the ground, no platform, no steps, crowned by a great slow cloth wind rotor of eight flat-blue sails on a vertical mast, long streamers from its tips, a flat-blue band. One door at ground level, in the middle of the front wall, with open ground in front of it; the guy ropes run only from the sides and back. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `d.building.firewarrior`
- **Shows:** the Fire Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`, `d.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a fire warrior training hut, as low-polygon faceted game models with small chunky-pixel textures: a squat round hut of clay-daubed weave with a woven dome roof, a tall woven wind scoop on top turned into the wind to feed a glowing ember pit beside the door, a flat-blue band and a cloth wind rotor on a vertical post on the roof, its sails flat blue. One door at ground level, in the middle of the front wall, with open ground in front of it; the guy ropes run only from the sides and back. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `d.building.spy`
- **Shows:** the Spy Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`, `d.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a spy training hut, as low-polygon faceted game models with small chunky-pixel textures: a low woven drum half hidden in tall combed grass, its roof shrouded with loose grass thatch that ripples like the field, a flat-blue band and a small cloth wind rotor on a vertical post on the roof, its sails flat blue. One door at ground level, in the middle of the front wall, with open ground in front of it; the guy ropes run only from the sides and back. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `d.building.tower`
- **Shows:** the Guard Tower: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`, `d.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a guard tower, as low-polygon faceted game models with small chunky-pixel textures: a tall tapering stack of woven reed drums, each narrower than the one below, built solid from the ground, its door at its foot, braced with guy ropes to stone pegs, a bone whistle at the top that sounds in the wind (not a stone castle turret, no battlements), a flat-blue band near the top and a cloth wind rotor on a vertical post on the roof, its sails flat blue, no ladder, no outside stairs. One door at ground level, in the middle of the front wall, with open ground in front of it; the guy ropes run only from the sides and back. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `d.building.boat`
- **Shows:** the Boat Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`, `d.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a boat hut, as low-polygon faceted game models with small chunky-pixel textures: a low oval woven shed with a domed roof standing on the lake shore, its door and floor on land, a short jetty of poles into the water, crescent-shaped boats of bundled reeds with a kite-shaped flat-blue sail on a bent pole beside it, a flat-blue band and a cloth wind rotor on a vertical post on the roof, its sails flat blue. One door at ground level, in the middle of the front wall, with open ground in front of it; the guy ropes run only from the sides and back. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `d.building.balloon`
- **Shows:** the Balloon Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`, `d.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a balloon hut, as low-polygon faceted game models with small chunky-pixel textures: a round woven workshop on the ground with no roof, open to the sky, a stitched sailcloth balloon with flat-blue panels and long streamers being made inside it, ready to rise out through the open top, a flat-blue band on the workshop. One door at ground level, in the middle of the front wall, with open ground in front of it. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `d.building.totems`
- **Shows:** the four totem looks and their states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of four tribal totems, as low-polygon faceted game models with small chunky-pixel textures, three-quarter view, each standing on the ground with a clear ring of open ground all round it, plain light background: the shaman's totem, a stack of pierced limestone discs slightly out of line, beside it the same stack settled into a straight column; the stone head, a weathered head carved from a pale limestone pillar, its eyes and mouth round holes the wind blows through (not a long-faced island statue), shown nodding forward; the totem pole, a tall pole of stacked small woven drums with long cloth streamers; the death totem, a black stone fin with dusk-rust bands.
  ```

- **Check:** the four looks distinct at small size; a clear ring of ground for the people praying; looks fine half buried.


### `d.building.vault`
- **Shows:** the vault of knowledge in its four states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a vault of knowledge, as low-polygon faceted game models with small chunky-pixel textures: an ancient wind-carved limestone mound pitted with round holes, older than the village, a stone door in the middle of the front wall at ground level that slides up, a ring of thin stone fins on top. Two states side by side: fresh, the door open and the fins standing; spent, the door closed and the fins folded flat. Show front and three-quarter views.
  ```

- **Check:** fresh and spent clearly different from far away; the door slides, centred on the front at ground level; the vault looks older than the village.


### `d.building.states`
- **Shows:** one building through every state of the wood mechanic; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.building.warrior`
- **Attach:** none
- **Prompt:**

  ```
  A state sheet of one training hut from the reference, as low-polygon faceted game models with small chunky-pixel textures, three-quarter view from a high strategy-game camera, in two rows. Top row, being built, left to right: a marked outline of pegs and cords on flattened ground with a small pile of logs by the door; bare frame of bent poles; frame with the reed weave started; walls woven and half the roof; almost finished, the rotor post up without sails; complete with its flat-blue band and rotor. Construction order: pole frame, then reed weave, then roof, then rotor and guy ropes. Bottom row, the same building: damaged back to the half-built stage, with torn weave, snapped poles, slack ropes, a broken rotor, scorch marks and a puff of dark smoke; burning, with a fire at the door and smoke blown sideways by the wind; destroyed, only a dark charred patch of ashes on the ground. Plain light background.
  ```

- **Check:** the damaged stage is the same shape as the matching construction stage but clearly hurt; parts are added in a clear order.

### `d.building.attack`
- **Shows:** a hut attacked and destroyed from inside; see [building-states.md](../../../../specifications/building-states.md) section 4
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.building.hut`, `d.unit.warrior.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  A sequence of four separate panels side by side, each with a thin border, as low-polygon faceted game models with small chunky-pixel textures, the same high strategy-game camera on the same small woven drum hut with one door at ground level and open ground in front of it: (1) a broad warrior with red streamers and a heavy wooden staff-club hacks at the door while three villagers with blue streamers rush out of the door to fight him on the ground in front of it; (2) the warrior alone inside, the hut shaking and squashed sideways as if punched from within, dust bursting from the weave, the rotor wobbling; (3) whole faces of the walls and roof gone, the warrior clearly visible inside standing on the ground, hacking; (4) the hut gone, a dark charred patch of ashes on the ground where it stood, the warrior standing on it.
  ```

- **Check:** door at ground level with open ground in front; the attacker visible inside once walls are gone; no ladder, no stilts; ashes left.

### `d.landmark.site`
- **Shows:** the reincarnation site, the tribe's home where the Shaman is reborn; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sacred tribal home site seen from a high strategy-game camera, as low-polygon faceted game models with small chunky-pixel textures: eight thin wind-shaped stone fins, each with a long flat-blue streamer on a peg beside it, standing on an octagon of levelled ground around an empty centre, all facing the centre, the young masked shaman standing in the middle. Beside it, three small frames of one fin rising out of the ground with a burst of dust and rock at the ground line. Plain light background around the scene.
  ```

- **Check:** 8 stones, empty centre, tribe colour strong; reads as "home" from far away.

### `d.landmark.set`
- **Shows:** every landmark together (site, four totems, vault, obelisk, campfire) for the master board
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of all the ritual landmarks of the same tribal world, as low-polygon faceted game models with small chunky-pixel textures, three-quarter view, plain light background: the reincarnation site, eight thin wind-shaped stone fins with flat-blue streamers on an octagon of levelled ground; the shaman's totem, a stack of pierced limestone discs slightly out of line; the stone head, a weathered limestone head with round wind holes for eyes and mouth (not a long-faced island statue); the totem pole, stacked small woven drums with streamers; the death totem, a black stone fin with dusk-rust bands; the vault of knowledge, an ancient wind-carved limestone mound with a sliding stone door and a ring of stone fins on top; an obelisk, a tall limestone needle pierced with a line of round holes; a campfire, a ring of stones with crossed logs and a low woven windbreak behind it.
  ```

- **Check:** older and stranger than the village, but same materials and shape language.

## Step 4 — Units

One turnaround per kind: front, side, back (and 3/4), full body, A-pose, same scale, plain light-grey background, even light, no shadow. Tribe-coloured parts in **flat saturated blue** (recoloured later). Brave and Shaman first; their approved sheets fix the proportions the other four follow.

### `d.unit.brave.turnaround`
- **Shows:** the Brave: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `d.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a low-polygon faceted game model with small chunky-pixel textures, of the brave: a humble male worker, about four and a half heads tall, chunky, big hands, a wrapped reed-ochre tunic bound tight with cords, a flat-blue shoulder wrap with two long flat-blue cloth streamers flying behind him, a woven reed cap with a short brim, wrapped shins, empty hands. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `d.unit.shaman.turnaround`
- **Shows:** the Shaman: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** `references/existing-concepts/shaman-preferred.png` (when present)
- **Attach:** `references/existing-concepts/shaman-preferred.png` when present (combine: a new turnaround of that character in this universe's style)
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a low-polygon faceted game model with small chunky-pixel textures, of the shaman: a young woman, slender, long dark hair blowing to one side, a pale carved wooden half-mask covering only brow and eyes, leaving the mouth and chin visible; a fan of long upright feathers and small kite-shaped cloth vanes with flat-blue tips standing above her head (not a headband or a bonnet trailing down her back); a long flat-blue sail-cloak; a vanewood staff topped with a small cloth rotor that does not glow. Plain light-grey background, even flat lighting.
  ```

- **Check:** half-mask (mouth and chin visible), upright feather fan, young and feminine; not a full-face mask; still readable at low polygon count.

### `d.unit.warrior.turnaround`
- **Shows:** the Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `d.unit.brave.turnaround`, `d.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a low-polygon faceted game model with small chunky-pixel textures, of the warrior: the broadest figure, padded armour of layered reed mats bound with cord, a big round reed shield built like a wind rotor with flat-blue sail segments, a heavy wooden staff-club, a flat-blue sash with two streamers, no helmet: a tall stiff woven crest tied into his hair. No metal, nothing like a knight. Plain light-grey background, even flat lighting.
  ```

- **Check:** the widest silhouette with the round rotor shield; no metal.

### `d.unit.firewarrior.turnaround`
- **Shows:** the Fire Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `d.unit.brave.turnaround`, `d.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a low-polygon faceted game model with small chunky-pixel textures, of the fire warrior: lean, a tight chest wrap, a flat-blue kilt and long flat-blue streamers from both wrists, hair tied in a tail blown sideways. No weapon of any kind: a small chunky low-resolution flame, orange with a white core, whirls above each open palm. Plain light-grey background, even flat lighting.
  ```

- **Check:** no weapon at all; flames above open hands; wrist streamers distinct from the brave's shoulder streamers.

### `d.unit.preacher.turnaround`
- **Shows:** the Preacher: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `d.unit.brave.turnaround`, `d.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a low-polygon faceted game model with small chunky-pixel textures, of the preacher: a calm tall figure in a long flat-blue robe, a deep hood stiffened like a sail, a crown of hollow bone wind chimes, a tall whistle staff pierced with holes that sings in the wind. Plain light-grey background, even flat lighting.
  ```

- **Check:** silhouette distinct from the other five kinds at small size.

### `d.unit.spy.turnaround`
- **Shows:** the Spy: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `d.unit.brave.turnaround`, `d.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a low-polygon faceted game model with small chunky-pixel textures, of the spy: a crouched figure wrapped in loose sage cloth with grass tufts tied on so it ripples like the combed grass, a deep hood with a flat-blue lining, short flat-blue tassels at the shoulders and waist, a small stone knife. Plain light-grey background, even flat lighting.
  ```

- **Check:** reads as a sneaky figure at small size; the blue lining shows from behind too.

### `d.unit.lineup`
- **Shows:** the six kinds side by side, then tiny, for the silhouette test
- **Aspect / size:** 16:9, largest offered
- **Builds on:** the six selected turnarounds
- **Attach:** the six approved turnarounds (combine)
- **Prompt:**

  ```
  A new image, not an edit: six characters standing side by side in front view at the same scale, in this order: worker, warrior, fire warrior, preacher, spy, shaman, matching the reference sheets exactly. Below them, the same six repeated very small (as seen in a strategy game, about 34 pixels tall, with chunky pixels and no smoothing) and again as solid black silhouettes. Background: a strip of the approved terrain's main colours, to test them against the ground.
  ```

- **Check:** each kind nameable from the small black silhouettes (visual-evaluation test 1).

### `d.tribes.recolour`
- **Shows:** that the tribe element alone changes between tribes; see [tribe-colour.md](../../../../specifications/tribe-colour.md)
- **Aspect / size:** as the attached image
- **Builds on:** approved `d.unit.brave.turnaround`, `d.unit.shaman.turnaround`, `d.building.hut`
- **Attach:** one of those approved images (edit); run three times per image: red, yellow, green
- **Prompt:**

  ```
  Edit the attached image: change only the flat blue parts to flat saturated red #E62619, keeping their light and shadow. Keep everything else identical: shapes, other colours, background.
  ```
  (then yellow #F2D926, then green #33BF33)

- **Check:** only the tribe element changed; each colour still reads at small size and against the terrain colours; save as `d_tribes_recolour_<subject>_<colour>_v<nn>.png`.

## Step 5 — Mixed scene

Terrain, village and people together from the game camera, no magic: the coherence check.

### `d.env.overview`
- **Shows:** the mixed scene: approved terrain, village and people together from the game camera (the coherence check)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.env.empty`, `d.building.hut.sizes`, `d.building.warrior`, `d.unit.lineup`
- **Attach:** those approved images (combine)
- **Prompt:**

  ```
  A new image, not an edit, combining the attached approved landscape, buildings and characters: a wide landscape seen from a high strategy-game camera, about 50 degrees down: a high windswept plateau of long sage grass combed in one direction, indigo sinkhole lakes, pale wind-carved limestone pillars with round holes, groves of leaning vanewood trees. A small village of the attached buildings (huts of three sizes, one training hut) with their rotors and guy ropes, the characters of the attached lineup, small and in their tribe colour among villagers, streamers flying downwind, a few trees being cut, logs piled. No spell, no magic. Low-polygon faceted models, chunky-pixel textures, blob shadows; calm detail so the people stand out.
  ```

- **Check:** units read against the ground; tribe colour stands out; people small next to huts; no magic; no resources other than wood.

### `d.env.overview.text`
- **Shows:** the whole direction in one image, text only: a quick check, not a replacement for the steps
- **Aspect / size:** 16:9, largest offered
- **Builds on:** Universe A's and B's lessons ([../../universe-a/prompts/lessons.md](../../universe-a/prompts/lessons.md), [../../universe-b/prompts/lessons.md](../../universe-b/prompts/lessons.md)) and D's ([lessons.md](lessons.md)): v02 after v01 came out medieval and painted
- **Attach:** none
- **Prompt:** complete as below (preamble and avoid list included, do not add them again)

  ```
  A 3D render from an original strategy game made with a late-1990s real-time 3D engine, not concept art, not a painting or illustration: very low-polygon models where every flat triangle face is visible, flat-shaded facets, tiny 64 x 64 pixel textures stretched over the faces so each texel shows as a visible square (nearest-neighbour, no smoothing), simple vertex lighting, a 256-colour palette with ordered dithering, round dark blob shadows under people, jagged unsmoothed edges, a little pale distance fog. Chunky low-poly people about four and a half heads tall, with big hands and simple blocky faces. Palette: comb-grass sage, deep sward green, vanewood bark brown, hoodoo bone, hoodoo shadow, umber soil, lake indigo, wind-foam grey, reed ochre, dusk rust; sprite cyan and flare white glows are reserved for spells: do not use them anywhere else. Invented stone-age culture of wind-weavers on a high plateau where the wind never stops, nothing medieval: no stone buildings, no planks, no metal. Everything they build is woven from reed and cloth over bent poles, rounded and soft-edged, tied down with ropes to stone pegs, and topped with a cloth wind rotor spinning on a vertical post; long cloth streamers fly downwind from every person and roof. No magic, spell effects or magical light unless the prompt asks for a spell.

  A wide view of a tribal village on a high windswept plateau, seen from a high strategy-game camera about 50 degrees down, far enough that people are small next to the huts. Terrain: long sage grass combed flat in one direction by the wind, deep indigo lakes in round sinkholes with wind-streaked foam, tall pale limestone pillars and arches carved by the wind and pierced with round holes, groves of vanewood trees with thin bent trunks and flat fan-shaped crowns, all leaning the same way downwind. Calm, low-contrast ground so people and buildings stand out.

  Buildings, all standing directly on the ground, each with exactly one door at ground level in the middle of its front wall and open ground in front of that door, guy ropes to stone pegs only at the sides and back, each with a flat-blue woven band around the wall and a cloth wind rotor on a vertical post on the roof with flat-blue sails:
  - three family huts of three sizes: a single low round drum of woven reed with a low smooth woven dome roof, not a straw cone; two drums joined; three drums joined with a log pile beside them;
  - a warrior training hall: an oval woven hall with a low domed roof, padded reed practice posts beside it, not blocking the door;
  - a temple: a tall round woven hall on a ring of bent posts, on the ground with no platform or steps, crowned by a great rotor of eight flat-blue sails with streamers;
  - a guard tower: a tall tapering stack of woven reed drums, each narrower than the one below, built solid from the ground, its door at its foot, braced with ropes, a bone whistle at the top, not a stone castle turret;
  - a boat hut: a low oval woven shed with a domed roof standing on a lake shore, its door and floor on land, a short pole jetty into the water, a crescent-shaped boat of bundled reeds with a kite-shaped flat-blue sail beside it.

  People, small at this distance, chunky (about four and a half heads tall), every one of them wearing large areas of flat saturated blue and long blue cloth streamers flying downwind:
  - braves, all of them including the woodcutters, in cord-bound reed-ochre tunics with a blue shoulder wrap and two blue streamers, woven reed caps: two cutting a vanewood tree with stone axes on wooden hafts, one carrying logs on his shoulder, one walking into a hut through its door;
  - a warrior, the broadest figure, layered reed-mat armour, no helmet but a tall stiff woven crest in his hair, a big round shield built like a wind rotor with blue sail segments, a heavy wooden staff-club, a blue sash, nothing like a knight;
  - a fire warrior, lean, blue kilt, long blue streamers from both wrists, no weapon of any kind, a small chunky orange flame with a white core above each open palm;
  - a preacher in a long blue robe with a deep sail-like hood, a crown of hollow bone chimes, a tall pierced whistle staff;
  - a spy, crouched, wrapped in sage cloth with grass tufts tied on, a hood with a blue lining, short blue tassels;
  - in the foreground, clearly visible and slightly larger than the others, the shaman, a young slender woman, long dark hair blown sideways, a pale carved wooden half-mask covering only brow and eyes, her mouth and chin clearly visible, a fan of upright feathers and small kite-shaped cloth vanes with blue tips standing above her head (not a headband or a bonnet trailing down her back), a long blue sail-cloak, a staff topped with a small cloth rotor that does not glow.

  No spell, no magic effect anywhere in the image.

  Avoid: painting, concept-art illustration, brush strokes, modern high-resolution textures, smooth high-polygon models, soft shadows, bloom, depth of field, photorealism, 2D pixel-art sprites drawn by hand, voxels, a modern low-poly indie look with smooth gradients, anything medieval: castles, towers with battlements or crenellations, cannons, knights, helmets, plate or chain armour, timber-framed or plank walls, barns, barrels, crates, square sails, plank-built boats, metal axes or blades, straw thatch cones; ladders, raised doors, buildings on stilts or legs, ropes or pegs in front of doors, Dutch or European windmills with four arms, strings of small flags, prayer flags, real-world sacred designs or dress, feather war bonnets, a full-face mask on the shaman, weapons in the fire warrior's hands, magenta or pink, cyan anywhere outside spells, gold coins, food stores, stone blocks as resources, logos, text, watermarks, any existing game's characters, interface or style.
  ```

- **Check:** a low-poly 3D look with chunky pixels, not a modern render and not 2D pixel art; blue on every person; all seven kinds and the Shaman told apart; tower and boat hut present; doors at ground level, nothing in front; no magic beyond the fire warrior's flames.

## Step 6 — Magic and UI

Last, against the finished scene: a spell must be the loudest thing on screen.

### `d.spell.earthquake`
- **Shows:** the Earthquake spell as four separate keyframes
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.env.overview`
- **Attach:** none
- **Prompt:**

  ```
  Four separate panels side by side, each with a thin border, showing four moments of a magic spell effect, low-polygon faceted with chunky-pixel textures, each panel the same high strategy-game camera over a small patch of the approved terrain with two huts and a few people: (1) the wind drops, all streamers hang still, a ring of sprite-cyan pixel sparks circles on the ground; (2) the ground cracks into jagged faceted plates along seams of light that cycle in bands from white to cyan like a palette animation; (3) the plates tilt and drop, a hut sinks and tilts, its rotor snaps, people tumble, the area no wider than four huts; (4) the light is gone, the ground left lower and broken into steps of bare limestone, the wind and streamers back. Additive glow sprites with hard pixel edges.
  ```

- **Check:** four distinct moments, not merged into one; sized against huts and people; the loudest thing; nothing else glows.

### `d.spell.earthquake.scene`
- **Shows:** the Earthquake spell inside the approved mixed scene
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.env.overview`
- **Attach:** the approved `d.env.overview` (edit)
- **Prompt:**

  ```
  Edit the attached image: add only one magic spell effect, an earthquake: an area no wider than four huts at the village edge where the ground breaks into jagged faceted plates along seams of sprite-cyan light with white-hot cores, square pixel dust puffs, a hut tilting with its rotor snapped, two small people tumbling, the streamers near it hanging still. Keep everything else in the image identical.
  ```

- **Check:** the spell is the loudest thing in the scene and stays readable at this distance; nothing else changed.

### `d.spell.sheet`
- **Shows:** small thumbnails of several spells in the same language
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.spell.earthquake`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of eight small magic effect thumbnails on dark neutral tiles, low-polygon with chunky-pixel textures, same visual language as the approved Earthquake keyframes: lightning strike, insect swarm, whirlwind, firestorm, swamp, land bridge rising, earthquake crack, conversion of a person. Sprite cyan and flare white additive glow sprites with hard pixel edges, bands of light cycling colour like a palette animation, star-shaped flares; in each, the wind stops and streamers hang still.
  ```

- **Check:** each spell distinct from the others by shape, not only colour.

### `d.ui.panel`
- **Shows:** the game side panel and a few spell icons
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `d.palette.card`, `d.spell.sheet`
- **Attach:** none
- **Prompt:**

  ```
  A strategy-game interface mock-up in late-1990s style: a vertical side panel with a small round map, a grid of spell icons, a row of building icons, a mana bar, follower counts by kind, over a blurred game view. Chunky bevelled buttons of woven reed texture with a pixel-noise grain, a small crisp bitmap pixel font, 16-colour pixel icons, flat-blue cloth tabs with short streamers.
  ```

- **Check:** icons readable at 32-48 px; tribe colour on tabs only; text legible.

## Step 7 — Master board (assembled, not generated)

Assemble `d_board_master_v<nn>.png` in any layout tool from approved images only, and list each one in its sidecar
(see [../board/README.md](../board/README.md)). It must show: the empty terrain or the mixed scene, Brave, Warrior,
Fire Warrior and Shaman (the lineup), at least three buildings (the three hut sizes count as one), one spell, the
palette and material cards. No new generation at this step: if a piece is missing, go back to its step.

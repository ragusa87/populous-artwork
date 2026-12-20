# Universe E — Mycelia: Nano Banana prompts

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
Original game art for an original tribal god game: a 3D render of a miniature diorama of matte hand-sculpted and hand-painted resin figures and sets, photographed from above in soft warm light, not a painting or illustration, no outlines, nothing shiny. Toy-like readable volumes, soft rounded shapes. Palette: moss olive, deep moss, cave umber, basalt, spore cream, ochre cap, terracotta gill, dull amber resin, mineral teal water, deep pool; a dim teal glow only on small plants in the shade of the terrain; bright white light and bright teal glow are reserved for spells: do not use them anywhere else. The setting is a sunken world: a vast cavern whose roof fell in long ago, open to the sky, warm daylight pouring in, its broken rim of amber stalactites and dark basalt walls far away on the horizon. Invented culture of humans who grow their homes: a frame of timber ribs over which a giant puffball or bracket fungus hardens into a shell, sealed with dull amber resin. Buildings, people, trees and windows never glow. No magic, spell effects or magical light unless the prompt asks for a spell.
```

## Negative list

```
Avoid: painting, illustration, outlines, glowing buildings, glowing windows, glowing people, glowing staffs or trees, neon, metal, brass, glass, porcelain, steampunk, elves, orcs, monsters, fire elementals, crystal palaces, church or religious vestments, mitres, antlers on the shaman, horror, rot, slime, insects on people, a closed cave ceiling over the scene, stairs, steps, plinths with steps, porches, raised doors, buildings on stilts or legs, fences or walls in front of doors, weapons in the fire warrior's hands, a full-face mask on the shaman, feather war bonnets, magenta or pink, gold coins, food stores, stone blocks as resources, logos, text, watermarks, any existing game's characters or style.
```

## Step 1 — Palette and materials

Fixes the colours every later image follows, including the colours reserved for magic.

### `e.palette.card`
- **Shows:** the 12 named colours as painted swatches with small material hints
- **Aspect / size:** 1:1, 1024 px or more
- **Builds on:** none
- **Attach:** none
- **Prompt:**

  ```
  A colour palette card: twelve large rounded swatches in a 4 x 3 grid, each a small matte sculpted tile, in these colours: moss olive #6E7A3A, deep moss #48552C, cave umber #5A4232, basalt #3B3A40, spore cream #E8DCC0, ochre cap #C98B3E, terracotta gill #B0613A, amber resin #B9842E, mineral teal #2E8C8A, deep pool #1D4E57, shade glow #5FD6C2, sporelight white #FFFFFF. Plain background, no text other than tiny hex labels.
  ```

- **Check:** colours close to the README's HEX values (sample them).

### `e.material.card`
- **Shows:** wood, building walls/roofs, cloth, and the universe's special materials
- **Aspect / size:** 4:3, 1024 px or more
- **Builds on:** approved `e.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A material sample sheet of six square tiles, evenly lit, seen flat: spore-pine timber ribs lashed with fibre; a hardened puffball fungus shell, matte cream; a bracket-fungus shelf, ochre with terracotta gills; dull amber resin seal; dyed mycelium felt with a flat-blue panel; basalt and bone.
  ```

- **Check:** materials match section 5 of the README; no metal unless listed.

## Step 2 — Terrain

Most of the screen is terrain: it is the background every later step is judged against.

### `e.terrain.bands`
- **Shows:** the terrain height ramp, cliffs and water as the engine needs them
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A top-down terrain study, straight down from above, flat even light: a smooth slope from deep water up to the highest ground, showing in order: deep pool, teal mineral river water, a pale mineral rim, cave umber soil, moss olive, deep moss, ochre lichen, dark basalt; cliffs as stepped basalt shelves with white mineral streaks and moss on their lips; soft patches of moss and tiny caps as surface detail, with scattered dim teal dots in the shaded hollows only. A steep cliff cut across the slope shows the cliff colouring. No buildings, no people.
  ```

- **Check:** bands blend without mud; calm detail; usable as a reference for the height x brightness ramp.

### `e.env.empty`
- **Shows:** the terrain alone from the game camera: the background everything else is judged against
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.terrain.bands`, `e.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  A wide empty landscape seen from a high strategy-game camera, about 50 degrees down: the floor of a vast sunken cavern open to the sky, warm daylight pouring down, mossy basalt shelves, a winding teal mineral river with pale rims, groves of spore-pines (tall stems with stacked flat caps) and gnarled amber oaks, a few giant mushrooms, the broken rim of amber stalactites and dark basalt walls far away on the horizon. Small caps in the shade give off a dim teal glow. No buildings, no people, only terrain, water and trees. Calm, low-contrast ground so that small figures and huts would stand out on it.
  ```

- **Check:** calm enough to be a background; bands and cliffs match the terrain study; the sky open above; only small plants glow, dimly.

## Step 3 — Buildings and landmarks

The hut in its three sizes first, then the other buildings (the totems and the vault included), the construction and damage states, the landmarks. One building per image, plain light background. Its tribe element (see the universe README "Tribe colour") in flat saturated blue, visible from every side.

### `e.building.hut`
- **Shows:** the Hut (small, medium, large): shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a primitive tribal hut (small, medium, large) in a village: a round puffball-shaped dome of hardened matte cream fungus shell grown over spore-pine timber ribs, seams sealed with dull amber resin, a flat-blue felt band around the wall and a flat-blue banner on top, dark windows that do not glow. The medium and large versions are two and three domes joined side by side on the ground. One door at ground level, in the middle of the front wall, framed in dull amber resin with a felt curtain, open ground in front of it, no steps. Show front, three-quarter and top views, and a row of three construction stages: bare timber ribs, the shell half grown, complete. Wood is the only building material gathered.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `e.building.hut.sizes`
- **Shows:** the three hut sizes (small, medium, large) as one home growing; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Three family huts side by side, same scale, seen from a high strategy-game camera: small, a single puffball dome of cream fungus shell; medium, two domes joined; large, three domes joined with a log pile beside them. Each with a flat-blue felt band around the wall and a flat-blue banner on top, dark windows that do not glow. One door at ground level, in the middle of the front wall, framed in dull amber resin with a felt curtain, open ground in front of it, no steps. Plain light background.
  ```

- **Check:** sizes obvious at small scale; growth reads as the same home, not three different buildings.

### `e.building.warrior`
- **Shows:** the Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`, `e.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a warrior training hut: an oval hall of timber posts and shell walls roofed by one great ochre bracket-fungus shelf, a flat-blue felt band around the wall and a flat-blue banner on top, dark windows that do not glow. padded posts beside it, not blocking the door. One door at ground level, in the middle of the front wall, framed in dull amber resin with a felt curtain, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `e.building.temple`
- **Shows:** the Temple: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`, `e.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a temple: a tall round hall of cream fungus shell under a honeycomb dome shaped like a morel, on timber ribs, standing directly on the ground, no platform, no steps, a flat-blue felt band around the wall and a flat-blue banner on top, dark windows that do not glow. One door at ground level, in the middle of the front wall, framed in dull amber resin with a felt curtain, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `e.building.firewarrior`
- **Shows:** the Fire Warrior Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`, `e.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a fire warrior training hut: a squat dome of dark basalt and resin with a chimney cap, a small ember pit beside the door, a flat-blue felt band around the wall and a flat-blue banner on top, dark windows that do not glow. One door at ground level, in the middle of the front wall, framed in dull amber resin with a felt curtain, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `e.building.spy`
- **Shows:** the Spy Training Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`, `e.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a spy training hut: a low shell dome hidden under a fallen giant mushroom cap, moss hanging over it, a flat-blue felt band around the wall and a flat-blue banner on top, dark windows that do not glow. One door at ground level, in the middle of the front wall, framed in dull amber resin with a felt curtain, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `e.building.tower`
- **Shows:** the Guard Tower: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`, `e.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a guard tower: a tall solid stalk of stacked ochre bracket-fungus shelves around a timber core, built from the ground, its door at its foot, a lookout cap at the top, no ladder, no outside stairs, a flat-blue felt band around the wall and a flat-blue banner on top, dark windows that do not glow. One door at ground level, in the middle of the front wall, framed in dull amber resin with a felt curtain, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `e.building.boat`
- **Shows:** the Boat Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`, `e.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a boat hut: a long shell shed standing on the river shore, its door and floor on land, a short timber jetty into the water, boats made of hollowed giant caps beside it, a flat-blue felt band around the wall and a flat-blue banner on top, dark windows that do not glow. One door at ground level, in the middle of the front wall, framed in dull amber resin with a felt curtain, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `e.building.balloon`
- **Shows:** the Balloon Hut: shape, materials, function, construction stages
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`, `e.building.hut`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a balloon hut: a round shell workshop on the ground with no roof, open to the sky, a balloon made of a dried puffball skin with flat-blue felt panels being made inside it, ready to rise out through the open top, a flat-blue felt band around the wall and a flat-blue banner on its rim, dark windows that do not glow. One door at ground level, in the middle of the front wall, framed in dull amber resin with a felt curtain, open ground in front of it, no steps. Show front, three-quarter and top views.
  ```

- **Check:** practical, not a ruin or a monument; one ground-level door in the middle of the front wall; function guessable.

### `e.building.totems`
- **Shows:** the four totem looks and their states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of four tribal totems, three-quarter view, each standing on the ground with a clear ring of open ground all round it, plain light background: the shaman's totem, a stack of flat basalt caps slightly out of line, beside it the same stack settled straight; the stone head, a round basalt head with a cap-like brow (not a long-faced island statue), shown nodding forward; the totem pole, a spore-pine pole of stacked carved caps; the death totem, a black basalt spike streaked with terracotta. Nothing glows.
  ```

- **Check:** the four looks distinct at small size; a clear ring of ground for the people praying; looks fine half buried.


### `e.building.vault`
- **Shows:** the vault of knowledge in its four states; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`
- **Attach:** none
- **Prompt:**

  ```
  Building design sheet for a vault of knowledge: an ancient mound of dark basalt crusted with old dull amber, older than the village, a stone door in the middle of the front wall at ground level that slides up, a crown of stone caps on top. Two states side by side: fresh, the door open and the caps raised; spent, the door closed and the caps folded down. Show front and three-quarter views. Nothing glows.
  ```

- **Check:** fresh and spent clearly different from far away; the door slides, centred on the front at ground level; the vault looks older than the village.


### `e.building.states`
- **Shows:** one building through every state of the wood mechanic; see [building-states.md](../../../../specifications/building-states.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.building.warrior`
- **Attach:** none
- **Prompt:**

  ```
  A state sheet of one training hut from the reference, three-quarter view from a high strategy-game camera, in two rows. Top row, being built, left to right: a marked outline of pegs and cords on flattened ground with a small pile of logs by the door; bare timber ribs; the fungus shell starting to grow over them; shell half grown; almost finished, resin seams; complete with its flat-blue band and banner. Bottom row, the same building: damaged back to the half-built stage, with cracked and broken shell, snapped ribs, scorch marks and a puff of dark smoke; burning, with a fire at the door and smoke over the roof; destroyed, only a dark charred patch of ashes on the ground. Plain light background.
  ```

- **Check:** the damaged stage is the same shape as the matching construction stage but clearly hurt; parts are added in a clear order.

### `e.building.attack`
- **Shows:** a hut attacked and destroyed from inside; see [building-states.md](../../../../specifications/building-states.md) section 4
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.building.hut`, `e.unit.warrior.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  A sequence of four separate panels side by side, each with a thin border, the same high strategy-game camera on the same small puffball-dome hut with one door at ground level and open ground in front of it: (1) a broad warrior in fungus-plate armour with a red cap-hat hacks at the door with a timber club while three villagers in blue cap-hats rush out of the door to fight him on the ground in front of it; (2) the warrior alone inside, the hut shaking and squashed sideways as if punched from within, spores and dust bursting from the shell; (3) parts of the shell gone, the warrior clearly visible inside standing on the ground, hacking; (4) the hut gone, a dark charred patch of ashes on the ground where it stood, the warrior standing on it.
  ```

- **Check:** door at ground level with open ground in front; the attacker visible inside once walls are gone; no ladder, no stilts; ashes left.

### `e.landmark.site`
- **Shows:** the reincarnation site, the tribe's home where the Shaman is reborn; see [landmarks.md](../../../../specifications/landmarks.md)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sacred tribal home site seen from a high strategy-game camera: eight basalt standing stones, each with a flat-blue band, in a fairy-ring octagon on levelled moss around an empty centre, all facing the centre, the young masked shaman standing in the middle. Beside it, three small frames of one stone rising out of the ground with a burst of dust and moss at the ground line. Plain light background around the scene.
  ```

- **Check:** 8 stones, empty centre, tribe colour strong; reads as "home" from far away.

### `e.landmark.set`
- **Shows:** every landmark together (site, four totems, vault, obelisk, campfire) for the master board
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.material.card`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of all the ritual landmarks of the same tribal world, three-quarter view, plain light background: the reincarnation site, eight basalt stones with flat-blue bands in a fairy-ring octagon on levelled moss; the shaman's totem, stacked flat basalt caps slightly out of line; the stone head, a round basalt head with a cap-like brow (not a long-faced island statue); the totem pole, a spore-pine pole of stacked carved caps; the death totem, a black basalt spike streaked with terracotta; the vault of knowledge, an ancient basalt mound crusted with old amber, a sliding stone door and a crown of stone caps; an obelisk, a fallen amber stalactite set upright; a campfire, a basalt ring with crossed logs. Nothing glows.
  ```

- **Check:** older and stranger than the village, but same materials and shape language.

## Step 4 — Units

One turnaround per kind: front, side, back (and 3/4), full body, A-pose, same scale, plain light-grey background, even light, no shadow. Tribe-coloured parts in **flat saturated blue** (recoloured later). Brave and Shaman first; their approved sheets fix the proportions the other four follow.

### `e.unit.brave.turnaround`
- **Shows:** the Brave: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `e.palette.card`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a matte hand-sculpted miniature figure, of the brave: a humble young man, about five heads tall, slightly large hands, a moss-felt tunic, a wide flat cap-hat of flat-blue felt and a flat-blue sash, bare feet, empty hands. Plain light-grey background, even flat lighting. Nothing glows.
  ```

- **Check:** silhouette distinct from the other five kinds at small size; the blue cap-hat reads from above.

### `e.unit.shaman.turnaround`
- **Shows:** the Shaman: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** `references/existing-concepts/shaman-preferred.png` (when present)
- **Attach:** `references/existing-concepts/shaman-preferred.png` when present (combine: a new turnaround of that character in this universe's style)
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a matte hand-sculpted miniature figure, of the shaman: a young woman, slender, long dark hair, a half-mask of pale bracket-fungus shell covering only brow, eyes and cheekbones, leaving the mouth and chin visible; an upright crest of long feathers and fern fronds standing above her head (not a headband, not a bonnet trailing down her back, no antlers); a long flat-blue felt cloak over a cream dress; a spore-pine staff topped with a lump of dull amber resin. The most distinctive figure of the tribe. Plain light-grey background, even flat lighting. Nothing glows.
  ```

- **Check:** half-mask (mouth and chin visible), upright feather crest, young and feminine; not a full-face mask; no antlers; the staff does not glow.

### `e.unit.warrior.turnaround`
- **Shows:** the Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `e.unit.brave.turnaround`, `e.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a matte hand-sculpted miniature figure, of the warrior: a broad human fighter (not an orc or a monster), armour of hardened ochre bracket-fungus plates over felt, a big round shield made of a fungus cap with a flat-blue rim, a heavy spore-pine club, a wide flat-blue felt cap-hat. No metal. Plain light-grey background, even flat lighting. Nothing glows.
  ```

- **Check:** the widest silhouette with the round cap shield; human, not an orc; no metal.

### `e.unit.firewarrior.turnaround`
- **Shows:** the Fire Warrior: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `e.unit.brave.turnaround`, `e.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a matte hand-sculpted miniature figure, of the fire warrior: a lean human with normal skin and hair (not a fire creature), ember-moss wraps, a flat-blue sash and wrist bands, a flat-blue felt cap-hat. No weapon of any kind: a small flame above each open palm. Plain light-grey background, even flat lighting. Nothing glows.
  ```

- **Check:** no weapon at all; flames above open hands; a human, not a fire creature.

### `e.unit.preacher.turnaround`
- **Shows:** the Preacher: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `e.unit.brave.turnaround`, `e.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a matte hand-sculpted miniature figure, of the preacher: a calm tall figure in a long flat-blue felt robe, a tall honeycomb hood shaped like a morel mushroom, a staff hung with dried caps that rattle. No mitre, no church vestments. Plain light-grey background, even flat lighting. Nothing glows.
  ```

- **Check:** silhouette distinct from the other five kinds at small size; the blue cap-hat reads from above.

### `e.unit.spy.turnaround`
- **Shows:** the Spy: silhouette, clothing, equipment
- **Aspect / size:** 16:9 or 3:2, largest offered
- **Builds on:** approved `e.unit.brave.turnaround`, `e.unit.shaman.turnaround`
- **Attach:** none
- **Prompt:**

  ```
  Character turnaround sheet, front, side, back and three-quarter views, full body, A-pose, as a matte hand-sculpted miniature figure, of the spy: a crouched figure in a cloak of moss and lichen, a deep hood lined in flat blue, face in shadow, a small bone knife. Plain light-grey background, even flat lighting. Nothing glows.
  ```

- **Check:** reads as a sneaky figure, not as a moss heap, at small size; the blue lining shows.

### `e.unit.lineup`
- **Shows:** the six kinds side by side, then tiny, for the silhouette test
- **Aspect / size:** 16:9, largest offered
- **Builds on:** the six selected turnarounds
- **Attach:** the six approved turnarounds (combine)
- **Prompt:**

  ```
  A new image, not an edit: six characters standing side by side in front view at the same scale, in this order: worker, warrior, fire warrior, preacher, spy, shaman, matching the reference sheets exactly. Below them, the same six repeated very small (as seen in a strategy game from above, about 34 pixels tall) and again as solid black silhouettes. Background: a strip of the approved terrain's main colours, to test them against the ground.
  ```

- **Check:** each kind nameable from the small black silhouettes (visual-evaluation test 1).

### `e.tribes.recolour`
- **Shows:** that the tribe element alone changes between tribes; see [tribe-colour.md](../../../../specifications/tribe-colour.md)
- **Aspect / size:** as the attached image
- **Builds on:** approved `e.unit.brave.turnaround`, `e.unit.shaman.turnaround`, `e.building.hut`
- **Attach:** one of those approved images (edit); run three times per image: red, yellow, green
- **Prompt:**

  ```
  Edit the attached image: change only the flat blue parts to flat saturated red #E62619, keeping their light and shadow. Keep everything else identical: shapes, other colours, background.
  ```
  (then yellow #F2D926, then green #33BF33)

- **Check:** only the tribe element changed; each colour still reads at small size and against the terrain colours; save as `e_tribes_recolour_<subject>_<colour>_v<nn>.png`.

## Step 5 — Mixed scene

Terrain, village and people together from the game camera, no magic: the coherence check.

### `e.env.overview`
- **Shows:** the mixed scene: approved terrain, village and people together from the game camera (the coherence check)
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.env.empty`, `e.building.hut.sizes`, `e.building.warrior`, `e.unit.lineup`
- **Attach:** those approved images (combine)
- **Prompt:**

  ```
  A new image, not an edit, combining the attached approved landscape, buildings and characters: a wide landscape seen from a high strategy-game camera, about 50 degrees down: the floor of a vast sunken cavern open to the sky, mossy basalt shelves, a teal mineral river, spore-pines and amber oaks, the broken stalactite rim far away. A small village of the attached buildings (huts of three sizes, one training hut), the characters of the attached lineup, small and in their tribe colour among villagers, a few trees being cut, logs piled. No spell, no magic; only small terrain plants glow dimly in the shade.
  ```

- **Check:** units read against the ground; tribe colour stands out; people small next to huts; no magic; no resources other than wood.

### `e.env.overview.text`
- **Shows:** the whole direction in one image, text only: a quick check, not a replacement for the steps
- **Aspect / size:** 16:9, largest offered
- **Builds on:** the lessons of A, B and D (`../../universe-*/prompts/lessons.md`) and E's own ([lessons.md](lessons.md))
- **Attach:** none, and in a **new conversation** (a follow-up in another universe's conversation keeps its layout)
- **Prompt:** complete as below (preamble and avoid list included, do not add them again)

  ```
  Original game art for an original tribal god game: a 3D render of a miniature diorama of matte hand-sculpted and hand-painted resin figures and sets, photographed from above in soft warm light, not a painting or illustration, no outlines, nothing shiny. Toy-like readable volumes, soft rounded shapes. Palette: moss olive, deep moss, cave umber, basalt, spore cream, ochre cap, terracotta gill, dull amber resin, mineral teal water, deep pool; a dim teal glow only on small plants in the shade of the terrain; bright white light and bright teal glow are reserved for spells: do not use them anywhere else. The setting is a sunken world: a vast cavern whose roof fell in long ago, open to the sky, warm daylight pouring in, its broken rim of amber stalactites and dark basalt walls far away on the horizon. Invented culture of humans who grow their homes: a frame of timber ribs over which a giant puffball or bracket fungus hardens into a shell, sealed with dull amber resin. Buildings, people, trees and windows never glow. No magic, spell effects or magical light unless the prompt asks for a spell.

  A wide view of a tribal village on the floor of a vast sunken cavern open to the sky, seen from a high strategy-game camera about 50 degrees down, far enough that people are small next to the huts. Warm daylight pours down from the open sky; the broken rim of amber stalactites and dark basalt walls is far away on the horizon. Terrain: mossy olive ground on low basalt shelves, a winding teal mineral river with pale mineral rims, groves of spore-pines (tall timber stems topped with stacked flat caps) and gnarled amber oaks, a few giant mushrooms, tiny caps in the shade with a dim teal glow. Calm, low-contrast ground so people and buildings stand out.

  Buildings, all standing directly on the ground with no steps, plinths or porches, each with exactly one door at ground level in the middle of its front wall, framed in dull amber resin with a felt curtain and open ground in front of it, each with a flat-blue felt band around the wall and a flat-blue banner on top, dark windows that do not glow:
  - three family huts of three sizes: a single round puffball-shaped dome of matte cream fungus shell grown over timber ribs, seams sealed with dull amber resin; two domes joined; three domes joined with a log pile beside them;
  - a warrior training hall: an oval hall roofed by one great ochre bracket-fungus shelf on timber posts, padded posts beside it, not blocking the door;
  - a temple: a tall round hall of cream fungus shell under a honeycomb dome shaped like a morel, standing on the ground;
  - a guard tower: a tall solid stalk of stacked ochre bracket-fungus shelves around a timber core, its door at its foot, a lookout cap at the top;
  - a boat hut: a long shell shed standing on the river shore, its door and floor on land, a short timber jetty into the water, a boat made of a hollowed giant cap beside it.

  People, small at this distance, human, about five heads tall, every one of them wearing a wide flat cap-hat of flat saturated blue felt that reads from above, plus a blue garment:
  - braves in moss-felt tunics with a blue sash: two cutting a spore-pine with bone-headed axes, one carrying timber logs on his shoulder, one walking into a hut through its door;
  - a warrior, the broadest figure, a human (not an orc), armour of hardened ochre bracket-fungus plates, a round shield made of a fungus cap with a blue rim, a heavy timber club;
  - a fire warrior, a lean human with normal skin and hair, ember-moss wraps, blue sash and wrist bands, no weapon of any kind, a small flame above each open palm;
  - a preacher in a long blue felt robe and a tall honeycomb hood shaped like a morel, a staff hung with dried caps, no mitre;
  - a spy, crouched in a cloak of moss and lichen, a hood lined in blue;
  - in the foreground, clearly visible and slightly larger than the others, the shaman, a young slender woman, long dark hair, a half-mask of pale bracket-fungus shell covering only brow, eyes and cheekbones, her mouth and chin clearly visible, an upright crest of long feathers and fern fronds above her head (no antlers, not a headband or a bonnet), a long blue felt cloak, a spore-pine staff topped with a lump of dull amber resin that does not glow.

  No spell, no magic effect anywhere in the image.

  Avoid: painting, illustration, outlines, glowing buildings, glowing windows, glowing people, glowing staffs or trees, neon, metal, brass, glass, porcelain, steampunk, elves, orcs, monsters, fire elementals, crystal palaces, church or religious vestments, mitres, antlers on the shaman, horror, rot, slime, insects on people, a closed cave ceiling over the scene, stairs, steps, plinths with steps, porches, raised doors, buildings on stilts or legs, fences or walls in front of doors, weapons in the fire warrior's hands, a full-face mask on the shaman, feather war bonnets, magenta or pink, gold coins, food stores, stone blocks as resources, logos, text, watermarks, any existing game's characters or style.
  ```

- **Check:** a matte 3D miniature, not a painting; nothing glows but small terrain plants; the sky open above; blue cap-hats on every person; all seven kinds and the Shaman told apart (human warrior and fire warrior, no mitre, no antlers); three hut sizes as domes; tower, temple and boat hut; doors centred at ground level with no steps; no magic beyond the fire warrior's flames.

## Step 6 — Magic and UI

Last, against the finished scene: a spell must be the loudest thing on screen.

### `e.spell.swamp`
- **Shows:** the Swamp spell as four separate keyframes
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.env.overview`
- **Attach:** none
- **Prompt:**

  ```
  Four separate panels side by side, each with a thin border, showing four moments of a magic spell effect, each panel the same high strategy-game camera over a small patch of the approved terrain with a hut and a few people: (1) lines of bright teal glow race through the ground from the caster like roots; (2) they meet in a ring no wider than three huts and flare white at the centre; (3) inside the ring the ground softens into a teal-black bog of bursting glowing spore bubbles, people sinking to the knees; (4) the glow dims, a dark wet moss patch remains. Bright and moving, white cores.
  ```

- **Check:** four distinct moments, not merged into one; sized against huts and people; the loudest thing; nothing else glows.

### `e.spell.swamp.scene`
- **Shows:** the Swamp spell inside the approved mixed scene
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.env.overview`
- **Attach:** the approved `e.env.overview` (edit)
- **Prompt:**

  ```
  Edit the attached image: add only one magic spell effect, a swamp: lines of bright teal glow racing through the ground into a ring no wider than three huts at the village edge, inside it a teal-black bog of bursting glowing spore bubbles with white cores, two small people sinking to the knees. Keep everything else in the image identical.
  ```

- **Check:** the spell is the loudest thing in the scene and stays readable at this distance; nothing else changed.

### `e.spell.sheet`
- **Shows:** small thumbnails of several spells in the same language
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.spell.swamp`
- **Attach:** none
- **Prompt:**

  ```
  A sheet of eight small magic effect thumbnails on dark neutral tiles, same visual language as the approved Swamp keyframes: lightning strike, insect swarm, whirlwind, firestorm, swamp, land bridge rising, earthquake crack, conversion of a person. Each starts from glowing teal root lines in the ground and flares white-cored, with spore clouds and drifting motes.
  ```

- **Check:** each spell distinct from the others by shape, not only colour.

### `e.ui.panel`
- **Shows:** the game side panel and a few spell icons
- **Aspect / size:** 16:9, largest offered
- **Builds on:** approved `e.palette.card`, `e.spell.sheet`
- **Attach:** none
- **Prompt:**

  ```
  A strategy-game interface mock-up: a vertical side panel with a small round map, a grid of spell icons, a row of building icons, a mana bar, follower counts by kind, over a blurred game view. Matte fungus-shell panels with dull amber resin edges, felt-textured tabs in flat blue, rounded friendly lettering, carved-cap pictogram icons.
  ```

- **Check:** icons readable at 32-48 px; tribe colour on tabs only; text legible.

## Step 7 — Master board (assembled, not generated)

Assemble `e_board_master_v<nn>.png` in any layout tool from approved images only, and list each one in its sidecar
(see [../board/README.md](../board/README.md)). It must show: the empty terrain or the mixed scene, Brave, Warrior,
Fire Warrior and Shaman (the lineup), at least three buildings (the three hut sizes count as one), one spell, the
palette and material cards. No new generation at this step: if a piece is missing, go back to its step.

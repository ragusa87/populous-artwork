# Universe H — Cascade: prompts (ChatGPT and Nano Banana)

The direction these prompts serve: [../README.md](../README.md). H started from ChatGPT's image generation, not Nano
Banana: record the tool and model in each sidecar. One short prompt, as in Universe G (its lessons:
[../../universe-g/prompts/lessons.md](../../universe-g/prompts/lessons.md)); step prompts only if H goes on.
Send each prompt in a **new conversation**, nothing attached.

### `h.env.overview.original`
- **Shows:** the prompt the owner received from ChatGPT, as sent for v01 (kept as history, not to reuse as is)
- **Prompt:**

  ```
  A bright, painterly high-fantasy RTS game world viewed from an isometric, slightly elevated camera.

  Show a lively tribal settlement nestled among lush green hills, winding rivers, waterfalls and rocky cliffs. Include practical wooden and thatched huts, defensive towers, a large tribal temple, campfires, palisades, bridges, boats and colourful banners.

  Populate the settlement with small, readable tribal followers and warriors wearing primitive clothing, feathers, masks and ornaments. Include a distinctive young female shaman with a feathered headdress and mask.

  Show a magical interaction in the environment, with vivid swirling energy, glowing runes and spectacular spell effects. Include a monumental carved stone face near a mystical pool as a distinctive world landmark.

  Use rich natural greens, warm earth tones, turquoise water, vibrant vegetation and contrasting magical colours. The environment should feel alive, colourful and slightly mystical.

  The overall look should be polished, stylised 3D game concept art with painterly textures, detailed environments, strong silhouettes and excellent RTS camera readability.

  Frame the scene like a real-time strategy game screenshot, with a compact resource display, unit portraits and a minimap integrated into the interface.
  ```

### `h.env.overview.short`
- **Shows:** the same world on our rules: one tribe colour, no stairs or palisades, the Shaman's half-mask, one
  spell, an interface with only wood and mana
- **Aspect / size:** 16:9, largest offered
- **Attach:** none, in a new conversation
- **Prompt:** complete as below

  ```
  A polished stylised 3D strategy game scene with painterly textures, seen from high above at about 50 degrees, bright warm daylight. Not a flat painting.

  A lively tribal village among green hills, a winding turquoise river, a waterfall and rocky cliffs. Lush but calm ground, so the small people stand out.

  Practical wooden and thatched buildings standing directly on the ground, each with one door at ground level in the middle of its front, open ground in front of it, and a blue banner: three family huts of growing size (one hut, two joined, three joined), a warrior hall, a temple that is a big round thatched hall on the ground, a solid guard tower with its door at its foot, and a boat hut on the shore with a short jetty. No stairs, no platforms, no fences or palisades.

  Small readable people, every one of them wearing something bright blue: workers cutting trees and carrying logs, a broad warrior with a club and a shield, a fire warrior with a flame above each open hand and no weapon, a preacher in a long robe, a hooded spy, and the shaman, a young woman with a half-mask that leaves her mouth and chin visible and upright feathers above her head.

  On a hill, a huge plain carved stone face, half buried, with no headdress.

  One spell only: the shaman casts a swirl of violet light at the edge of the village. Nothing else glows.

  A small game interface: a wood counter and a mana counter at the top left, six small unit portraits down the left side, a round minimap at the bottom left.

  Avoid: red, orange, yellow or green banners or clothing, war bonnets, a full-face mask, glowing runes, portals, torches, stairs, palisades, metal weapons, any text other than the two numbers, logos, any existing game's style.
  ```

- **Check:** blue the only tribe colour, on every person and building; no stairs, platforms or palisades; the
  Shaman's half-mask; the stone face plain; one spell and nothing else glowing; the interface shows only wood and
  mana; small people still readable among the detail.

### `h.env.overview.gemini`
- **Shows:** the variation after the owner's v01 review (2026-12-20): kept the vegetation, the tower, the huts and the
  reincarnation site as a pool; every other building in the huts' style; no interface
- **Tool:** Nano Banana (Gemini), new conversation
- **Aspect / size:** 16:9, largest offered
- **Attach:** none
- **Prompt:** complete as below

  ```
  A polished stylised 3D strategy game scene with painterly textures, seen from high above at about 50 degrees, warm late-afternoon light. Not a flat painting. No interface, no text.

  A tribal village in lush tropical highlands: green hills, a winding turquoise river, a waterfall over rocky cliffs, palms and broad trees, dense undergrowth of big-leaved plants and ferns in many greens with a few orange and purple flowers. Calm open ground around the buildings, so the small people stand out.

  Buildings in one style: wooden walls and thick thatched roofs on low stone footings flush with the ground. Each has one door at ground level in the middle of its front, open ground in front of it, and a blue banner. No stairs, no platforms, no fences or palisades.
  - three family huts of growing size: one hut, two joined, three joined;
  - a tall guard tower of timber posts on a solid stone base, a thatched roof on top, its door at its foot;
  - a warrior hall: a long thatched hall;
  - a temple: a big round thatched hall, the largest building.

  The tribe's sacred place, in a clearing: a round pool of clear turquoise water with a faint violet shimmer, ringed by eight standing stones facing it.

  Small readable people, every one of them wearing something bright blue: workers cutting trees and carrying logs, a broad warrior with a club and a shield, a fire warrior with a flame above each open hand and no weapon, a preacher in a long robe, a hooded spy, and the shaman, a young woman with a half-mask that leaves her mouth and chin visible and upright feathers above her head.

  No spell. Nothing glows except the faint shimmer of the pool.

  Avoid: red, orange or yellow banners or clothing, war bonnets, a full-face mask, glowing runes, portals, torches, stairs, palisades, spiked or monumental buildings, metal weapons, text, logos, any existing game's style.
  ```

- **Check:** the pool ringed by eight stones, a faint shimmer only; tower and huts like v01's; temple and hall in the
  same style, no spikes or steps; blue on every person and banner; nothing else glows.

### `h.env.overview.gemini.fix`
- **Shows:** v02's fixes, sent as a follow-up in v02's conversation (it redraws the scene, usually keeping the layout)
- **Attach:** none (v02 is the conversation's last image)
- **Prompt:**

  ```
  Same scene, new version with these changes only: every building has exactly one door, even the joined huts and the long hall; the family huts are round, a single round hut, two round huts joined and three round huts joined; every door is level with the ground outside, no step, not even on the temple; exactly eight standing stones around the pool. Keep everything else.
  ```

- **Check:** one door per building; round huts in three sizes; no step at any door; eight stones; the rest as v02.

### `h.buildings.short`
- **Shows:** the buildings alone and their hard rules, nothing else: the start of an iteration in one Gemini
  conversation (owner's approach, 2026-12-20). People come later, as follow-ups in the same conversation.
- **Tool:** Nano Banana (Gemini), new conversation
- **Aspect / size:** 16:9, largest offered
- **Attach:** none
- **Prompt:**

  ```
  Isometric video game view of a tribal village, stylised 3D. Buildings only, no people.

  Buildings: three family huts of growing size (small, medium, large), a warrior hall, a temple (the largest building), a guard tower, a boat hut on the river bank, a sacred pool ringed by exactly eight standing stones, the vault of knowledge (an ancient stone pyramid with one door at ground level), and four totems each with open ground around it (a stack of stones, a stone head, a carved wooden pole, a dark standing stone).

  Rules for every building:
  - it stands directly on flat ground: no stairs, no steps, no platform, no stilts;
  - exactly one door, at ground level, in the middle of its front wall;
  - open ground in front of the door, nothing blocking it;
  - a blue banner on it, and no other blue;
  - built from wood, nothing metal.

  Setting: a green clearing by a turquoise river, trees around it.
  ```

- **Then:** iterate in the same conversation, one change per message ("make the huts round", "add the people:
  ..."), and file each result with that message as its prompt and the previous image as its parent.
- **Check:** each rule on each building; hut sizes read as one home growing; eight stones.

### `h.buildings.add-landmarks`
- **Shows:** v01's village plus the vault and the four totems (follow-up in `h.buildings.short`'s conversation)
- **Prompt:**

  ```
  Add to the village, keeping everything else: the vault of knowledge, an ancient stone pyramid older than the village, with one stone door at ground level in the middle of its front; and four totems, each standing alone with a ring of open ground around it: a stack of stones, a big stone head, a carved wooden pole without faces, and a dark standing stone.
  ```

### `h.buildings.fix`
- **Shows:** the rules v01 broke (next follow-up in the same conversation)
- **Prompt:**

  ```
  Same village, with these changes only: the temple's door level with the ground, no steps and no stone base; the guard tower built solid from the ground, its door at its foot, no legs; the boat hut standing on the bank, its floor on land, only a short jetty over the water; exactly eight standing stones around the pool.
  ```

# b_env_overview_v01.jpg

![b_env_overview_v01](b_env_overview_v01.jpg)

- **Prompt id:** `b.env.overview.text` (text only, preamble and avoid list included)
- **Tool / model:** to fill in (Nano Banana / Google AI Studio, exact model)
- **Plan / licence terms:** to fill in
- **Date:** 2026-12-19
- **By:** to fill in
- **Status:** candidate (terrain and building language only; not for units, temple or style)
- **Parent:** none (text only, nothing attached)
- **References given:** none
- **Settings:** 1344 x 756 (16:9), JPEG as downloaded

## Prompt (exactly as sent)

Taken from `b.env.overview.text` as committed on 2026-12-19, assuming it was sent unchanged; correct it here if it
was edited before sending.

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

## Rationale / review

**Works:**
- **Terrain**: dark teal inlet with white foam lines, pebble shore, wet basalt cliffs with moss on top, spire
  conifers, ferns and mossy boulders, mist only in the far valleys. Calm, low-contrast ground: buildings stand out.
  The best terrain of the universes so far.
- **Camera**: high, about 50 degrees down, people small next to the lodges: the game's view.
- **Lodges**: steep plank A-frames with mossy bark-shingle roofs, smoke holes, slate plinths; one door in the middle
  of the gable front, at the foot of the wall. The **blue gable boards and banners** read from far away: a good
  tribe element for buildings.
- No magic anywhere (the campfires are ordinary fires).

**Does not match:**
- **Style**: a painted illustration with drawn edges, not a 3D render, although the prompt asked for one (same
  failure as Universe A's v03). "Painterly textures" pulls it back to a painting.
- **People carry no blue at all**: every figure is brown. Tribe colour only on buildings: fails
  [tribe-colour.md](../../../../../specifications/tribe-colour.md).
- **No Shaman, and the kinds are not told apart**: about twenty small identical figures; no warrior with a shield,
  no fire warrior's fire, no preacher, no spy.
- **No guard tower and no boat hut**: only two plank boats on the shore.
- **Temple on a raised stone platform with steps**, against "flush with the ground, no platform, no steps"; and it
  copies a real stave church (stacked roofs, gallery): a real-world sacred design, which the avoid list rules out.
- **Palisade ring** around the right-hand lodge: a fence around a door.
- **Lodge sizes** barely differ (one, two and three bays asked); doors sit one or two steps up on the plinths.
- **Norse village look** overall (crossed gable boards, longhouses, stave church): reads as a historical Viking
  village, not an invented culture.
- Unasked props (drying racks, tents, small sheds, a sawhorse) add clutter.

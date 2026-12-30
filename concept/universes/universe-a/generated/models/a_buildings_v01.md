# a_buildings_v01.glb

![a_buildings_v01, overview render](a_buildings_v01_preview.png)

![a_buildings_v01, from the game camera (30 degrees down)](a_buildings_v01_gamecam.png)

- **Prompt id:** none: a whole buildings sheet, not one of the entries in [tripo3d.md](../../prompts/tripo3d.md)
- **Tool / model:** Tripo3D (the GLB names its generator "Tripo"), model version to fill in
- **Plan / licence terms:** to fill in
- **Date:** 2026-12-30 (download date)
- **By:** to fill in
- **Status:** candidate
- **Parent:** to fill in (the image given to Tripo, not in this repository yet)
- **References given:** to fill in
- **Settings:** input and options to fill in. The file: 213,778 triangles, one mesh, one material, 2048 px textures
  (base colour, roughness/metal, normal), no rig. Original name `e92c4779-ce07-450f-a3b5-ff87b2154589.glb`, unchanged.

Both images are Blender renders of the GLB, not Tripo's own preview: the overview from 45 degrees down, the other from
the game camera's 30 degrees. Both are far larger than in the game.

## Prompt (exactly as sent)

The prompt the owner gave for this generation. It describes an image; whether that image was then given to Tripo, and
any later message, is to fill in.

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

## Rationale / review

Ten buildings and two trees in one file. Against the prompt's twelve structures, some
shapes match (below); the rest are described by shape only: a low
stepped clay pyramid, a stepped clay block with parapets, two gabled timber halls, a barrel-roofed hall, a long oval
thatched house, a double round hut, a round hut with a tall thatch cone, an eight-sided two-tier hall, a square tower.

**Matches to the prompt's list (by shape, to confirm):** the round hut is the small hut (1), the double round hut the
medium one (2), the long oval house the warrior training hut (4, without its sparring posts), the eight-sided hall the
temple (5), the square tower the guard tower (8). The two gabled halls, the barrel-roofed hall and the two stepped clay
buildings match no description in the prompt.

**Works:**
- **The universe's style survives in 3D**: rounded clay, thick thatch, dark timber, the same look on all ten.
- **Distinct silhouettes** from the game camera; only the two gabled halls are alike.
- **Tribe blue on every building**: a band on the walls of all ten, a pennant on all but the barrel-roofed hall.
- **Easy to split**: the 12 objects are 12 separate pieces of the mesh, not fused to each other or to a ground.
- No fence, stilts or ladder.

**Does not match:**
- **The square tower has no door** on any side, only windows.
- **Doors on both ends** of the barrel-roofed hall and of one gabled hall: the rule is one door.
- **The eight-sided hall** stands on a low plinth with a small ramp to its door: it should be on the ground.
- **No clear balloon hut** (roofless, open to the sky). The parapet block is the closest, but its top is closed; the round
  hut's thatch ends in an open collar, though only the balloon hut may be open at the top.
- **Missing from the prompt's list**: the three-drum large hut, the kiln-domed fire warrior hut, the half-sunken spy
  hut, the domed vault of knowledge and the stone head. No terrain or river either.
- **No boat hut** recognisable (no jetty, water or boat).
- **No unit signs** on the pennants of the training buildings (the prompt did not ask for them).
- **One tree is plain white**: the base colour texture is white there, it is not a render fault.
- **Too heavy**: 10,000 to 33,000 triangles per building, eight of the ten over the 15,000 budget, and one 2048 px texture
  shared by all instead of one each.
- **Tribe colour is baked** into the single texture: it must be split into its own `Tribe` material in cleanup.
- Buildings face different ways: each needs its door turned to the front and its origin centred once split.

**Next:** one building per generation for the readability test, starting with `a.building.hut`.

# Universe A — what we learned from each generation

Every Nano Banana try for Universe A: the prompt used, what came back, what did not work and the lesson kept. The
outputs and their full prompts are in [../generated/images/](../generated/images/); the current prompts in
[nano-banana.md](nano-banana.md). Newest last.

| Version | Prompt | Result |
|---|---|---|
| [v01](../generated/images/a_env_overview_v01.md) | not recorded (made before this repository's prompts) | clay village scene, good terrain; real-world feather bonnet, teal instead of tribe colour, generic explosion, no Spy, low camera |
| [v02](../generated/images/a_env_overview_v02.md) | the all-in-one master board prompt, **v01 attached** "for style" | an edit of v01: nothing fixed; the spell a stream of liquid gold taller than the mesas |
| [v03](../generated/images/a_env_overview_v03.md) | the text-only overview prompt, nothing attached | right gameplay (camera, tribe blue, 7 kinds, doors), but a **2D illustration**, not clay |
| [v04](../generated/images/a_env_overview_v04.md) | v03 with the **clay preamble** | **clay diorama**: the style reference; Shaman missing, temple on steps, metal axes |
| [v05](../generated/images/a_env_overview_v05.md) | a follow-up in v04's conversation: "edit the image, remove the fence, all buildings accessible without stairs" | **best so far**: all seven kinds and the Shaman, no fences, temple on the ground; boat hut floor over water, metal axes, turquoise mask |
| [buildings v01](../generated/images/a_buildings_v01.md) | a twelve-structure village prompt | ten buildings on a plain background, not the prompt's list; good input for 3D: [first Tripo3D model](../generated/models/a_buildings_v01.md), which lost the tower's door and added doors on hidden ends |
| [buildings v02](../generated/images/a_buildings_v02.md) | a short follow-up from v01's image: the missing training, boat and balloon huts and the pyramid | **all present, same style**; a boat in the boat hut, ladders, large flames, tribe blue on the pyramid |
| [buildings v03](../generated/images/a_buildings_v03.md) | not recorded | better boat hut (open shed), small braziers; a finished balloon in the balloon hut |
| [buildings v04](../generated/images/a_buildings_v04.md) | none: composite of v03 and v02's balloon hut | hull still in the boat hut, pennant and stairs on the pyramid, ladders on the spy hut |
| [buildings v05](../generated/images/a_buildings_v05.md) | none: composite of v04 and v01's round huts | the current buildings sheet: huts of one, two and three drums; v04's other points still to fix |
| [large hut v01](../generated/images/a_building_hut_large_v01.md) | a follow-up from the double hut alone: add a second floor, not a bigger area, door on the ground | **right the first time**: same footprint, door kept, same style; one building per image and one change works |
| [medium hut v01](../generated/images/a_building_hut_medium_v01.md) | a follow-up from the double hut alone: "can you add a door to it" | the same hut with a plank door; its metal hinges, nails and ring are accepted (owner) |
| [boat hut v01](../generated/images/a_building_boat_v01.md) | a follow-up from the boat hut alone: simpler, no boat, a dock outside, no water | **right shape**: empty cradle, jetty on one half of the sea side; land side walled, a ladder, no tribe blue |
| [boat hut v02](../generated/images/a_building_boat_v02.md) | a follow-up from v01: "keep everything exactly the same", then a list of small changes | **every change made, nothing else moved**: several changes in one prompt work when each is named and placed |
| [boat hut, back](../generated/images/a_building_boat_back_v01.md) | a follow-up from v02: "this exact same building from behind", saying what the back has and where the jetty is | **a true back view**, usable for 3D; only the cradle moved |

## Lessons (kept in the prompts and specs)

1. **An attached image is edited, not imitated** (v02). Attach only to edit one thing or to combine approved pieces
   (pipeline "References and attachments").
2. **Too many subjects in one prompt lose details** (v02, and the Shaman in v04). Work step by step; the master
   board is assembled (pipeline "Order of work").
3. **Describe what the player sees, with a size, not a material or a motion** (v02): "molten gold falls from the sky"
   gave a stream of liquid metal; Universe A's magic is now a flat golden shockwave on the ground.
4. **Name the rendering style explicitly** (v03): "hand-painted surfaces" and "outlines" gave a 2D drawing; "a 3D
   render of a miniature clay diorama ... not a 2D drawing, no outlines" gave clay (v04). The preamble now says it, for buildings and land only: **people are not clay** (owner, 2026-12-31; a first
   Preacher in clay was rejected).
5. **Say what to avoid by name** (v01, v04): feather bonnet, teal clothing, metal axes, platforms with steps; generic
   words ("no real regalia", "no metal") are not enough.
6. **Gameplay words work** (v03, v04): "one door at ground level in the middle of its front wall", "flat saturated
   blue", "small next to the huts", "no weapon of any kind" were all followed.
7. **Our own designs can break our own rules** (v03, v04): the temple on a stepped platform came from the README,
   not from the model; fixed in all universes (temples stand on the ground).
8. **A follow-up in the same conversation redraws the scene** (v05): asking to edit v04 in its own conversation gave
   a new composition with both fixes and the missing Shaman, built from the earlier prompt still in the history. It
   is not a pixel edit (unlike an attached image in a new conversation, v02): good for a fresh take with corrections,
   useless for changing one thing while keeping the rest; record such a message as the prompt and the earlier image
   as the parent.

9. **3D makes up what the image hides** (buildings v01): Tripo put a second door on the unseen end of two halls. Show the
   front, side and back, and say the door is on the front only. White ghost trees come out as white trees: remove them.
10. **Generate 3D by parts, reduce it ourselves** (medium hut): Tripo's parts mode gave a hollow hut with its roof, walls,
   door and flag apart; its triangle remesh left holes, while Blender's reduction of the full model did not.
11. **For a unit, write short** (Braves v01, v02): a long prompt with a long list of things to avoid gave arms hanging down or another
    person altogether; about 120 words gave a true T-pose in three views at once. Ask for a **wide 16:9 sheet**: on a square one the
    hands touch the edges, and the arms cannot get longer.

## Still open (to check on the next try)

- **Shaman's colours**: v05's mask and staff stone are turquoise, which section 3 reserves for magic. To decide:
  keep turquoise on her alone (an exception written in the README) or change the mask to bone cream with blue
  painted lines and the stone to plain river jade. Her feather fan must stand above the head, not frame the face like
  a real headdress.
- **Shaman's mask**: the shaman sheet the owner likes has a full-face mask, against the half-mask rule. To decide: an
  exception for this design, or a half-mask edit.
- **Temple**: the README's round clay hall has not been generated yet (v05 used v04's pavilion, without steps).
- **Stone axes** on wooden hafts for braves: still metal in v05 (the prompt sent did not ask for stone yet).
- **Boat hut** floor on land: right in v04, wrong in v03 and v05: keep checking.
- **Warrior's tribe blue** too small in v05: chest sash, crest and club binding.
- **People near the camera** look large next to huts (perspective): acceptable for concepts, check in the mixed scene.

Done: no wall or fence in front of doors (v05); the Shaman in the scene (v05).

The corrected text-only prompt with these fixes: `a.env.overview.text` in [nano-banana.md](nano-banana.md).

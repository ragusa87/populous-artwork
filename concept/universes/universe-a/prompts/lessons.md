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

## Lessons (kept in the prompts and specs)

1. **An attached image is edited, not imitated** (v02). Attach only to edit one thing or to combine approved pieces
   (pipeline "References and attachments").
2. **Too many subjects in one prompt lose details** (v02, and the Shaman in v04). Work step by step; the master
   board is assembled (pipeline "Order of work").
3. **Describe what the player sees, with a size, not a material or a motion** (v02): "molten gold falls from the sky"
   gave a stream of liquid metal; Universe A's magic is now a flat golden shockwave on the ground.
4. **Name the rendering style explicitly** (v03): "hand-painted surfaces" and "outlines" gave a 2D drawing; "a 3D
   render of a miniature clay diorama ... not a 2D drawing, no outlines" gave clay (v04). The preamble now says it.
5. **Say what to avoid by name** (v01, v04): feather bonnet, teal clothing, metal axes, platforms with steps; generic
   words ("no real regalia", "no metal") are not enough.
6. **Gameplay words work** (v03, v04): "one door at ground level in the middle of its front wall", "flat saturated
   blue", "small next to the huts", "no weapon of any kind" were all followed.
7. **Our own designs can break our own rules** (v03, v04): the temple on a stepped platform came from the README,
   not from the model; fixed in all universes (temples stand on the ground).

## Still open (to check on the next try)

- **The Shaman**: missing in v04, bonnet-like feathers in v01-v03. Next: her own turnaround,
  `a.unit.shaman.turnaround`, nothing attached.
- **Temple** on the ground, round clay hall (fixed in the prompts, not yet generated).
- **Stone axes** on wooden hafts for braves (in the avoid list and README).
- **No wall or fence in front of doors** (v04's large hut yard).
- **Boat hut** on land: right in v04, wrong in v03: keep checking.
- **People near the camera** look large next to huts (perspective): acceptable for concepts, check in the mixed scene.

The corrected text-only prompt with these fixes: `a.env.overview.text` in [nano-banana.md](nano-banana.md).

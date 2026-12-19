# Universe B — what we learned from each generation

Every Nano Banana try for Universe B: the prompt used, what came back, what did not work and the lesson kept. The
outputs and their full prompts are in [../generated/images/](../generated/images/); the current prompts in
[nano-banana.md](nano-banana.md). Universe A's lessons ([../../universe-a/prompts/lessons.md](../../universe-a/prompts/lessons.md))
apply here too. Newest last.

| Version | Prompt | Result |
|---|---|---|
| [v01](../generated/images/b_env_overview_v01.md) | `b.env.overview.text`, nothing attached | strong terrain and lodges with blue gables; a **painted illustration**, people all brown with no blue, no Shaman, no tower or boat hut, temple a stave church on steps |

## Lessons

1. **"Painterly" wins over "3D render"** (v01): the same as A's v03. Next: describe the textures without the word
   painterly ("hand-textured 3D models, soft baked lighting, no drawn edges") or show a 3D render once it exists.
2. **People are dropped first** (v01, and A's v04): in a full scene, the model spends its detail on buildings and
   terrain; seven unit descriptions turn into one generic crowd. Units need their own prompts (Step 4).
3. **Tribe colour on buildings is followed, on people it is not** (v01): one "every one of them wearing blue" line is
   not enough. Each unit's prompt must name the blue part and its size, and the scene can ask for fewer, larger people.
4. **"Tall timber hall with three stepped roofs" means a stave church** (v01): the description itself points at a real
   building. The temple needs a shape that is not a real one, and "stave church" by name in the avoid list.
5. **A Norse palette and plank lodges call up a Viking village** (v01): add "Viking, Norse, longhouse, stave church,
   crossed gable boards" to the avoid list and lean on the invented details (birch bark, felt, antler, moss).

## Still open (to check on the next try)

- **Style**: a 3D render, not a painting.
- **Units**: blue on every person; all seven kinds told apart; the Shaman — her own turnaround,
  `b.unit.shaman.turnaround`, nothing attached.
- **Guard tower** and **boat hut**: never generated yet.
- **Temple**: on the ground, a shape that is not a stave church.
- **No palisade or fence around doors**; doors at ground level, not up steps.
- **Lodge sizes**: one, two and three bays must differ clearly.

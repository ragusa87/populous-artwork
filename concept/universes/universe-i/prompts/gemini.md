# Universe I — Starfallen: prompts (Nano Banana / Gemini, and ChatGPT)

The direction: [../README.md](../README.md). Short prompts, buildings first, then iterate in the **same conversation**
one change per message ([generation-pipeline.md](../../../../specifications/generation-pipeline.md) "Short prompts").

### `i.buildings.short`
- **Shows:** the buildings alone and their hard rules; new conversation, nothing attached; 16:9
- **Prompt:**

  ```
  Isometric video game view, stylised 3D. Buildings only, no people. A village on an alien planet, built by the descendants of space travellers centuries after their ship crashed: they have forgotten its technology and build with salvaged hull plates, cables and panels lashed to frames of tall alien plant stalks. Blue-green alien grass, tall spiralling stalk-trees, a turquoise sea, two moons in the daylight sky, the old ship's wreck half-buried on the horizon.
  Buildings: three family homes of growing size (small, medium, large), a warrior hall, a temple (the largest building), a guard tower, a boat hut on the shore with a short jetty, the vault of knowledge (an ancient alien pyramid older than the crash), four totems each with open ground around it, and a sacred site ringed by exactly eight standing stones.
  Rules for every building: it stands directly on the ground, no stairs, steps, platforms, legs or stilts; exactly one door, at ground level, in the middle of its front wall, open ground in front of it; a blue banner on it, and no other blue anywhere.
  ```

### `i.buildings.fix`
- **Shows:** v01's fixes, as a follow-up in its conversation
- **Prompt:**

  ```
  Same village, new version with these changes only: a 3D render, not a drawing; the alien grass pale silver-green, not blue, so the blue banners stand out; the family homes one, two and three salvaged half-cylinders joined, each home with exactly one door; the boat hut standing on the shore, its floor on land, only a short jetty over the water; the four totems as stacks of salvaged parts and alien stones, no carved faces; exactly eight standing stones. Keep everything else.
  ```

- **Check:** a 3D render; grass not blue; one door per building; boat hut floor on land; no carved faces; eight stones.

### `i.buildings.chatgpt.fix`
- **Shows:** `i_buildings_chatgpt_v01`'s fixes, as a follow-up in its ChatGPT conversation
- **Prompt:**

  ```
  Same village, new version with these changes only: the alien grass pale silver-green, not blue-green, so the blue banners stand out; the vault of knowledge an ancient alien stone pyramid with faint carved glyphs, clearly older than the salvaged huts; exactly eight standing stones in a ring around an empty centre, all facing the centre. Keep everything else.
  ```

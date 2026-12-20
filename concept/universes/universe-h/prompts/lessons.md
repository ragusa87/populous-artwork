# Universe H — what we learned from each generation

Outputs and prompts: [../generated/images/](../generated/images/), [chatgpt.md](chatgpt.md). Newest last.

| Version | Prompt | Result |
|---|---|---|
| [v01](../generated/images/h_env_overview_v01.png) | ChatGPT's own prompt (`h.env.overview.original`) | polished and lively, unusable: no tribe colour, stairs, palisades, glow everywhere |
| [v02](../generated/images/h_env_overview_v02.md) | `h.env.overview.gemini`, Nano Banana, new conversation | readable and on the owner's ideas (pool, tower, vegetation); several doors per building, steps at the temple |
| [buildings v01](../generated/images/h_buildings_v01.md) | `h.buildings.short`: buildings and rules only | clear hut sizes, banners; vault and totems missing (not listed), temple steps, tower on legs, boat hut over water |

## Lessons

1. **A mood prompt gets a mood picture** (v01): "colourful banners", "glowing runes", "spectacular spell effects"
   were all delivered, at the cost of every gameplay rule.
2. **Keeping what the owner liked and stating the rules works** (v02, as in G).
3. **"Joined" buildings get one door each** (v02): say "exactly one door, even on joined huts".
4. **A stone footing becomes a step** (v02): say "every door level with the ground outside, no step".
5. **Numbers drift** (v02): "eight stones" gave about ten; say "exactly eight".

6. **What the prompt does not list does not exist** (buildings v01): the vault and the totems are buildings too
   ([gameplay-constraints.md](../../../../specifications/gameplay-constraints.md)); `h.buildings.short` now lists them.
7. **Rules on each building stay weaker than a shape** (buildings v01): "no stilts" still gave a tower on legs and a
   boat hut on posts; name the shape ("solid from the ground", "floor on land") as in `h.buildings.fix`.

## Still open

- One door per building; round huts growing in three sizes; no step anywhere; eight stones
  (`h.env.overview.gemini.fix`).
- Boat hut (left out of v02's prompt) and the Shaman's half-mask up close.

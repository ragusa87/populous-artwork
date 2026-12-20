# Universe C — what we learned from each generation

Outputs: [../generated/images/](../generated/images/); prompts: [nano-banana.md](nano-banana.md). Newest last.

| Version | Prompt | Result |
|---|---|---|
| [v01](../generated/images/c_env_overview_v01.md) | not recorded | C's graphic style and terrain right; war bonnet, tiki statue, food, nets, stilts, fences, no tribe colour, childlike people |
| [v02](../generated/images/c_env_overview_v02.md) | `c.env.overview.variation` (follow-up) | the reincarnation pool and blue tribe marks on the huts; same statue, food, stilts and fences; magic colours on the stones |
| [v03](../generated/images/c_env_overview_v03.md) | `c.env.overview.fix-stairs` (follow-up) | stairs and stilts gone, nothing else moved: the best C so far |
| [v04](../generated/images/c_env_overview_v04.md) | `c.env.overview.cleanup` (follow-ups) | statue, props, fences, glow and people gone, layout kept; flower garlands on the pool kept on purpose; still about eleven stones and buildings missing |

## Lessons

1. **"Tropical island tribe" calls up real Pacific imagery and island life** (v01): statues, regalia, fishing,
   fruit. Name them in the avoid list and keep the scene to buildings first (`c.buildings.short`).
2. **Village life means resources** (v01): people doing chores bring food, stone and straw. Show only wood being cut
   and carried.
3. The other universes' lessons apply: say "its floor on the ground" and "no fences", list every building, and keep
   the prompt short.
4. **One change per follow-up keeps the rest of the scene** (v03): removing the stairs changed only the two huts.
   Fix the remaining faults the same way, one per message (`nano-banana.md` "Next fixes").
5. **Asking for the reincarnation site brings magic with it** (v02): glowing runes, coloured stones, torch flames.
   Say "grey stones, no glow" until step 6.
6. **Removing is easy, counting is not** (v04): every "remove" follow-up worked, but "exactly eight stones" still gave
   about eleven. Removing the people too gave a clean base to add buildings to, one per message.

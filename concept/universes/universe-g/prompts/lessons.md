# Universe G — what we learned from each generation

Every Nano Banana try for Universe G: the prompt used, what came back, what did not work and the lesson kept. The
outputs and their full prompts are in [../generated/images/](../generated/images/); the current prompt in
[nano-banana.md](nano-banana.md). Newest last.

| Version | Prompt | Result |
|---|---|---|
| [v01](../generated/images/g_env_overview_v01.md) | `g.env.overview.short`, new conversation, nothing attached | blue on everyone, every kind present, hut sizes right; temple a real-looking church with steps, tower with battlements |

## Lessons

1. **A short prompt keeps the gameplay rules better** (v01, against A to F): with a handful of rules and no long
   material lists, every one was followed (blue on every person and building, six kinds, three hut sizes, doors,
   unarmed fire warrior). Long descriptions compete for attention; rules get lost among them.
2. **Where no shape is given, the model picks a real building** (v01): "a tall temple" became a wooden church,
   "guard tower" got battlements. Give a short shape only for the buildings that default to a real form, and name the
   real form in the avoid list ("churches", "battlements").
3. **A new conversation gives a new layout** (v01, against E and F v01).

## Still open (to check on the next try)

- Temple as one round hall with a tall pointed roof, no steps; tower plain, no battlements (prompt updated).
- The Shaman's mask: mouth and chin visible up close.
- Warrior hall door centred on its short end.

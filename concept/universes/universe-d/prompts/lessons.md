# Universe D — what we learned from each generation

Every Nano Banana try for Universe D: the prompt used, what came back, what did not work and the lesson kept. The
outputs and their full prompts are in [../generated/images/](../generated/images/); the current prompts in
[nano-banana.md](nano-banana.md). Universe A's and B's lessons apply too. Newest last.

| Version | Prompt | Result |
|---|---|---|
| [v01](../generated/images/d_env_overview_v01.md) | `d.env.overview.text`, nothing attached | every unit kind and the Shaman right, doors and sizes right; **too medieval** (stone turret, plank barns, knight, square sail) and **painted**, not low-poly |

## Lessons

1. **Familiar words pull in the Middle Ages** (v01): "dry-stone tower", "long shed", "boat with a sail", "armour"
   and "helmet" were drawn as a castle turret, barns, a cog and a knight. Describe shapes that have no medieval
   counterpart (stacked woven drums, domed weave, bundled-reed crescent boats, a crest instead of a helmet), say
   "stone-age, nothing medieval", and name the medieval things in the avoid list.
2. **"Concept art" means a painting** (v01, also A v03 and B v01): the preamble opened with "Original concept art",
   then asked for a 3D render, and the painting won. Clay worked in A v04 because clay is a physical object. v02
   opens with "A 3D render from ... a late-1990s real-time 3D engine, not concept art, not a painting" and describes
   the technique physically (visible triangles, each texel a visible square).
3. **A short tribe-colour line per figure works** (v01): every kind that had blue written into its own line got it;
   the woodcutters, written as "two cutting", did not. v02 says "all of them including the woodcutters".
4. **The scene-first test worked better here than in A and B** (v01): the people were written with one strong,
   different prop each (rotor shield, palm flames, chime crown, grass cloak), and all came through.

## Still open (to check on the next try)

- **Retro rendering**: if v02 still comes back painted, Nano Banana may not do this look from text. Then make the
  style reference elsewhere (a Tripo3D low-poly model of an approved unit, rendered with nearest-neighbour textures)
  and attach that one image for style, following the pipeline's attachment rules.
- **Nothing medieval**: tower, halls, boat hut, boat, warrior.
- **Blue on every person**, woodcutters included; a rotor on every building.

# Open Populous 3 — artwork

**[See the gallery: every image, by universe →](GALLERY.md)**

Original visual identity and asset library for [Open Populous 3](https://github.com/ragusa87/open-populous3), an
open-source reimplementation of the gameplay of *Populous: The Beginning*.

Nothing in this repository comes from the original game. Every design here is new; the original's files and
pictures are never copied, traced or recoloured (see "Clean room" below).

## Status: visual discovery

We are exploring **ten distinct visual universes** (A to J), plus untried [pitches](concept/universes/pitches.md) side by side. **No direction is chosen yet**; the owner's favourites so far are J, then A, then C.
Production (final models, textures, animations, VFX) does not start until one is selected and written up in
[`concept/selected-direction/`](concept/selected-direction/README.md).

| Universe | Name | One line |
|---|---|---|
| [A](concept/universes/universe-a/README.md) | Sunfired Clay | warm river valleys, rounded clay and thatch buildings, realistic people, golden shockwave magic |
| [B](concept/universes/universe-b/README.md) | Mistwood | cool rainforest highlands, tall lean people, carved timber and antler, pale spirit magic |
| [C](concept/universes/universe-c/README.md) | Reef Lacquer | graphic tropical archipelago, flat colour and bold outlines, big-headed people, painted-shape magic |
| [D](concept/universes/universe-d/README.md) | Windloom | retro late-90s low-poly with pixel textures, a windswept plateau of wind-weavers, rotors and streamers, magic that stops the wind |
| [E](concept/universes/universe-e/README.md) | Mycelia | a sunken cavern open to the sky, homes grown from fungus shells over timber, dim glow only on terrain plants, magic that wakes the mycelium |
| [F](concept/universes/universe-f/README.md) | Hidepaint | braided rivers, raw logs and stretched hides painted in four mineral pigments, colourful and near-isometric, glowing violet pigment magic |
| [G](concept/universes/universe-g/README.md) | Snowdrift | a snowy valley, soft toy-like shapes, one short prompt as a test |
| [H](concept/universes/universe-h/README.md) | Cascade | polished warm highlands of waterfalls and cliffs, a giant stone face, violet magic (started in ChatGPT) |
| [I](concept/universes/universe-i/README.md) | Starfallen | an alien world: descendants of crashed space travellers build with salvage and alien stalk-trees |
| [J](concept/universes/universe-j/README.md) | Paperfold | a world made of folded and cut paper, like a pop-up book |

Side-by-side assessment: [`concept/comparisons/comparison.md`](concept/comparisons/comparison.md) (decision pending).

## How visuals get here

This repository does not draw the concepts itself. It holds, per universe, the **direction** (a written brief),
the **prompts** for external tools, and the **outputs** dropped back with a metadata sidecar:

1. Read the universe's `README.md` and pick a prompt in `prompts/nano-banana.md` (2D) or `prompts/tripo3d.md` (3D).
2. Run it in **Nano Banana** (Google AI Studio) or **Tripo3D**, with the universe's style preamble first.
3. Drop the output in the universe's `generated/images/` or `generated/models/`, named after the prompt id, with a
   sidecar from [templates/asset-sidecar.md](templates/asset-sidecar.md) (tool, model, date, full prompt,
   settings, status, rationale).
4. Work in the steps of the pipeline's "Order of work": palette, terrain, buildings, units, mixed scene, magic last.
   The master board in `board/` is assembled from the approved outputs, never generated in one shot.

The full rules (naming, sizes, Tripo3D settings, clean-room rules for prompts, licence check):
[specifications/generation-pipeline.md](specifications/generation-pipeline.md). Binary files go through Git LFS
(`.gitattributes`): run `git lfs install` once before committing outputs.

## Layout

```
ART_BIBLE.md                    project-wide principles (not a final art direction)
specifications/
  gameplay-constraints.md       what the art must not change or contradict
  visual-evaluation.md          how the universes are judged
  generation-pipeline.md        tools, naming, sizes, sidecars, prompt rules
  building-states.md            hut sizes; construction, damage, repair, fire, ashes (one mechanic)
  landmarks.md                  reincarnation site, totems and stone head, vault: function and states
  tribe-colour.md               one design for all tribes, told apart by a recoloured tribe element
  unit-poses.md                 the 39 unit poses, when the game plays them, and where each animation could come from
  unit-pose-sources.md          every variation tried, with its source and licence
  open-populous3-units.md       instructions to put our units in the game, for an agent
  open-populous3-buildings.md   the same for the three huts, and what the dock still needs
templates/                      sidecar and prompt-entry templates
tools/
  pose-theatre/                 the unit animations, and the page to compare and choose them
                                (new 3D unit to game pictures: .claude/skills/unit-sprites/)
  unit-motion/                  rig a unit, its poses, and a page to review and correct them
references/
  gameplay/                     gameplay facts the art must serve (written by us, no original art)
  existing-concepts/            earlier concepts and decisions carried into this phase
concept/
  universes/universe-<x>/
    README.md                   the direction: manifesto ... things to avoid
    prompts/                    nano-banana.md, tripo3d.md
    generated/images/           Nano Banana outputs + sidecars
    generated/models/           Tripo3D outputs + sidecars
    board/                      the curated master board
  ui/iconography/               unit and blueprint icons, across universes
  ui/menu/                      menu screens, across universes
  comparisons/                  cross-universe comparison (no winner)
  selected-direction/           empty until the decision is made
production/                     locked until a direction is selected
  models/ textures/ animations/ vfx/
```

## Inspecting a universe

1. `concept/universes/universe-<x>/README.md`: the direction.
2. `board/`: the master board, once generated.
3. `generated/`: every output with its sidecar (prompt, tool, rationale).

## Clean room

- Never commit original game data or anything reproducing it: models, textures, palettes, sprites, sounds,
  screenshots, renders made from the original files.
- Never trace, recolour or redraw original art. The original may be consulted privately, where legally
  appropriate, only for *gameplay* facts (what a unit does, which buildings exist), never as a visual model.
- Never quote the original's texts (level names, messages, UI strings).
- Generated images must come from text prompts written here, never from original art used as an image input.
  Each one records its prompt, tool and rationale next to it.

## Licence

The repository's [LICENSE](LICENSE) (GNU LGPL 2.1) is unchanged. The game repository ships its art as CC0 1.0
where possible; whether final production assets here are also dedicated CC0 is an open question for the owner.

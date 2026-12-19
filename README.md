# Open Populous 3 — artwork

Original visual identity and asset library for [Open Populous 3](https://github.com/ragusa87/open-populous3), an
open-source reimplementation of the gameplay of *Populous: The Beginning*.

Nothing in this repository comes from the original game. Every design here is new; the original's files and
pictures are never copied, traced or recoloured (see "Clean room" below).

## Status: visual discovery

We are exploring **three distinct visual universes** (A, B, C) side by side. **No direction is chosen yet.**
Production (final models, textures, animations, VFX) does not start until one is selected and written up in
[`concept/selected-direction/`](concept/selected-direction/README.md).

| Universe | Name | One line | Board |
|---|---|---|---|
| [A](concept/universes/universe-a/README.md) | Sunfired Clay | warm river valleys, rounded sculpted clay and thatch, stocky people, molten-gold magic | [board](concept/universes/universe-a/board/universe-a-master-board.png) |
| [B](concept/universes/universe-b/README.md) | Mistwood | cool rainforest highlands, tall lean people, carved timber and antler, pale spirit magic | [board](concept/universes/universe-b/board/universe-b-master-board.png) |
| [C](concept/universes/universe-c/README.md) | Reef Lacquer | graphic tropical archipelago, flat colour and bold outlines, big-headed people, painted-shape magic | [board](concept/universes/universe-c/board/universe-c-master-board.png) |

Side-by-side assessment: [`concept/comparisons/comparison.md`](concept/comparisons/comparison.md) (decision pending).

## Layout

```
ART_BIBLE.md                  project-wide principles (not a final art direction)
specifications/
  gameplay-constraints.md     what the art must not change or contradict
  visual-evaluation.md        how the universes are judged
references/
  gameplay/                   gameplay facts the art must serve (written by us, no original art)
  existing-concepts/          earlier concepts and decisions carried into this phase
concept/
  universes/universe-<x>/     one folder per universe: direction (README), prompts, master board
  comparisons/                cross-universe comparison (no winner)
  selected-direction/         empty until the decision is made
production/                   locked until a direction is selected
  models/ textures/ animations/ vfx/
tools/                        scripts that draw the concept boards (Python 3 standard library)
```

## Inspecting a universe

1. Read `concept/universes/universe-<x>/README.md` (manifesto to "avoid" list).
2. Open `concept/universes/universe-<x>/board/universe-<x>-master-board.png` (or the `.svg` source).
3. `prompts.md` in the same folder holds the image-generation briefs for richer concepts later, and the rationale
   for the board.

Regenerate the boards (needs Python 3; the PNG previews also need Node with Playwright and Chromium):

```sh
python3 tools/build_boards.py            # writes every board's SVG
node tools/render_png.js                 # renders each SVG to its PNG preview
```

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

# AGENTS.md

Guidance for agents working in this repository.

## Git
- Everything is done directly on `main`: commit and push to `main`. No feature branches, no pull requests.
- Small commits, one logical step each, clear message (`docs: ...`, `art: ...`).

## What this repository is
- Text and prompts, plus the images and models made from them: no code. Visuals are generated with external tools
  (Nano Banana, Tripo3D) and dropped in following [specifications/generation-pipeline.md](specifications/generation-pipeline.md),
  each with its sidecar ([templates/asset-sidecar.md](templates/asset-sidecar.md)).
- Read [README.md](README.md), [ART_BIBLE.md](ART_BIBLE.md) and [specifications/](specifications/) before changing anything.

## Rules
- The images matter most: every filed image appears in [GALLERY.md](GALLERY.md) (its universe's section, newest
  first), in its sidecar and in its universe's gallery, in the same commit.
- Clean room: never commit, trace or use as a reference any art from the original game; never name it in prompts
  (README "Clean room").
- Keep [specifications/gameplay-constraints.md](specifications/gameplay-constraints.md) true in every brief and prompt.
- Never overwrite or merge another universe's files; never declare a winning universe (that decision is the owner's,
  recorded in `concept/selected-direction/`).
- Nothing in `production/` until a direction is selected.
- Keep the LICENSE unchanged.

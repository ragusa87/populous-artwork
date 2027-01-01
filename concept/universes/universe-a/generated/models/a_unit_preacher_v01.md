# a_unit_preacher_v01.glb

![a_unit_preacher_v01, front, side, back](a_unit_preacher_v01_preview.png)

![a_unit_preacher_v01, from the game camera's angle (30 degrees down)](a_unit_preacher_v01_gamecam.png)

![In the pose theatre, with the book: reading, lifting, held to the chest, held high, walking, standing](a_unit_preacher_v01_book.png)

- **Prompt id:** none
- **Tool / model:** Tripo3D, model version to fill in
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-31 (download date)
- **By:** to fill in
- **Status:** candidate
- **Parent:** [a_unit_preacher_turnaround_v01](../images/a_unit_preacher_turnaround_v01.md)
- **References given:** the front, left and back views (to confirm)
- **Settings:** by parts, textured, with a skeleton; other options to fill in. 11,648 triangles in 14 meshes, each with its
  colour, normal and roughness pictures, 1 MB. Exported from Tripo as GLB, filed unchanged.

The images are three.js renders. The book in the last one is not in this file.

## Prompt (exactly as sent)

Image to 3D. Text hint, if any, to fill in.

## Rationale / review

**Works:**
- **True to its views**, and light.
- **The blue cloth is apart from the skin**: hood, collar, dress and skirt take the tribe's colour. The cream band is in the same
  part as the dress, but only the blue changes.
- Easy to tell from the others at the game's size: the round hood and the long dress.

**Watch:**
- **Arms are short** (span 72% of the height with the hood, as in the pictures given to Tripo). Not lengthened.
- **No legs above the shins**, painted shadows on the skin, and the hidden top edge of the dress left white. Corrected in the pose
  theatre, not in this file.
- In the high kicks the long dress opens and shows its inside.

**Done in [tools/pose-theatre](../../../../../tools/pose-theatre/README.md)** (`units/preacher.json`, `book.py`): skeleton put in, her own
movements fitted to her, and a book in her hands that opens and closes (KayKit, CC0 1.0: `props/book.json`). She carries it closed, reads
from it open, holds it to her chest, and lifts it open above her head. It is away when she prays, fights or falls. Result:
`export/unit_preacher.glb`, `export/prop_book.glb`.

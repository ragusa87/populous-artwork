# a_prop_shoes_v01.glb

![The 8 shoes, with their numbers](a_prop_shoes_v01_preview.png)

![Everyone in their shoes, standing and walking](a_prop_shoes_v01_units.png)

![The same in the game's pictures; last row, the Brave with the log](a_prop_shoes_v01_units_sprites.png)

![A trial on the Warrior: shoes 7, 8 and 4](a_prop_shoes_v01_worn.png)

![The same trial in the game's pictures: bare feet, then shoes 7, 8 and 4](a_prop_shoes_v01_sprites.png)

- **Prompt id:** none: made from an image
- **Tool / model:** Tripo3D, model version to fill in
- **Plan / licence terms:** Tripo Pro plan (owner, 2027-01-01); terms: [licence check](../../../../../specifications/generation-pipeline.md)
- **Date:** 2026-12-31 (date received)
- **By:** the owner
- **Status:** candidate
- **Parent:** [a_prop_shoes_v01.jpg](../images/a_prop_shoes_v01.md)
- **References given:** that sheet
- **Settings:** shape only, no texture; 18,698 triangles in 61 parts, filed unchanged.

**One file per shoe** in [a_prop_shoes_v01_pieces/](a_prop_shoes_v01_pieces/) (`shoe_01.glb` to `shoe_08.glb`), numbered as on the sheet: toe towards +Z,
sole on the ground, shapes unchanged. 1,538 to 2,986 triangles each. The brown is ours, it is not in Tripo's file.

## Prompt (exactly as sent)

None: image to 3D.

## Rationale / review

**Works:**
- All 8 shoes of the sheet, hollow, nothing missing.
- Nearly the same on both sides: one shoe does for both feet.
- Light enough to be used as they are.

**Every unit wears shoes** (owner, 2026-12-31), put on by [shoes.py](../../../../../tools/pose-theatre/shoes.py), settings in `units/`:

| Unit | Shoe | Colour |
|---|---|---|
| Brave | 8, low | brown |
| Warrior | 7, boot | dark brown |
| Fire Warrior | 4, boot | dark red-brown |
| Preacher | 1, low | grey-brown |
| Spy | 2, boot | charcoal |
| Shaman | 5, low, so that her ankle bands show | light brown |
| Wildman | 3, low, with ties | brown |

Which shoe and which colour are a proposal. Each shoe is sized to its foot; the foot inside
is taken away, so no toe comes through. Checked standing, walking, kneeling, falling, kicking, rolling and jumping. The units' own `.glb` files and their older pictures still show bare feet.

**The first trial, on the Warrior** (replaced): one shoe on each foot, 30% wider and 10% longer to cover his feet, plain dark brown.
- Dark brown reads at the game's size; a light tan was too close to the skin.
- 7 and 4 change the outline at the ankle, 8 only the colour of the foot.

**Watch:**
- The shoes are stiff: the toes do not bend.

# a_unit_warrior_v01.glb

![a_unit_warrior_v01, front, side, back](a_unit_warrior_v01_preview.png)

![a_unit_warrior_v01, from the game camera's angle (30 degrees down)](a_unit_warrior_v01_gamecam.png)

![a_unit_warrior_v01, 34 px from feet to head, enlarged 8 times](a_unit_warrior_v01_size.png)

- **Prompt id:** none
- **Tool / model:** Tripo3D, model version to fill in
- **Plan / licence terms:** to fill in
- **Date:** 2026-12-31 (download date)
- **By:** to fill in
- **Status:** candidate
- **Parent:** [a_unit_warrior_turnaround_v01](../images/a_unit_warrior_turnaround_v01.md)
- **References given:** the front, left and back views (to confirm)
- **Settings:** by parts, textured, with Tripo's own skeleton; other options to fill in. 7,158 triangles in 23 meshes, each with
  its colour, normal and roughness pictures. Exported from Tripo as GLB, filed unchanged.

The images are three.js renders.

## Prompt (exactly as sent)

Image to 3D. Text hint, if any, to fill in.

## Rationale / review

**Works:**
- **True to its views**: scale vest, blue sash, wrapped skirt, leather cuffs, bare head.
- **T-pose, arms and legs clear of the body**, and light: under the 8,000 triangles proposed for a unit.
- **Sash and skirt are parts of their own**: easy to give the tribe's colour.

**Watch:**
- **At 34 px** the vest is close to the skin colour: sash, skirt and broad shoulders make him the Warrior. To compare with
  the Brave once that model exists.
- The belly is open at the back, under the vest: hidden by moving the vest's edge in when the skeleton is put in.
- Arms a little short (span 89% of his height). Not lengthened.
- No weapon.

**Done in [tools/pose-theatre](../../../../../tools/pose-theatre/README.md)** (settings in `units/warrior.json`, this file unchanged):
the project's skeleton in place of Tripo's, all the chosen movements, blue turned to the tribe's colour. Result:
`export/unit_warrior.glb`.

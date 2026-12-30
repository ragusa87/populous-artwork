# Universe A: motion

[index.html](index.html): a page to play the Shaman's clips, see her at the game's size and make new poses with keys, to be
copied as text. Private copy on claude.ai: <https://claude.ai/artifact/DkosRfpmaJAqELTPf2Xb9k>.

It loads the [rigged Shaman](../generated/models/a_unit_shaman_v01_rig.md) under the name `shaman.glb`. From the
repository's root:

```sh
U=concept/universes/universe-a
M=$U/generated/models
python3 concept/universes/tools/rig_shaman.py $M/a_unit_shaman_v01.glb $M/a_prop_staff_v01.glb \
  ../open-populous/assets/3d/characters/witch.gltf $M/a_unit_shaman_v01_rig.glb
mkdir -p /tmp/motion && cp $U/motion/index.html /tmp/motion/ && cp $M/a_unit_shaman_v01_rig.glb /tmp/motion/shaman.glb
python3 -m http.server -d /tmp/motion
```

A pose is a turn per joint, in degrees (X, Y, Z), from the T-pose. Our own clips are written in
[rig_shaman.py](../../tools/rig_shaman.py): `cast`, `pray`, `staff_walk`.

#!/bin/sh
# Rig the Shaman and put the page and the model in a folder: sh build.sh <folder> [<review.json>]
set -e
here=$(cd "$(dirname "$0")" && pwd)
models=$here/../../concept/universes/universe-a/generated/models
game=${GAME:-$here/../../../open-populous}
mkdir -p "$1"
python3 "$here/rig_shaman.py" "$models/a_unit_shaman_v01.glb" "$models/a_prop_staff_v01.glb" \
  "$game/assets/3d/characters/witch.gltf" "$1/shaman.glb" ${2:+"$2"}
sed "s/const all=[0-9]*/const all=$(wc -c < "$1/shaman.glb")/" "$here/index.html" > "$1/index.html"

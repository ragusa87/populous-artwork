# Gameplay reference (for artists)

Facts from the Open Populous 3 implementation and its specs (written by that project, no original art). Use them
to size and test the art; see [specifications/gameplay-constraints.md](../../specifications/gameplay-constraints.md)
for the rules.

## Scale and camera
- One map cell = one model unit in the game. A standing adult is about 3.1 model units to the top of the head
  in the current character set, which bakes to about **34 px tall** on a 64 x 64 sprite cell (feet at x 32, y 58).
- Units are billboards baked from 3D, seen from about 30 degrees above, in 8 directions (5 drawn, 3 mirrored),
  hard alpha with a 1-2 px dark outline; the engine upscales them with Scale2x.
- Buildings are 3D models on a cell footprint, origin on the ground at the building centre, entrance towards
  local -Z.

## Tribe colours
Four tribes: blue `#2659F2`, red `#E62619`, yellow `#F2D926`, green `#33BF33`. Art paints tribe-coloured parts
with a key ramp the engine swaps per tribe:

| Key | Meaning |
|---|---|
| `#FF80FF` | highlight |
| `#FF00FF` | base |
| `#B000B0` | shade |
| `#600060` | deep shade |

No other magenta may appear in unit art.

## Poses the engine plays today
idle, walk, pray (kneel), cast (Shaman: crouch, jump, spell overhead, land), fall (dies, lies flat), drown
(upper body in water), stranded (arms up). Wanted next: strike, hit, chop, carry, build, preach, throw fire.

## Terrain inputs (per theme)
A palette of 112 land colours; a lookup of height (rows, with noise) x brightness (columns) into those colours; a
256 x 256 tiled detail noise; a cliff table remapping colours by steepness; shade levels; a water displacement
texture. Universes specify the content of these, as ramps and noise descriptions.

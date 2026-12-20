# Art bible — initial principles

**Status:** discovery phase. These are the principles every universe must respect. They are not an art direction:
palette, shape language, materials and style are decided per universe in `concept/universes/` and, once one is
chosen, in `concept/selected-direction/`, which then extends this file.

## 1. The game comes first
- The art serves a real-time god game seen from a high, rotating RTS camera, with some character-level tactics.
  Everything is judged at gameplay distance first, close-up second.
- Gameplay is fixed: [specifications/gameplay-constraints.md](specifications/gameplay-constraints.md). The art may
  not imply a mechanic that does not exist (no food, gold or stone piles, no weapons on Fire Warriors).

## 2. Readability rules
- **Silhouette first.** Each of the six follower kinds must be named correctly from a black silhouette about
  34 px tall (the in-game size of a standing unit at the default zoom).
- **Tribe colour is sacred** ([specifications/tribe-colour.md](specifications/tribe-colour.md)): the same units and
  buildings for every tribe, told apart only by a recoloured tribe element. Four tribes (blue, red, yellow, green)
  recolour a key ramp on units, banners and building bands. No universe may use those hues as large terrain or material areas at the same saturation, and the
  key colour itself (magenta `#FF00FF` family) never appears in art except as the key.
- **Value before hue.** Units are lighter or darker than the ground they stand on, in every terrain band; tested in
  grayscale.
- **Magic is the loudest thing on screen.** Glow, bloom and saturated light are reserved for spells and magical
  interactions. Buildings, units and terrain stay matte; at most small embers (fires, braziers).
- **Calm terrain.** The ground is a backdrop: natural, colourful, lush, low in detail contrast, so units,
  buildings and wood stay legible on it.

## 3. The world
**Owner's decision (2026-12-20):** universes may leave the earth: other worlds, other scales, other physics
(Universe I onwards, [pitches](concept/universes/pitches.md)). For those, "ancient and tribal" and "no metal" below
are relaxed (a forgotten-technology people may build with salvage), while sections 1, 2 and 4 and every rule of
[gameplay-constraints.md](specifications/gameplay-constraints.md) still hold: wood from trees builds everything,
the buildings and doors, the six units, the Shaman's mask and feathers, one tribe colour.

- Ancient and tribal, but **invented** cultures. Do not copy the sacred dress, symbols or architecture of a real
  people; mix vocabulary from materials and function instead.
- Buildings are primitive and practical: shelters someone built from local wood, earth, fibre and stone with
  their hands. Not ruins, not temples-of-doom, not magical monuments; only the ritual landmarks (reincarnation
  site, stone head, obelisk, vault, totem) may feel older or stranger than the village.
- Wood is the only building resource: construction visibly uses timber (frames, posts, lashings) in every
  universe.
- Terrain keeps the engine's architecture (heightmap, palette lookup by height and brightness, detail noise,
  slope/cliff remapping, stamps). A universe designs the *colours and patterns* fed to it, not a new renderer.

## 4. Originality
- Nothing traced, recoloured or redrawn from the original game; no original art as an input to image generation.
- Every generated image keeps its prompt, tool, date and rationale next to it.

## 5. Production sanity
- Low-to-mid poly, vertex colour or small shared atlases (the existing building kit uses one 512 px grayscale
  detail atlas plus flat pigments). Unit sprites are baked from 3D at 64 px cells, hard alpha, dark outline.
- A style must survive being made by a few contributors and by procedural tools: prefer rules over hand detail.

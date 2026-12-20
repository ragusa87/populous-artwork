# a_env_overview_v01.jpg

![a_env_overview_v01](a_env_overview_v01.jpg)

- **Prompt id:** `a.env.overview` (closest match: a village scene that also shows five unit kinds, four buildings
  and a spell)
- **Tool / model:** to fill in (Nano Banana / Google AI Studio? exact model)
- **Plan / licence terms:** to fill in
- **Date:** to fill in (added to the repository 2026-12-19)
- **By:** to fill in
- **Status:** candidate
- **Parent:** none
- **References given:** to fill in
- **Settings:** 1344 x 756 (16:9), JPEG as downloaded

## Prompt (exactly as sent)

```
to fill in
```

## Rationale / review

Checked against [../../README.md](../../README.md) and
[gameplay-constraints.md](../../../../../specifications/gameplay-constraints.md).

**Matches the direction**
- The clay-figure style, warm late-afternoon light and calm, lush terrain are what section 2 asks for.
- Terrain: jade river with deep and shallow water, sand rim, valley grass, red-earth and ochre sandstone mesas
  with horizontal strata (the cliff remap), umbrella and round trees, reeds. A good reference for `a.terrain.bands`.
- Buildings: round adobe huts with thatch cones, a temple as a stepped clay platform with an open thatched
  pavilion, a guard tower on timber legs with a ladder, a boat hut on stilts over the water. Primitive and
  practical, not ruins.
- Brave carrying logs (wood is the only resource); Fire Warrior with fire in both open hands and **no weapon**;
  Warrior broad with a wooden club; Preacher hooded with a clay rattle; Shaman young and feminine with a turquoise
  mask, feathers and a staff with a turquoise stone.
- Glow only on the spell and the Fire Warrior's fire.

**Does not match / to fix in the next version**
- **Shaman's headdress** reads as a real-world feather war bonnet: the README's "avoid" list forbids real
  regalia. Ask for the *fan-shaped crown* of section 6 instead. Also check that the mask leaves the mouth and
  chin visible.
- **No tribe colour**: wraps and bands are teal/turquoise, the magic colour, not flat blue. The tribe can't be
  read, and the magic colours stop being exclusive to spells.
- **Spell** is a generic orange explosion with a water splash, not the molten-gold drop and turquoise ring wave
  of section 8. (Correction 2026-12-19: section 8 now asks for a flat golden ground shockwave, after v02 showed
  the "molten gold drop" wording gives a liquid stream.)
- **Spy missing** (five of six kinds).
- **Camera** is low (about 30 degrees, close): not the high RTS view; units are oversized next to the huts.
- Warrior: no woven cap with a bristle crest, no hide-ring vest; reads more as a brawler.
- Correction 2026-12-19: the **guard tower on legs with a ladder** and the **boat hut on stilts** are don'ts:
  people enter buildings at a ground-level door and enemies wreck them from inside
  ([building-states.md](../../../../../specifications/building-states.md) section 4).
- Pots by the huts: fine as decoration, but they must not read as food or a resource store.

# Universe comparison — A / B / C / D

**Decision: pending.** No winner is declared. This first pass compares the *written directions* only; it must be
redone against [visual-evaluation.md](../../specifications/visual-evaluation.md) once each universe has gone
through the same steps with the same tool and model (generation-pipeline.md "Order of work": the lineup
`<x>.unit.lineup`, the mixed scene `<x>.env.overview`, then the assembled master board). Scores are left
blank on purpose until then.

| | A — Sunfired Clay | B — Mistwood | C — Reef Lacquer | D — Windloom |
|---|---|---|---|---|
| Look | warm, rounded clay and thatch, hand-sculpted | cool, angular timber and slate, painterly | flat colour, thick outlines, cel-shaded | late-90s low-poly, faceted, chunky pixel textures, dithered palette |
| Proportions | stocky, ~5 heads | tall and lean, ~7.5 heads | big heads, ~3.5 heads | chunky, ~4.5 heads, streamers |
| Magic | gold light + turquoise edges, heavy ground shockwaves | frost white + cyan, thin and sharp, ink smoke | coral + lime painted shapes, cel-animated | cyan + white additive sprites, palette-cycled bands; the wind stops |
| Stylisation | medium-high | medium-low | high | high |

## Strengths
- **A**: warm and welcoming; rounded chunky silhouettes; clay, thatch and timber explain "wood builds everything";
  magic colours appear nowhere else.
- **B**: muted world makes tribe colours and spells pop most; basalt cliffs show height changes clearly; tall
  conifers read at once as wood; the most atmospheric.
- **C**: strongest small-size readability (big heads, thick outlines, oversized props); a distinct, modern
  identity; flat colour suits procedural tools and simple shaders.
- **D**: the cheapest to produce (low polygons, small textures) and the closest to the 34 px sprite scale; the
  rotors mark every building's tribe from any angle; a world with its own logic (wind, stillness as magic's sign).

## Weaknesses
- **A**: warm units on warm ground (value contrast needs care); risk of a generic "cosy village" look; harder
  stretch to cold biomes.
- **B**: lean bodies give fewer pixels at 34 px; dark units on dark moss; desert biomes fit badly; painterly detail
  costs more to produce well; risk of drifting into Viking or Pacific Northwest clichés.
- **C**: a saturated world competes with tribe colours (green tribe vs jungle, red/yellow vs magic); risk of
  becoming cute or toy-like; cultural risk around Pacific islands imagery; outlines must survive the sprite bake.
- **D**: streamers are thin at 34 px (backed by a garment area); the retro look can read as cheap if not
  consistent; the highest clean-room risk, since the original is itself a late-90s 3D game
  ([universe D README](../universes/universe-d/README.md) "Clean room"); a moving village may compete with spells.

## By criterion (first impressions, to be scored after the boards)

| Criterion | A | B | C | D |
|---|---|---|---|---|
| Gameplay readability | good shapes; value contrast to check | best tribe/magic pop; thin silhouettes | best at 34 px; colour competition to check | close to sprite scale; streamers thin |
| Production feasibility | good: simple volumes, soft textures | hardest: painterly surfaces, detail | easiest textures; outlines/toon pipeline needed | easiest: low poly, small textures; palette/dither shader needed |
| Terrain suitability | ramp fits naturally; warm only | ramp and cliffs fit well; cool only | graphic two-tone steps need the most tuning of the height x brightness lookup | flat facets and dithered steps suit the palette lookup; wind streaks as detail noise |
| Character identity | clear, chunky, friendly | elegant, distinct crests and capes | most distinct and expressive | chunky; streamers and headgear carry it |
| Building identity | round drums and cones; functions readable | steep angular lodges; strong silhouettes | domes and cones; may look alike without props | drums with rotors; tribe readable from any angle |
| Magic and VFX potential | weighty, satisfying impacts | most uncanny; contrast with ink smoke | most varied shapes; risk of looking too light | stillness then glow is a clear signal; risk of looking dated |
| Visual coherence | high: one material family | high: one climate and mood | high if saturation is controlled | high if faceting and texture size stay consistent |

## Questions for the decision
1. Which board passes the 34 px silhouette and tribe recolour tests (visual-evaluation tests 1 and 3)?
2. Which one stretches to snow, desert and volcanic levels (test 6)?
3. Which can the team, with Nano Banana and Tripo3D, produce consistently over about 100 assets?
4. Is anything worth carrying from one universe into the chosen one (record it in `selected-direction/`)?

# Iconography: prompts (ChatGPT)

The direction and rules: [../README.md](../README.md). One family per image, **all in the same conversation**, in
this order, so the style carries from one family to the next (generation-pipeline.md "Short prompts"). Start with
`ui.icons.units` in a new conversation; send the others as follow-ups. Fix details one per message afterwards.
Style: v02's carved wood, stone and parchment, until a universe is chosen.

Four families, told apart by their frame:

| Family | What it says | Frame |
|---|---|---|
| Units | who is trained | round medallion, a portrait |
| Training buildings | where a unit is trained | round medallion, the building with its unit's sign |
| Other buildings | what can be built (no unit trained) | a square plan sheet on parchment |
| Spells | what the Shaman casts | a diamond (a square on its point) of carved stone |

### `ui.icons.flat`
- **Shows:** every icon, flat in two colours (owner, after short v01); new conversation, nothing attached; 3:2.
  **Not sent:** the owner asked for the two-colour change in the existing conversation instead (short v03)
- **Prompt:**

  ```
  Flat game icons in two colours only: a cream symbol on a dark brown shape, the same two colours for every icon. Bold simple silhouettes, no shading, no gradient, no texture, no border decoration, no text. Readable at very small size.
  Units, in circles: brave, warrior, fire warrior, preacher, spy, shaman.
  Buildings that train a unit, in circles: warrior hut, fire warrior hut, temple (preacher), spy hut.
  Other buildings, in squares: hut, guard tower, campfire, boat hut, balloon hut.
  Spells, in diamonds: blast, lightning, swarm, whirlwind, firestorm, erosion, swamp, land bridge, flatten, earthquake, volcano, angel of death, hypnotism, invisibility, convert, shield, teleport, bloodlust, armageddon, ghost army.
  Each unit has its own symbol, and the building that trains it shows the same symbol.
  ```

- **Check:** two colours only, flat; every item present; each trained unit and its building share one symbol;
  circles, squares and diamonds as listed.

### `ui.icons.short`
- **Shows:** every icon in one image, the shortest prompt (owner); new conversation, nothing attached; 3:2
- **Prompt:**

  ```
  Game icons for a tribal strategy game, same style, on a plain background, readable at small size.
  Units: brave, warrior, fire warrior, preacher, spy, shaman.
  Buildings that train a unit: warrior hut, fire warrior hut, temple (preacher), spy hut.
  Other buildings: hut, guard tower, campfire, boat hut, balloon hut.
  Spells: blast, lightning, swarm, whirlwind, firestorm, erosion, swamp, land bridge, flatten, earthquake, volcano, angel of death, hypnotism, invisibility, convert, shield, teleport, bloodlust, armageddon, ghost army.
  Each unit has its own symbol, and the building that trains it shows the same symbol.
  ```

- **Check:** every item present; each trained unit and its building share one symbol; then fix details one per
  message (the per-family prompts below hold the rules).

### `ui.icons.short.two-colour`
- **Result:** [ui_icons_short_v03](../generated/images/ui_icons_short_v03.md)
- **Prompt (summary):** a follow-up asking only for two colours.

### `ui.icons.short.restore` (sent: [ui_icons_short_v04](../generated/images/ui_icons_short_v04.md))

  ```
  Same two-colour icons, only add back what is missing: the warrior unit (crossed axes); the four buildings that train a unit, each a building showing the same symbol as its unit (warrior hut: crossed axes, fire warrior hut: torch, temple: ankh, spy hut: Eye of Horus); the flatten spell (rough ground pressed flat). Ghost army as a row of pale marching figures, not an angel. One symbol per unit: the spy is the Eye of Horus only.
  ```

### `ui.icons.short.training-sheet` (next, after short v06: one separate sheet per family, in the same conversation)

The conversation keeps its layout and does not add a row (v04): ask for the missing icons as a **separate sheet**.

  ```
  Now a separate small sheet in exactly the same two-colour style: four icons, the buildings that train a unit, each a simple hut silhouette with its unit's symbol on it: warrior hut with crossed axes, fire warrior hut with a torch, temple with an ankh, spy hut with the Eye of Horus.
  ```

  ```
  Now a separate small sheet in the same style: three ground spells that must not look alike: erosion (a hillside crumbling away), earthquake (the ground split by one deep crack), flatten (bumpy ground pressed into a flat line). And ghost army: several translucent armed warriors, no wings, halo or flames.
  ```

### `ui.icons.training.fix` (next, a follow-up after training v01)

  ```
  Same four icons, change only the buildings' shapes: each its own invented tribal shape, no Greek temple, no columns, no steps: warrior hut low and wide, fire warrior hut with a roof rising like flames, temple tall and pointed, spy hut narrow and slanted. Keep each symbol and the style.
  ```

### `ui.icons.short.fix` (not sent: the owner chose flat two-colour icons, `ui.icons.flat`)

  ```
  Same icons, change only the backgrounds: one neutral warm grey behind every icon, no blue, red, yellow, green or purple.
  ```

  ```
  Same icons, change only the four training buildings: each a different building shape that suits its unit (warrior: low and heavy; fire warrior: rising like flames; temple: tall and pointed; spy: narrow and slanted), each keeping its symbol.
  ```

  ```
  Same icons, change only these: guard tower a plain wooden tower with a lookout, no battlements; boat hut a long shelter on the shore with a canoe beside it; balloon hut a round workshop with no roof and no balloon.
  ```

  ```
  Same icons, change only these spells: flatten, rough ground pressed flat, no machine; land bridge, a strip of land rising out of the water, no stone bridge; convert, a hand of light turning a small figure toward it, no arrows; shield, a glowing dome over a figure, no metal shield; teleport, a figure between two rings of light, no spiral.
  ```

### `ui.icons.units`
- **Shows:** the six units the player commands; new conversation, nothing attached; 3:2
- **Prompt:**

  ```
  A sheet of six game icons for a tribal strategy game, in a row, on a plain dark background. Each icon is a round medallion with a carved wood rim, a portrait of one unit on a plain neutral warm grey ground, readable at small size, the same style for all. Every person wears one small blue element, the tribe colour, and no other blue; no other strong colour in the backgrounds.
  1. Brave: a humble worker, adult, carrying a cut log on the shoulder, empty other hand.
  2. Warrior: broad and strong, a wooden club and a round wooden shield, no metal armour or helmet.
  3. Fire warrior: a fireball held between empty hands, no weapon at all.
  4. Preacher: a long robe, arms open, speaking; a cross on the chest.
  5. Spy: slim, hooded, half the face hidden, an open eye sign on the cloak.
  6. Shaman: a young woman, the most distinctive of all, a half-mask over her eyes and nose that leaves her mouth and chin visible, tall upright feathers, a carved staff.
  No crowns, no bearded chief, no real-world armour.
  ```

- **Check:** six medallions; grey grounds; one blue element each; warrior wooden and tribal; fire warrior unarmed;
  Shaman young, feminine, half-mask (mouth and chin visible), upright feathers.

### `ui.icons.training`
- **Shows:** the four training buildings, each with its unit's sign; a follow-up in the same conversation
- **Prompt:**

  ```
  Same style, a new row of four icons: the training buildings, each a round medallion with a carved wood rim, on the same neutral warm grey ground. Each shows its building, invented and tribal (wood, thatch, hide; no stone Gothic arches, no church), with a blue banner carrying its unit's sign in a lighter tone, the same sign as on the unit's icon:
  1. Warrior training hut: low, wide and heavy, like a shield; sign: a club crossed with a round shield.
  2. Fire warrior training hut: folds rising like flames, a closed roof; sign: a flame.
  3. Temple, where preachers train: the tallest, pointed and reaching upward; sign: a cross.
  4. Spy training hut: narrow, slanted and half hidden; sign: an open eye.
  Each building has one door, at ground level, in the middle of its front; no steps.
  ```

- **Check:** four medallions, each sign matching its unit's icon; tribal buildings, no church or Gothic arch; grey
  grounds; blue only on the banners.

### `ui.icons.buildings`
- **Shows:** the buildings that train no unit, as blueprints; a follow-up in the same conversation
- **Prompt:**

  ```
  Same style, a new row of five icons, a different frame for this family: each a square sheet of parchment with a plan grid and a carved wood edge, the building drawn on it in dark brown ink lines, like a builder's plan. Invented tribal buildings, not real-world ones:
  1. Hut: a small round family hut with a thatched roof, one door.
  2. Guard tower: a tall plain wooden tower with a lookout at the top, no battlements, its door at its foot.
  3. Campfire: a ring of stones with crossed logs and a small fire, open ground around it.
  4. Boat hut: a long boat shelter standing on the shore, a canoe beside it on the water.
  5. Balloon hut: a round workshop with no roof, open to the sky, no balloon on it.
  One door each, at ground level, in the middle of the front, no steps; a small blue banner, the only colour.
  ```

- **Check:** five plan sheets, clearly not medallions; no castle tower, cottage, sailing ship or basket balloon; the
  balloon hut roofless.

### `ui.icons.spells.1`
- **Shows:** the first ten spells; a follow-up in the same conversation
- **Prompt:**

  ```
  Same style, a new set of ten icons, a different frame for this family: each a diamond (a square standing on its point) of carved grey stone, the spell's effect drawn inside as a simple, bold picture, glowing. Magic only in these icons. Use the natural colours of each element; no flat blue, red, yellow or green fills, which are the tribes' colours. No people, no text, no real-world symbols.
  1. Blast: a burst of force pushing outward in a ring.
  2. Lightning: a jagged bolt striking the ground from a dark cloud.
  3. Swarm: a cloud of tiny stinging insects.
  4. Whirlwind: a tall twisting funnel of wind with debris.
  5. Firestorm: burning stones falling from the sky.
  6. Erosion: a piece of ground crumbling and sinking.
  7. Swamp: a pool of dark bubbling mud.
  8. Land bridge: a strip of land rising out of the water between two shores.
  9. Flatten: rough ground pressed perfectly flat.
  10. Earthquake: the ground splitting with a crack.
  ```

### `ui.icons.spells.2`
- **Shows:** the other ten spells; a follow-up in the same conversation
- **Prompt:**

  ```
  Same style and frame, ten more spell icons:
  1. Volcano: a cone erupting with lava.
  2. Angel of death: a dark winged spirit swooping down.
  3. Hypnotism: concentric spiralling rings.
  4. Invisibility: a figure's outline fading into air.
  5. Convert: a hand of light turning a small figure toward it.
  6. Shield: a glowing dome over a small figure.
  7. Teleport: a figure vanishing in one ring of light and appearing in another.
  8. Bloodlust: a fist surrounded by fierce red streaks.
  9. Armageddon: the sky splitting with falling fire over the land.
  10. Ghost army: pale translucent warriors marching.
  ```

- **Check (both spell sets):** diamonds, clearly not medallions or plan sheets; each spell distinct by shape; no flat
  tribe-colour fills; no text.

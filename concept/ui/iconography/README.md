# Iconography (UI, across universes)

**Status:** exploration (2026-12-20). Icons for the build and training panels, not tied to one universe yet: the
chosen universe will redraw them in its own style. Images: [gallery](generated/images/README.md). Prompts:
[prompts/chatgpt.md](prompts/chatgpt.md).

**Four families (owner, 2026-12-20):** units, training buildings, other buildings (hut, tower, campfire, boat and
balloon huts), spells; each with its own frame (the table in the prompts file).

## Style: flat, two colours (owner, 2026-12-20)

After short v01: the medallions have too much detail and too many visuals. Icons are **flat, in two colours**: one
light symbol on one dark ground, the same two colours for every icon, bold silhouettes, no shading, texture,
gradient or ornament. Families are told apart by the outline of the ground (circle, square, diamond), not by
decoration. The tribe colour is not one of the two.

## Three families (owner, 2026-12-20; the third added with v02)

- **Unit icons** say what a building trains: Spy, Fire Warrior (pyro), Preacher, Warrior. A portrait of the unit.
- **Training building icons** say where a unit is trained: the building's silhouette carrying its unit's sign (the
  spy's eye, the fire warrior's flame, the preacher's sign, the warrior's sign), so each pair reads together.
- **Blueprint icons** say what can be built: a drawing of the building on a plan sheet. Tower, Hut, Campfire,
  Balloon (hut), Boat (hut), and in time every building the player builds (the temple and the three training huts
  included; [gameplay-constraints.md](../../../specifications/gameplay-constraints.md) "Buildings").

The families must be told apart at a glance (portrait, building, plan sheet), and each icon within a family by its
silhouette alone, at small size. Open: whether a training building's icon also serves as its blueprint.

## The unit signs, shared with the buildings (2026-12-20)

Each training building carries its unit's sign in the world too, so the building on the map, its icon and the unit's
icon all match (owner). The sign sits **on the building's tribe banner**: the banner's colour says who owns it, the
sign says what it trains. Proposed signs, invented, to confirm:

| Building | Unit | Sign |
|---|---|---|
| Spy training hut | Spy | an open eye |
| Fire warrior training hut | Fire Warrior | a flame |
| Temple | Preacher | a cross (owner: a cross is fine) |
| Warrior training hut | Warrior | a club crossed with a round shield |

Buildings prompts ask for them (generation-pipeline.md "The full building list").

## Sheets (2026-12-20)

One image cannot hold every family: after six tries the training buildings were always folded into the other
buildings' row (short v02 to v06). One sheet per family, in the same conversation: units, training buildings,
other buildings, spells (20, in one sheet or two). **The current set (2026-12-20):**
[short v06](generated/images/ui_icons_short_v06.md) (units, other buildings, spells) +
[training v01](generated/images/ui_icons_training_v01.md) + [ground spells v01](generated/images/ui_icons_spells_ground_v01.md)
(erosion, earthquake, flatten, ghost army, replacing v06's).

## Rules

- **The units follow gameplay-constraints.md "Units"**: the Fire Warrior with no weapon; the Shaman (if she gets an
  icon) young and feminine, half-mask with mouth and chin visible, upright feathers.
- **The Preacher's sign is a cross** (owner, 2026-12-20: "a cross doesn't bother me"); no other religious or
  national symbols.
- **The tribe colours are not icon backgrounds**: blue, red, yellow and green say who owns something
  ([tribe-colour.md](../../../specifications/tribe-colour.md)). Icons use neutral grounds, or the player's own tribe
  colour on all of them at once, never one tribe colour per unit kind.
- **Blueprints show our buildings, not real ones**: the balloon hut is roofless, the boat hut stands on land, the
  tower has no battlements.
- No magic in these icons; spell icons are a later, separate family.

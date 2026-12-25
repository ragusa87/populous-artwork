# Main menu prototype

An animated HTML version of [ui_menu_main_v01](../generated/images/ui_menu_main_v01.md), to iterate on the design.
Open `index.html` in a browser: no build step, no server, no network.

- **Arrows, Enter, Esc**: use the menu. **T**: open the tweaks (menu style, colours, motion, layers, exploded view).
- Tweaks are remembered by the browser. "Copy settings" copies what differs from the defaults; to keep them, put the
  values in `js/config.js`.
- With the system's reduced motion setting, everything starts still.

## Layers, back to front

| Layer | File | Moves |
|---|---|---|
| Sky | `sky.webp` | slow cloud drift |
| Lightning and rays | `bolt.webp`, drawn rays | random strikes, breathing rays |
| Valley | `valley.webp` | parallax |
| Water, waterfall | `water.webp`, `falls.webp` and their `-mask` | flow inside fixed banks |
| Hand | `hand.webp` | floats, presses down when an entry is chosen |
| Ledge | `ledge.webp` | parallax |
| Tree | `tree.webp` | parallax, sway |
| Motes and leaves | drawn | drift, fall |
| Interface | HTML, `logo.svg` traced from the mock-up, `thumb-valley.webp` | intro, selected entry |

All of them are cut from the mock-up by `tools/cut_layers.py` (SAM and Depth Anything for the cut-outs, LaMa to repaint
what was hidden behind the interface, the hand, the ledge and the tree). The repainted parts, mostly under the panels,
are softer than the original.

## Files

- `js/content.js`: every text. `js/config.js`: every tweak and its default. `style.css`: the look.
- `js/motion.js`: the motion curves. `js/scene.js`, `js/menu.js`, `js/tweaks.js`: the picture, the interface, the panel.
- Tests: `node --test tests/*.test.js`
- Font: Fira Code, SIL Open Font License (`fonts/OFL.txt`).

## Placeholders

Every screen behind the entries.

## Changes from the mock-up

The Featured and News panels and the top right Credits button are removed (owner, 2026-12-25).

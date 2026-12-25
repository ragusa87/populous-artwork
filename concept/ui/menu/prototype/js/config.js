(function (root, factory) {
  if (typeof module === 'object') module.exports = factory();
  else root.Config = factory();
})(this, function () {
  const range = (group, label, value, min, max, step) => ({ type: 'range', group, label, value, min, max, step });
  const toggle = (group, label, value) => ({ type: 'toggle', group, label, value });
  const choice = (group, label, value, options) => ({ type: 'choice', group, label, value, options });
  const color = (group, label, value) => ({ type: 'color', group, label, value });

  const SCHEMA = {
    menuStyle: choice('Menu', 'Entries', 'cards', ['cards', 'bare', 'ribbon']),
    accent: color('Menu', 'Accent', '#f0a83c'),
    text: color('Menu', 'Text', '#fbdfa6'),
    panelOpacity: range('Menu', 'Panel opacity', 0.82, 0, 1, 0.01),
    panelBlur: range('Menu', 'Panel blur', 4, 0, 24, 1),
    radius: range('Menu', 'Corner radius', 14, 0, 40, 1),
    gap: range('Menu', 'Entry spacing', 9, 0, 28, 1),
    sidePanels: toggle('Menu', 'Continue Playing', true),

    parallax: range('Motion', 'Parallax', 22, 0, 40, 1),
    hand: range('Motion', 'Hand float', 7, 0, 16, 0.5),
    clouds: range('Motion', 'Cloud drift', 16, 0, 40, 1),
    water: range('Motion', 'Water flow', 5, 0, 12, 0.5),
    sway: range('Motion', 'Tree sway', 0.3, 0, 1.2, 0.05),
    lightning: range('Motion', 'Strikes per minute', 8, 0, 40, 1),
    rays: range('Motion', 'Light rays', 0.5, 0, 1, 0.05),
    motes: range('Motion', 'Motes', 45, 0, 160, 5),
    leaves: range('Motion', 'Falling leaves', 6, 0, 30, 1),

    showSky: toggle('Layers', 'Sky', true),
    showLight: toggle('Layers', 'Lightning and rays', true),
    showValley: toggle('Layers', 'Valley and water', true),
    showHand: toggle('Layers', 'Hand', true),
    showLedge: toggle('Layers', 'Ledge', true),
    showTree: toggle('Layers', 'Tree', true),
    showAir: toggle('Layers', 'Motes and leaves', true),
    showUi: toggle('Layers', 'Interface', true),
    exploded: toggle('Layers', 'Exploded view', false),
  };

  const MOTION_KEYS = Object.keys(SCHEMA).filter((k) => SCHEMA[k].group === 'Motion');
  const defaults = () => Object.fromEntries(Object.entries(SCHEMA).map(([k, f]) => [k, f.value]));

  function valid(field, v) {
    if (field.type === 'range') return typeof v === 'number' && v >= field.min && v <= field.max;
    if (field.type === 'toggle') return typeof v === 'boolean';
    if (field.type === 'choice') return field.options.includes(v);
    return /^#[0-9a-f]{6}$/i.test(v);
  }

  function merge(saved) {
    const out = defaults();
    for (const [k, v] of Object.entries(saved || {})) if (SCHEMA[k] && valid(SCHEMA[k], v)) out[k] = v;
    return out;
  }

  const still = (settings) => ({ ...settings, ...Object.fromEntries(MOTION_KEYS.map((k) => [k, 0])) });

  function changed(settings) {
    const base = defaults();
    return Object.fromEntries(Object.entries(settings).filter(([k, v]) => base[k] !== v));
  }

  return { SCHEMA, defaults, merge, still, changed };
});

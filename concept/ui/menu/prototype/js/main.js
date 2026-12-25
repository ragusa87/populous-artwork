(() => {
  const KEY = 'populous-menu-tweaks';
  const $ = (s) => document.querySelector(s);
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const load = () => { try { return JSON.parse(localStorage.getItem(KEY)); } catch { return null; } };
  const store = (v) => { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch { /* private mode */ } };

  const saved = load();
  const settings = Config.merge(saved || (calm ? Config.still(Config.defaults()) : null));
  const scene = new Scene($('.world'), settings);
  const menu = new Menu($('.ui'), Content, () => scene.press());

  function apply() {
    const root = document.documentElement;
    const vars = { accent: settings.accent, text: settings.text, 'panel-opacity': settings.panelOpacity, 'panel-blur': `${settings.panelBlur}px`, radius: `${settings.radius / 10}rem`, gap: `${settings.gap / 10}rem` };
    for (const [k, v] of Object.entries(vars)) root.style.setProperty(`--${k}`, v);
    root.dataset.menu = settings.menuStyle;
    root.classList.toggle('exploded', settings.exploded);
    $('.side').hidden = !settings.sidePanels;
    for (const el of document.querySelectorAll('[data-show]')) el.hidden = !settings[el.dataset.show];
  }

  const save = () => { apply(); store(Config.changed(settings)); };

  const tweaks = new Tweaks($('.tweaks'), settings, {
    onChange: save,
    actions: {
      replay: () => menu.replay(),
      strike: () => scene.strike(),
      reset: () => { Object.assign(settings, Config.defaults()); save(); tweaks.render(); },
      copy: async (button) => {
        const text = JSON.stringify(Config.changed(settings), null, 2);
        try { await navigator.clipboard.writeText(text); button.textContent = 'Copied'; } catch { button.textContent = 'Copy refused'; }
        setTimeout(() => { button.textContent = 'Copy settings'; }, 1500);
      },
    },
  });

  const toggleTweaks = () => {
    const open = $('.tweaks').toggleAttribute('hidden') === false;
    $('.tweaks-toggle').setAttribute('aria-expanded', open);
  };
  $('.tweaks-toggle').addEventListener('click', toggleTweaks);
  addEventListener('keydown', (ev) => {
    if (ev.key.toLowerCase() === 't' && !ev.ctrlKey && !ev.metaKey && !ev.altKey) toggleTweaks();
  });
  addEventListener('pointermove', (ev) => scene.look((ev.clientX / innerWidth) * 2 - 1, (ev.clientY / innerHeight) * 2 - 1));
  document.documentElement.addEventListener('pointerleave', () => scene.look(0, 0));

  apply();
  menu.replay();
  let last = performance.now();
  requestAnimationFrame(function tick(now) {
    scene.frame(Math.min(0.05, Math.max(0, now - last) / 1000));
    last = now;
    requestAnimationFrame(tick);
  });
})();

(() => {
  const control = (key, f, v) => {
    const id = `t-${key}`;
    if (f.type === 'choice') return `<label for="${id}">${f.label}</label><select id="${id}" data-key="${key}">${f.options.map((o) => `<option ${o === v ? 'selected' : ''}>${o}</option>`).join('')}</select>`;
    if (f.type === 'toggle') return `<label for="${id}">${f.label}</label><input id="${id}" data-key="${key}" type="checkbox" ${v ? 'checked' : ''}>`;
    const limits = f.type === 'range' ? `min="${f.min}" max="${f.max}" step="${f.step}"` : '';
    return `<label for="${id}">${f.label}</label><span><input id="${id}" data-key="${key}" type="${f.type}" ${limits} value="${v}"><output>${v}</output></span>`;
  };

  class Tweaks {
    constructor(root, settings, { onChange, actions }) {
      Object.assign(this, { root, settings, onChange, actions });
      this.render();
      root.addEventListener('input', (ev) => {
        const { key } = ev.target.dataset;
        if (!key) return;
        const { type } = Config.SCHEMA[key];
        const value = type === 'toggle' ? ev.target.checked : type === 'range' ? Number(ev.target.value) : ev.target.value;
        settings[key] = value;
        const out = ev.target.parentElement.querySelector('output');
        if (out && ev.target.parentElement.tagName === 'SPAN') out.textContent = value;
        onChange();
      });
      root.addEventListener('click', (ev) => {
        const name = ev.target.dataset.action;
        if (name) this.actions[name](ev.target);
      });
    }

    render() {
      const groups = {};
      for (const [k, f] of Object.entries(Config.SCHEMA)) (groups[f.group] ||= []).push(control(k, f, this.settings[k]));
      this.root.innerHTML = `
        <div class="actions"><button data-action="replay">Replay intro</button><button data-action="strike">Strike</button>
        <button data-action="copy">Copy settings</button><button data-action="reset">Reset</button></div>
        ${Object.entries(groups).map(([g, rows]) => `<details open><summary>${g}</summary><div class="grid">${rows.join('')}</div></details>`).join('')}`;
    }
  }

  window.Tweaks = Tweaks;
})();

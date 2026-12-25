(() => {
  const entry = ({ id, icon: name, label, hint }) =>
    `<button class="entry" data-id="${id}">${icon(name)}<span><b>${label}</b>${hint ? `<small>${hint}</small>` : ''}</span></button>`;

  const markup = (c) => `
    <header class="brand"><img src="layers/logo.svg" alt=""><h1>${c.title}</h1></header>
    <nav class="menu" aria-label="Main menu">
      <hr>${c.primary.map(entry).join('')}
      <hr>${c.secondary.map(entry).join('')}
    </nav>
    <div class="corner">
      <button class="panel" data-id="credits" aria-label="Credits">${icon('people')}</button>
      <button class="panel" data-id="quit" aria-label="Quit">${icon('power')}</button>
    </div>
    <aside class="side">
      <button class="panel resume" data-id="load">
        <h2>${icon('clock')}Continue Playing</h2>
        <img src="${c.resume.image}" alt="">
        <span><b>${c.resume.name}</b>${c.resume.lines.map((l) => `<small>${l}</small>`).join('')}</span>${icon('arrow')}
      </button>
      <section class="panel featured">
        <h2>${icon('star')}Featured</h2>
        <div class="slide"></div>
        <div class="pager"><button data-step="-1" aria-label="Previous">${icon('left')}</button>
          ${c.featured.map(() => '<i></i>').join('')}
          <button data-step="1" aria-label="Next">${icon('right')}</button></div>
      </section>
      <section class="panel news">
        <h2>${icon('news')}News</h2>
        <dl>${c.news.map(([d, t]) => `<div><dt>${d}</dt><dd>${t}</dd></div>`).join('')}</dl>
        <button class="more" data-id="news">View all news ${icon('arrow')}</button>
      </section>
    </aside>
    <footer>
      <div class="keys"><kbd>↑ ↓</kbd>Navigate<kbd>Enter</kbd>Select<kbd>Esc</kbd>Back</div>
      <div class="legal">${c.legal.map((l) => `<span>${l}</span>`).join('')}</div>
    </footer>
    <section class="panel screen" hidden><h2></h2><p>This screen is not designed yet.</p>
      <button class="back"><kbd>Esc</kbd>Back</button></section>`;

  class Menu {
    constructor(root, content, onActivate) {
      Object.assign(this, { root, content, onActivate, slide: 0 });
      root.innerHTML = markup(content);
      this.entries = [...root.querySelectorAll('.entry')];
      this.screen = root.querySelector('.screen');
      this.select(0);
      this.showSlide(0);

      this.entries.forEach((e, i) => {
        e.addEventListener('pointerenter', () => this.select(i));
        e.addEventListener('focus', () => this.select(i));
      });
      root.addEventListener('click', (ev) => {
        const step = ev.target.closest('[data-step]');
        const target = ev.target.closest('[data-id]');
        if (step) this.showSlide(this.slide + Number(step.dataset.step));
        else if (target) this.open(target.dataset.id);
        else if (ev.target.closest('.back')) this.close();
      });
      addEventListener('keydown', (ev) => this.key(ev));
    }

    select(i) {
      this.index = (i + this.entries.length) % this.entries.length;
      this.entries.forEach((e, k) => e.classList.toggle('selected', k === this.index));
    }

    showSlide(i) {
      const list = this.content.featured;
      this.slide = (i + list.length) % list.length;
      const { image, name, text } = list[this.slide];
      this.root.querySelector('.slide').innerHTML = `<img src="${image}" alt=""><p><b>${name}</b>${text}</p>`;
      this.root.querySelectorAll('.pager i').forEach((d, k) => d.classList.toggle('on', k === this.slide));
    }

    open(id) {
      const found = [...this.content.primary, ...this.content.secondary].find((e) => e.id === id);
      this.screen.querySelector('h2').textContent = found ? found.label : 'News';
      this.returnTo = document.activeElement;
      this.screen.hidden = false;
      this.root.classList.add('away');
      this.screen.querySelector('.back').focus();
      this.onActivate(id);
    }

    close() {
      if (this.screen.hidden) return;
      this.screen.hidden = true;
      this.root.classList.remove('away');
      if (this.returnTo) this.returnTo.focus();
    }

    key(ev) {
      if (ev.target.closest('.tweaks')) return;
      if (ev.key === 'Escape') return this.close();
      const step = { ArrowDown: 1, ArrowUp: -1 }[ev.key];
      if (step && this.screen.hidden) {
        ev.preventDefault();
        this.select(this.index + step);
        this.entries[this.index].focus();
      } else if (ev.key === 'Enter' && document.activeElement === document.body) {
        this.entries[this.index].click();
      }
    }

    replay() {
      this.root.classList.remove('enter');
      void this.root.offsetWidth;
      this.root.classList.add('enter');
      clearTimeout(this.entering);
      this.entering = setTimeout(() => this.root.classList.remove('enter'), 1900);
    }
  }

  window.Menu = Menu;
})();

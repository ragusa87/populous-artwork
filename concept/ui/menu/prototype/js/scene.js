(() => {
  const W = 1730, H = 909;
  const PRESS = 16;
  const PIVOT = { hand: [25, -50], tree: [-50, 25] };
  const DEPTH = { sky: 0.15, light: 0.2, valley: 0.4, hand: 0.75, ledge: 1, tree: 1.25, air: 1.5 };
  const WATER = { x: 610, y: 320, w: 600, h: 264 };
  const FALLS = { x: 680, y: 446, w: 52, h: 70 };
  const STRIKES = [{ x: 530, y: 160, s: 1 }, { x: 640, y: 158, s: -0.8 }, { x: 455, y: 140, s: 1.1 }];
  const { flow, parallax, cover, boltLight, nextStrike, press, approach } = Motion;

  const image = (name) => Object.assign(new Image(), { src: `layers/${name}.webp` });

  // The picture moves under a fixed mask, so the banks never move.
  class Flow {
    constructor(canvas, name, box) {
      Object.assign(canvas, { width: box.w, height: box.h });
      Object.assign(canvas.style, {
        left: `${(box.x / W) * 100}%`, top: `${(box.y / H) * 100}%`,
        width: `${(box.w / W) * 100}%`, height: `${(box.h / H) * 100}%`,
      });
      this.ctx = canvas.getContext('2d');
      this.box = box;
      this.texture = image(name);
      this.mask = image(`${name}-mask`);
    }

    draw(time, period, dx, dy) {
      const { ctx, box, texture, mask } = this;
      if (!texture.complete || !mask.complete) return;
      const [a, b] = flow(time, period);
      ctx.globalCompositeOperation = 'source-over';
      ctx.clearRect(0, 0, box.w, box.h);
      ctx.globalAlpha = 1;
      ctx.drawImage(texture, a.shift * dx, a.shift * dy);
      ctx.globalAlpha = b.weight;
      ctx.drawImage(texture, b.shift * dx, b.shift * dy);
      ctx.globalAlpha = 1;
      ctx.globalCompositeOperation = 'destination-in';
      ctx.drawImage(mask, 0, 0);
    }
  }

  class Particles {
    constructor(spawn, step, draw) {
      Object.assign(this, { spawn, step, draw, items: [] });
    }

    update(ctx, count, dt, time) {
      while (this.items.length < count) this.items.push(this.spawn(true));
      this.items.length = Math.min(this.items.length, count);
      this.items.forEach((p, i) => {
        if (!this.step(p, dt, time)) this.items[i] = this.spawn(false);
        else this.draw(ctx, p, time);
      });
    }
  }

  const rnd = (a, b) => a + Math.random() * (b - a);

  const motes = () => new Particles(
    (first) => ({ x: rnd(420, 1320), y: first ? rnd(150, H) : rnd(560, H), r: rnd(0.7, 2.1), v: rnd(6, 20), p: rnd(0, 6.3), age: first ? rnd(0, 8) : 0, life: rnd(9, 18) }),
    (p, dt, t) => { p.age += dt; p.y -= p.v * dt; p.x += Math.sin(t * 0.6 + p.p) * 9 * dt; return p.age < p.life; },
    (ctx, p, t) => {
      ctx.globalAlpha = Math.sin(Math.PI * p.age / p.life) * (0.45 + 0.3 * Math.sin(t * 2 + p.p));
      ctx.fillStyle = '#ffdf9a';
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.3); ctx.fill();
    });

  const leaves = () => new Particles(
    (first) => ({ x: rnd(300, 830), y: first ? rnd(40, H) : rnd(20, 80), s: rnd(3, 6), v: rnd(24, 46), p: rnd(0, 6.3), c: Math.random() < 0.5 ? '#6f6a2c' : '#a07a35' }),
    (p, dt, t) => { p.y += p.v * dt; p.x += (14 + Math.sin(t * 1.3 + p.p) * 34) * dt; return p.y < H + 20; },
    (ctx, p, t) => {
      ctx.save();
      ctx.globalAlpha = 0.85;
      ctx.translate(p.x, p.y);
      ctx.rotate(Math.sin(t * 1.3 + p.p) * 1.1 + p.p);
      ctx.scale(1, 0.35 + 0.3 * Math.sin(t * 2.1 + p.p));
      ctx.fillStyle = p.c;
      ctx.beginPath(); ctx.ellipse(0, 0, p.s, p.s * 0.55, 0, 0, 6.3); ctx.fill();
      ctx.restore();
    });

  function drawRays(ctx, time, strength) {
    if (!strength) return;
    [[-250, 60], [-150, 95], [-50, 70], [60, 110], [150, 60]].forEach(([spread, width], i) => {
      const x = 1080, y = 40, bottom = 470;
      const g = ctx.createLinearGradient(0, y, 0, bottom);
      g.addColorStop(0.2, 'rgba(255,226,160,.42)');
      g.addColorStop(1, 'rgba(255,214,140,0)');
      ctx.globalAlpha = strength * (0.5 + 0.5 * Math.sin(time * (0.23 + i * 0.05) + i * 1.9));
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.moveTo(x + spread * 0.25 - 12, y); ctx.lineTo(x + spread * 0.25 + 12, y);
      ctx.lineTo(x + spread + width, bottom); ctx.lineTo(x + spread - width, bottom);
      ctx.fill();
    });
  }

  class Scene {
    constructor(root, settings) {
      this.settings = settings;
      this.layers = Object.fromEntries(Object.keys(DEPTH).map((k) => [k, root.querySelector(`[data-layer=${k}]`)]));
      this.drift = root.querySelector('.drift');
      this.water = new Flow(root.querySelector('.water'), 'water', WATER);
      this.falls = new Flow(root.querySelector('.falls'), 'falls', FALLS);
      this.light = this.context('light');
      this.air = this.context('air');
      this.bolt = image('bolt');
      this.motes = motes();
      this.leaves = leaves();
      this.pointer = { x: 0, y: 0 };
      this.eye = { x: 0, y: 0 };
      this.pressedAt = -10;
      this.struckAt = -10;
      this.strikeAt = null;
      this.time = 0;
    }

    context(name) {
      const canvas = this.layers[name];
      Object.assign(canvas, { width: W, height: H });
      return canvas.getContext('2d');
    }

    look(x, y) { this.pointer = { x, y }; }
    press() { this.pressedAt = this.time; }

    strike() {
      this.struckAt = this.time;
      this.strikeSpot = STRIKES[Math.floor(Math.random() * STRIKES.length)];
    }

    frame(dt) {
      const s = this.settings;
      const t = (this.time += dt);
      this.eye.x = approach(this.eye.x, this.pointer.x, dt, 3);
      this.eye.y = approach(this.eye.y, this.pointer.y, dt, 3);
      this.place(t, s);

      const [a, b] = flow(t, 40);
      this.drift.parentElement.style.setProperty('--shift', `${(a.shift * s.clouds) / W * 100}%`);
      this.drift.style.transform = `translateX(${(b.shift - a.shift) * s.clouds / W * 100}%)`;
      this.drift.style.opacity = b.weight;

      this.water.draw(t, 5, s.water * 2, s.water * 0.5);
      this.falls.draw(t, 1.1, 0, s.water * 4);
      this.drawLight(t, s);
      this.air.clearRect(0, 0, W, H);
      this.motes.update(this.air, s.motes, dt, t);
      this.leaves.update(this.air, s.leaves, dt, t);
    }

    // How far a layer moves on its own, on top of the parallax, and how much it turns.
    ownMotion(name, t, s) {
      if (name === 'hand') {
        return {
          x: Math.sin(t * 0.43) * s.hand * 0.6,
          y: Math.sin(t * 0.7) * s.hand + press(t - this.pressedAt) * PRESS,
          turn: Math.sin(t * 0.5) * s.hand * 0.06,
          reach: s.hand * 1.5 + PRESS,
        };
      }
      if (name === 'tree') return { x: 0, y: 0, turn: (Math.sin(t * 0.6) + 0.4 * Math.sin(t * 1.7)) * s.sway, reach: s.sway * 34 };
      if (name === 'sky') return { x: 0, y: 0, turn: 0, reach: s.clouds / 2 };
      return { x: 0, y: 0, turn: 0, reach: 0 };
    }

    place(t, s) {
      for (const [name, el] of Object.entries(this.layers)) {
        const own = this.ownMotion(name, t, s);
        const p = parallax(this.eye, DEPTH[name], s.parallax);
        const most = parallax({ x: -1, y: -1 }, DEPTH[name], s.parallax);
        const scale = cover(most.x + own.reach, most.y + own.reach, W, H);
        const [px, py] = PIVOT[name] || [0, 0];
        const turn = own.turn ? ` translate(${px}%, ${py}%) rotate(${own.turn}deg) translate(${-px}%, ${-py}%)` : '';
        const x = `calc(${(p.x + own.x) / W * 100}% + var(--shift, 0%))`;
        el.style.transform = `translate3d(${x}, ${(p.y + own.y) / H * 100}%, var(--z)) scale(${scale})${turn}`;
      }
    }

    drawLight(t, s) {
      const ctx = this.light;
      if (this.rate !== s.lightning) {
        this.rate = s.lightning;
        this.strikeAt = nextStrike(t, s.lightning, Math.random);
      }
      if (t >= this.strikeAt) {
        this.strike();
        this.strikeAt = nextStrike(t, s.lightning, Math.random);
      }
      ctx.globalAlpha = 1;
      ctx.clearRect(0, 0, W, H);
      const glow = boltLight(t - this.struckAt);
      if (glow && this.bolt.complete) {
        const { x, y, s: scale } = this.strikeSpot;
        const g = ctx.createRadialGradient(x + 60, y + 20, 10, x + 60, y + 20, 420);
        g.addColorStop(0, 'rgba(214,190,255,.55)');
        g.addColorStop(1, 'rgba(160,140,230,0)');
        ctx.globalAlpha = glow;
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, W, 480);
        ctx.save();
        ctx.translate(x + 70, y);
        ctx.scale(scale, Math.abs(scale));
        ctx.drawImage(this.bolt, -70, 0);
        ctx.restore();
      }
      drawRays(ctx, t, s.rays);
    }
  }

  window.Scene = Scene;
})();

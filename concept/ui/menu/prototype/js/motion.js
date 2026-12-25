(function (root, factory) {
  if (typeof module === 'object') module.exports = factory();
  else root.Motion = factory();
})(this, function () {
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
  const fract = (v) => v - Math.floor(v);

  // Two copies half a cycle apart; each one jumps back only while its weight is 0.
  function flow(time, period) {
    const a = fract(time / period);
    const b = fract(a + 0.5);
    const weight = (p) => 1 - Math.abs(2 * p - 1);
    return [
      { shift: a - 0.5, weight: weight(a) },
      { shift: b - 0.5, weight: weight(b) },
    ];
  }

  function parallax(pointer, depth, strength) {
    return { x: -pointer.x * depth * strength, y: -pointer.y * depth * strength * 0.6 };
  }

  // Smallest scale that hides the edges of a w x h layer moving by up to (x, y).
  const cover = (x, y, w, h) => 1 + 2 * Math.max(x / w, y / h);

  // Strike, short dark gap, weaker re-strike, decay. t in seconds since the strike.
  function boltLight(t) {
    if (t < 0 || t > 0.9) return 0;
    if (t < 0.07) return 1;
    if (t < 0.12) return 0.15;
    if (t < 0.2) return 0.8;
    return 0.8 * Math.pow(1 - (t - 0.2) / 0.7, 2);
  }

  function nextStrike(now, perMinute, random) {
    if (perMinute <= 0) return Infinity;
    return now + (60 / perMinute) * (0.5 + random());
  }

  // Dip of the hand after an activation, 0 to 1 and back.
  function press(t) {
    if (t < 0 || t > 0.9) return 0;
    return Math.sin(Math.PI * Math.pow(t / 0.9, 0.55));
  }

  const approach = (from, to, dt, rate) => from + (to - from) * (1 - Math.exp(-rate * dt));

  return { clamp, fract, flow, parallax, cover, boltLight, nextStrike, press, approach };
});

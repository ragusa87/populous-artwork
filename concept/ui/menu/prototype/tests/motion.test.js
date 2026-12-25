const test = require('node:test');
const assert = require('node:assert/strict');
const M = require('../js/motion.js');

test('flow weights always add up to 1', () => {
  for (let t = 0; t < 20; t += 0.37) {
    const [a, b] = M.flow(t, 7);
    assert.ok(Math.abs(a.weight + b.weight - 1) < 1e-9);
  }
});

test('a flow copy is invisible when it jumps back', () => {
  const [a] = M.flow(6.9999, 7);
  assert.ok(a.weight < 1e-3);
  assert.equal(M.flow(0, 7)[0].weight, 0);
});

test('parallax moves near layers more, against the pointer', () => {
  const far = M.parallax({ x: 1, y: 1 }, 0.2, 20);
  const near = M.parallax({ x: 1, y: 1 }, 1.2, 20);
  assert.ok(near.x < far.x && far.x < 0);
});

test('lightning is dark before and after a strike', () => {
  assert.equal(M.boltLight(-1), 0);
  assert.equal(M.boltLight(0), 1);
  assert.equal(M.boltLight(2), 0);
});

test('no strike is scheduled at rate 0', () => {
  assert.equal(M.nextStrike(3, 0, () => 0.5), Infinity);
  assert.equal(M.nextStrike(3, 60, () => 0.5), 4);
});

test('the hand press starts and ends at rest', () => {
  assert.equal(M.press(0), 0);
  assert.ok(M.press(0.3) > 0.5);
  assert.ok(M.press(0.9) < 1e-9);
});

test('cover hides the edges at the furthest move', () => {
  const [w, h, x, y] = [1730, 909, 27, 30];
  const scale = M.cover(x, y, w, h);
  assert.ok((w * scale - w) / 2 >= x - 1e-9 && (h * scale - h) / 2 >= y - 1e-9);
  assert.equal(M.cover(0, 0, w, h), 1);
});

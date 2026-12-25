const test = require('node:test');
const assert = require('node:assert/strict');
const C = require('../js/config.js');

test('merge keeps valid values and drops the rest', () => {
  const s = C.merge({ parallax: 10, hand: 999, accent: 'red', menuStyle: 'bare', unknown: 1 });
  assert.equal(s.parallax, 10);
  assert.equal(s.hand, C.defaults().hand);
  assert.equal(s.accent, C.defaults().accent);
  assert.equal(s.menuStyle, 'bare');
  assert.ok(!('unknown' in s));
});

test('changed settings restore the full state', () => {
  const s = { ...C.defaults(), rays: 0.2, showHand: false };
  assert.deepEqual(C.changed(s), { rays: 0.2, showHand: false });
  assert.deepEqual(C.merge(C.changed(s)), s);
});

test('still stops every motion and survives merge', () => {
  const s = C.merge(C.still(C.defaults()));
  assert.equal(s.parallax + s.lightning + s.motes, 0);
  assert.equal(s.panelOpacity, C.defaults().panelOpacity);
});

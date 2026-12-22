'use strict';

const assert = require('node:assert/strict');
const { storedView } = require('./geometry.js');

function check(view, u, v, x, y) {
    for (const [actual, expected] of [
        [view.inverse(u, v), [x, y]],
        [view.forward(x, y), [u, v]],
    ]) {
        assert.ok(actual && Math.hypot(actual[0] - expected[0], actual[1] - expected[1]) < 1e-6,
            `Expected [${expected}], got ${actual}`);
    }
}

// 01-orientation/development/regions.csv:700 and rings.csv:72, s123-036.
// North falls at 160 + 1175 - 850 = 485. At v=97 the radius is 187 + 20.
const outward = storedView({
    kind: 'ring', box: [896, 2336, 1504, 2944], width: 1495, height: 234, ccw: 0,
    cx: 1200, cy: 2640, radius: 187, overlap: 160,
    arc: { width: 964, height: 234, u_offset: 850, period: 1175, start_deg: 228, end_deg: 490 },
});
check(outward, 485 - 1175 / 4, 97, 993, 2640);
check(outward, 485, 97, 1200, 2433);
check(outward, 485 + 1175 / 4, 97, 1407, 2640);
assert.equal(outward.forward(1200, 2847), null); // South lies on the ring, outside the arc.
assert.equal(outward.forward(1200, 2600), null); // North, inside the central hole.

// 01-orientation/development/regions.csv:764 and rings.csv:84, s124-010.
// North falls at 160 - (-863) = 1023. Clockwise moves left, outward moves down.
const inward = storedView({
    kind: 'ring', box: [1856, 1231, 3428, 2803], width: 4423, height: 266, ccw: 180,
    cx: 2642, cy: 2017, radius: 653, overlap: 160,
    arc: { width: 1533, height: 266, u_offset: -863, period: 4103, start_deg: 320, end_deg: 445 },
});
const d = 673; // v=153 is 20 pixels below the middle.
check(inward, 1023 - 4103 / 6, 153, 2642 + d * Math.sqrt(3) / 2, 2017 - d / 2);
check(inward, 1023, 153, 2642, 2017 - d);
check(inward, 1023 + 4103 / 12, 153, 2642 - d / 2, 2017 - d * Math.sqrt(3) / 2);
assert.equal(inward.forward(2642 - d, 2017), null); // West lies outside the arc.
assert.equal(inward.forward(2642, 1817), null);

const {corners,ringHit,spiralMap} = require('./geometry.js');
global.window = {};
require('./records.js');
const {occurrences,spiral} = window.dictionary;
const rings = occurrences.filter(o => o.stored?.kind==='ring');
const hits = (n,x,y) => rings.filter(o => o.scan===n && ringHit(corners([x,y,x+1,y+1]),o.stored)).map(o=>o.id);
for (const key of ['s121-021','s121-022']) assert.ok(hits(121,3670,2635).includes(key));
for (const key of ['s123-089','s123-090']) assert.ok(hits(123,20,1460).includes(key));
assert.ok(hits(127,2620,1742).includes('s127-048'));
assert.ok(!hits(121,3670,1490).includes('s121-021'));
assert.ok(!hits(124,2787,2361).includes('s124-009'));
for (const {stored:v,id} of rings) {
  const map = storedView(v), w = (v.arc ?? v).width;
  for (const u of [54.5, w/2, w-54.5]) {
    const p = map.inverse(u, v.height/2);
    const q = map.forward(...p);
    const diff = Math.abs(q[0]-u) % (v.width-2*v.overlap);
    assert.ok(Math.min(diff,v.width-2*v.overlap-diff)<1e-6 && Math.abs(q[1]-v.height/2)<1e-6,id);
  }
}
const s = spiralMap(spiral);
for (const i of [0,500,1100,2024,2428]) for (const j of [1,87,88,174]) {
  const p = s.inverse(i,j);
  assert.ok(s.forward(...p).some(([x,y])=>x===i+.5 && y===j+.5));
}
console.log('Development arc and spiral maps passed, including crossing north and off-frame centres.');

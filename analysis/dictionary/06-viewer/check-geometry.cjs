'use strict';

const assert = require('node:assert/strict');
const { view } = require('./geometry.js');

// Synthetic 8 × 6 crop. Integer coordinates mark pixel edges. The right
// and bottom edges delimit the crop even though the last pixels lie inside.
// Scan points run clockwise from top left, then two pixel centres 5 px apart.
const box = [101, 203, 109, 209];
const scan = [[101, 203], [109, 203], [109, 209], [101, 209], [102.5, 205.5], [106.5, 208.5]];

function near(actual, expected, label) {
  assert.ok(Number.isFinite(actual) && Math.abs(actual - expected) < 1e-9,
    `${label} expected ${expected}, got ${actual}`);
}

function point(actual, expected, label) {
  assert.ok(Array.isArray(actual) && actual.length === 2, label);
  near(actual[0], expected[0], label + ' x');
  near(actual[1], expected[1], label + ' y');
}

function check(degrees, size, expected) {
  const crop = view(box, degrees);
  point([crop.width, crop.height], size, `${degrees}° size`);
  const mapped = scan.map((source, i) => {
    const label = `${degrees}° scan (${source})`;
    const result = crop.forward(...source);
    point(result, expected[i], label + ' forward');
    point(crop.inverse(...expected[i]), source, label + ' inverse');
    point(crop.inverse(...result), source, label + ' round trip');
    return result;
  });
  const [a, b] = mapped.slice(4);
  near(Math.hypot(b[0] - a[0], b[1] - a[1]), 5, `${degrees}° length`);
}

// With y down, the rightward edge points up after a positive quarter turn.
check(0, [8, 6], [[0, 0], [8, 0], [8, 6], [0, 6], [1.5, 2.5], [5.5, 5.5]]);
check(90, [6, 8], [[0, 8], [0, 0], [6, 0], [6, 8], [2.5, 6.5], [5.5, 2.5]]);
check(180, [8, 6], [[8, 6], [0, 6], [0, 0], [8, 0], [6.5, 3.5], [2.5, 0.5]]);
check(270, [6, 8], [[6, 0], [6, 8], [0, 8], [0, 0], [3.5, 1.5], [0.5, 5.5]]);

// 30° projects the top edge 4 px upward and the left edge 3 px rightward.
// The remaining projections follow from the long leg of a 30–60–90 triangle.
const c = Math.sqrt(3) / 2;
check(30, [8*c + 3, 4 + 6*c], [
  [0, 4], [8*c, 0], [8*c + 3, 6*c], [3, 4 + 6*c],
  [1.5*c + 1.25, 3.25 + 2.5*c], [5.5*c + 2.75, 1.25 + 5.5*c],
]);

// Clockwise 45° puts the lower left corner furthest left. Each unit along
// either edge travels an equal distance along both view axes.
const s = Math.SQRT1_2;
check(-45, [14*s, 14*s], [
  [6*s, 0], [14*s, 8*s], [8*s, 14*s], [0, 6*s], [5*s, 4*s], [6*s, 11*s],
]);

// Stored PNGs follow ../01-orientation/interface.md. The dimensions include
// padding. The centre of this 10 × 10 raster coincides with (105, 206).
const { storedView } = require('./geometry.js');
const padded = storedView({ kind: 'box', box, ccw: 30, width: 10, height: 10 });
function pair(transform, source, pixel, label) {
  point(transform.inverse(...pixel), source, label + ' inverse');
  point(transform.forward(...source), pixel, label + ' forward');
}
pair(padded, [105, 206], [5, 5], 'padded centre');
// A 1.5 px right step and a 0.5 px upward step along the rotated axes.
pair(padded, [105 + 1.5*c + 0.25, 206 + 0.75 - 0.5*c], [6.5, 4.5], 'padded interior');
assert.equal(padded.inverse(0.5, 0.5), null, 'white corner');
assert.equal(padded.forward(109.25, 206), null, 'outside source box but inside raster');

// 80 central columns at 20 per quadrant, with 12 repeated on each side.
// The two upper diagonals occur twice. Only their central copies may be
// returned by forward(). A half turn reverses both axes of the strip.
const ring = {
  kind: 'ring', box: [161, 117, 241, 197], cx: 201, cy: 157,
  radius: 30, width: 104, height: 20, overlap: 12,
};
const outward = storedView({ ...ring, ccw: 0 });
const inward = storedView({ ...ring, ccw: 180 });
pair(outward, [234.5, 157], [32, 6.5], 'outward right');
pair(inward, [234.5, 157], [72, 13.5], 'inward right');
pair(outward, [173.5, 157], [72, 12.5], 'outward left');
pair(inward, [173.5, 157], [32, 7.5], 'inward left');
pair(outward, [201, 190], [52, 7], 'outward bottom');
pair(inward, [201, 190], [52, 13], 'inward bottom');

const upperRight = [201 + 32*s, 157 - 32*s];
const upperLeft = [201 - 32*s, 157 - 32*s];
pair(outward, upperRight, [22, 8], 'outward upper right');
pair(outward, upperLeft, [82, 8], 'outward upper left');
pair(inward, upperRight, [82, 12], 'inward upper right');
pair(inward, upperLeft, [22, 12], 'inward upper left');
point(outward.inverse(102, 8), upperRight, 'outward right overlap');
point(outward.inverse(2, 8), upperLeft, 'outward left overlap');
point(inward.inverse(2, 12), upperRight, 'inward left overlap');
point(inward.inverse(102, 12), upperLeft, 'inward right overlap');

for (const strip of [outward, inward]) {
  assert.equal(strip.inverse(-0.5, 8), null, 'before strip');
  assert.equal(strip.inverse(104.5, 8), null, 'after strip');
  assert.equal(strip.inverse(32, -0.5), null, 'above strip');
  assert.equal(strip.inverse(32, 20.5), null, 'below strip');
  assert.equal(strip.forward(216, 157), null, 'inside central hole');
  assert.equal(strip.forward(231, 187), null, 'inside box but beyond outer radius');
}

const { corners, area, clip, bounds } = require('./geometry.js');
const upright = view([100,200,160,240],90);
const selection = corners([6,11,15,23]).map(p => upright.inverse(...p));
assert.deepEqual(bounds(selection),[137,206,149,215]);
assert.equal(area(clip(selection,[149,206,157,221])),0);
assert.equal(area(clip(selection,[140,200,159,212])),54);
const diamond = [[0,5],[5,0],[10,5],[5,10]];
assert.equal(area(clip(diamond,[0,0,2,2])),0);
assert.equal(area(clip(diamond,[5,0,10,10])),25);

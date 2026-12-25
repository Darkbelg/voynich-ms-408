'use strict'

// D113 coverage only. No look-ahead, no query of any continuation.
const {pages} = require('../../parallel/inventory.cjs')
const fs = require('node:fs')
const path = require('node:path')
const assert = require('node:assert/strict')
const file = name => fs.readFileSync(path.join(__dirname, '../..', name), 'utf8')
const [header, ...records] = file('reference-plan/seventh/variant/whole.tsv').trimEnd().split('\n')
const cols = header.split('\t')
const reserved = new Set([10, 95, 137, 140, 144, 145, 175]) // worked examples
for (const n of [48,65,66,67,68]) {
  const fields = records[n-2].split('\t')
  for (const k of ['a_s_scan','a_l_scan','b_s_scan','b_l_scan'])
    reserved.add(Number(fields[cols.indexOf(k)]))
}
// Opposite sides and overlapping panels, then sheet partners as in independent.md.
const blocks = []
let previous = new Set()
for (const row of file('dictionary/10-review/corpus/sources.csv').split('\n').slice(1)) {
  const [id, label] = row.split(',')
  const scan = Number(id)
  if (scan < 3 || scan > 206) continue
  const leaves = scan >= 155 && scan <= 158 ? [85,86] :
    Array.from(label.matchAll(/(\d+)[rv]/g), m => Number(m[1]))
  assert(leaves.length > 0)
  if (!leaves.some(f => previous.has(f))) blocks.push({scans:[], leaves:new Set()})
  const block = blocks.at(-1)
  block.scans.push(scan)
  for (const f of leaves) block.leaves.add(f)
  previous = new Set(leaves)
}
const partners = [[4,5],[33,40],[41,48],[43,46],[75,84],[76,83],[77,82],[78,81],[79,80],
  [99,102],[100,101],[103,116],[105,114],[108,111]]
const linked = new Set()
for (let old = -1; old !== reserved.size; ) {
  old = reserved.size
  for (const {scans,leaves} of blocks)
    if (scans.some(s => reserved.has(s))) for (const f of leaves) linked.add(f)
  for (const pair of partners)
    if (pair.some(f => linked.has(f))) for (const f of pair) linked.add(f)
  for (const {scans,leaves} of blocks)
    if ([...leaves].some(f => linked.has(f))) for (const s of scans) reserved.add(s)
}
console.log('reserved scans', [...reserved].sort((a,b) => a-b).join(' '))

const target = ['G87','G3','G57','G63','G87','G3','G296','G64','G75']
const segments = new Map()
for (const row of file('dictionary/10-review/visual/symbols/current/words.tsv').trimEnd().split('\n').slice(1)) {
  const [word,,,segment] = row.split('\t',4)
  segments.set(Number(word), Number(segment))
}
const trials = []
let windows = 0, pairs = 0
console.log('scan row first last x1 y1 x2 y2 tips open_or_tentative boundaries disposition')
for (const {scan,marks} of pages({mode:'forms'})) {
  // Keep the book's horizontal rows only. Preserve separate parts and count
  // a joined position once. The endpoint map records no run lengths.
  const first = new Map(), last = new Map()
  const body = marks.filter(m => m.line != null && !m.feature && ['form','open'].includes(m.status))
  for (const m of body) {
    if (!first.has(m.word)) first.set(m.word,m)
    last.set(m.word,m)
  }
  const queue = []
  for (const m of body) {
    assert(segments.has(m.word))
    if (queue.length && (m.line !== queue[0].line ||
        segments.get(m.word) !== segments.get(queue[0].word))) queue.length = 0
    queue.push(m)
    if (queue.length < 9) continue
    if (queue.length > 9) queue.shift()
    windows++
    const whole = first.get(queue[0].word) === queue[0] &&
      last.get(queue[0].word) === queue[3] && first.get(m.word) === queue[4] && last.get(m.word) === m
    if (whole) pairs++
    const unknown = t => t.status === 'open' || t.tentative
    if (!queue.every((t,i) => t.code === target[i] || unknown(t))) continue
    const box = [0,1,2,3].map(i => (i<2 ? Math.min : Math.max)(...queue.map(t => t.box[i])))
    const unresolved = queue.filter(unknown)
    const disposition = reserved.has(scan) ? 'reserved' :
      !whole ? 'internal' : unresolved.length ? 'unresolved' : 'eligible'
    if (disposition === 'eligible') trials.push(scan)
    const address = t => [t.id,...t.aliases].join('+') + (t.part ? '.' + t.part : '')
    console.log(scan, m.line, address(queue[0]), address(m), ...box,
      [queue[1],queue[5]].map(t => t.variant || '-').join('/'),
      unresolved.map(address).join(',') || '-', whole ? '4+5' : 'other', disposition)
  }
}
const sheets = new Set(trials.map(s => {
  const {leaves} = blocks.find(b => b.scans.includes(s))
  const pair = partners.find(p => p.some(f => leaves.has(f)))
  assert(leaves.size === 1 && pair, 'Review new sheet assignment for scan ' + s)
  return pair.join('/')
}))
console.log({windows, pairs, trials, sheets:sheets.size})

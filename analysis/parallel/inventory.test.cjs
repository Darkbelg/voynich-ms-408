'use strict'

// node analysis/parallel/inventory.test.cjs
const {test} = require('node:test')
const assert = require('node:assert/strict')
const vm = require('node:vm')
const fs = require('node:fs')
const path = require('node:path')
const {pages} = require('./inventory.cjs')

const read = file => fs.readFileSync(path.join(__dirname, file), 'utf8')
const book = JSON.parse(read('book.js').split('const book=')[1].replace(/;\s*$/, ''))
const outside = new Set(read('outside.csv').trim().split('\n').slice(1).map(row => +row.split(',')[1]))

// Capture each existing CLI in its own context without shell pipes or files.
function output(file, args) {
  const filename = path.resolve(__dirname, file)
  const main = {exports: {}}
  const load = require('node:module').createRequire(filename)
  load.main = main
  const chunks = []
  const stdout = {write: s => chunks.push(s)}
  vm.runInNewContext(read(file), {
    module: main, require: load, __dirname: path.dirname(filename),
    process: {argv: ['node', filename, ...args], stdout}
  }, {filename})
  return chunks.join('').trimEnd().split('\n')
}

test('whole positions cover every original ink on exactly one panel', () => {
  const count = {form: 0, separate: 0, open: 0, folio: 0}
  const slants = [0,0,0,0]
  const seen = new Set()
  let scans = 0, panels = 0
  for (const p of pages()) {
    const {scan, byInk, marks} = p
    const pg = book.pages[scans++]
    assert.equal(scan, pg.scan)
    assert.equal(byInk.size, pg.size)
    panels += p.panels.length
    for (const id of byInk.keys()) {
      assert(!seen.has(id) && !outside.has(id))
      seen.add(id)
    }
    for (const [id, other] of [...(pg.shared || []), ...(pg.joined || [])]) {
      assert.deepEqual(byInk.get(id), byInk.get(other))
      assert.equal(byInk.get(other)[0].id, id)
    }
    for (const m of marks) {
      count[m.status]++
      assert.equal(m.panels.length, 1)
      assert(p.panels.includes(m.panels[0]))
      assert(byInk.get(m.id).includes(m))
      assert.equal(m.code, m.status === 'form' ? book.codes[m.group] : null)
      if (m.variant) {
        const variant = book.variants[m.variant]
        assert.equal(variant.group, m.group)
        assert.equal(m.formToken, variant.symbol)
      }
      if (m.code === 'G13') {
        slants[m.slants]++
        assert.equal(m.token === '?', m.slants === 0)
      }
    }
    for (const [id, [variant, contact]] of Object.entries(pg.returnTips || {})) {
      const [m] = byInk.get(+id)
      assert.equal(m.code, 'G13')
      assert.equal(m.returnVariant, variant)
      assert.equal(m.contact, contact)
    }
    assert.equal(marks.filter(m => m.status === 'folio').map(m => m.token).join(''), pg.folio?.value || '')
    if (scan === 81) assert.equal(byInk.get(81010022)[0].tentative, true)
    if (scan === 158) assert.deepEqual(byInk.get(158144003)[0].panels, [6])
    if (scan === 161) assert.deepEqual(marks.filter(m=>m.word===16111501).slice(0,3).map(m=>[m.id,m.variant||m.code]), [
      [161115002,'G87'], [161115001,'G7m'], [161115003,'G75']
    ])
    if (scan === 195) assert.deepEqual(byInk.get(195038015).map(m => [m.part,m.code,m.box]), [
      [1,'G296',[925,2203,945,2220]], [2,'G2',[941,2194,994,2220]]
    ])
    if (scan === 203) assert.deepEqual(byInk.get(131038).map(m => m.code), ['G8','G8','G63'])
  }
  assert.equal(scans, 213)
  assert.equal(panels, 246)
  assert.equal(seen.size, 162162)
  assert.deepEqual(slants, [54,1410,3837,146])
  assert.deepEqual(count, {form:158557, separate:591, open:2841, folio:210})
})

test('all separate-part readings match the existing grounding export in order', () => {
  const reference = output('../grounding/display.cjs', book.pages.map(pg => String(pg.scan)))
  let index = 0
  for (const {marks} of pages({mode:'parts'})) {
    for (const m of marks) {
      if (m.status === 'separate' || m.status === 'folio' || !m.word) continue
      assert.equal([m.scan, m.word, m.id, m.code || '?', m.variant || '', m.token,
        +m.tentative, ...m.box, +m.feature].join('\t'), reference[index++])
    }
  }
  assert.equal(index, reference.length)
})

test('CLI retains reviewed return on the last component in joined mode', () => {
  const marks = output('inventory.cjs', ['--mode', 'joined', '202'])
    .map(JSON.parse).filter(m => m.id === 202026023)
  assert.deepEqual(marks.map(m => [m.part,m.code,m.variant,m.slants]), [
    [1,'G57',null,2], [2,'G8',null,2], [3,'G9','G9a',2]
  ])
})

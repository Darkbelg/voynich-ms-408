'use strict'

// node inventory.cjs [--mode forms|parts|joined] [SCAN ...] > inventory.jsonl
// for (const {scan, marks, byInk} of pages({scans:[81]})) { ... }
//
// The full spread supplies the order. Each position occurs once, with all
// applicable panel numbers (0 on undivided scans). Look up any original
// ink number, including aliases, with byInk.get(number) for its positions.
// Part numbers are 1-based or null. Boxes are in original photograph pixels.
// line is the viewer's physical row when available, never inferred from word.
// Use formToken || token with MS 408 Forms for the viewer's displayed sign.
// A whole G13 with zero distinct slants has a '?' glyph but a known group.

const fs = require('node:fs')
const path = require('node:path')
const vm = require('node:vm')
const {parseArgs} = require('node:util')

const read = file => fs.readFileSync(path.join(__dirname, file), 'utf8')

function viewer(mode) {
  if (!['forms', 'parts', 'joined'].includes(mode)) throw Error('Invalid G13 mode: ' + mode)
  const source = read('viewer.js')
  function section(start, end) {
    const a = source.indexOf(start), b = source.indexOf(end, a)
    if (a < 0 || b < 0) throw Error('Cannot locate viewer code from ' + start + ' to ' + end)
    return source.slice(a, b)
  }
  // Run the same compose() and positions() as the browser. Stub only drawing
  // and font measurements. Never assign panels from revised boxes: compose
  // selects original rows before applying the joins and splits.
  const context = vm.createContext({
    document: {getElementById: id => id === 'reading13' ? {value: mode} : null},
    Path2D: class { moveTo() {} lineTo() {} closePath() {} },
    background() {}, sizeForms() {}
  })
  const run = (source, filename) => vm.runInContext(source, context, {filename})
  for (const file of ['book.js', 'parts.js', 'lines/map.js', 'lines/layout.js']) run(read(file), file)
  const api = run([
    section("'use strict'", 'function raster('),
    section('function compose(', 'function fit('),
    `({book, pieces, cards, project(target, number, rows) {
      page = target
      panel = number
      return compose(null, rows).marks
    }})`
  ].join('\n'), 'viewer.js')
  api.load = scan => {
    const file = 'data/' + String(scan).padStart(3, '0') + '.js'
    run(read(file), file)
    const rows = api.cards.get(scan)
    api.cards.delete(scan)
    return rows
  }
  return api
}

function position(book, page, m, panels) {
  const group = m.component || m.group
  const whole13 = group === 'Group 13' && m.slants != null
  const status = m.separate ? 'separate' : m.folio ? 'folio'
    : m.token === '?' && !whole13 ? 'open' : 'form'
  const code = status === 'form' ? book.codes[group] : null
  if (status === 'form' && !code) throw Error('No code for ink ' + m.id)
  const [returnVariant, contact] = whole13 && page.returnTips?.[m.id] || []
  return {
    scan: page.scan, id: m.id, aliases: Array.from(m.aliases || []), part: m.part ?? null,
    word: m.word, line: m.level?.n ?? null, panels, box: [m.l,m.t,m.r,m.b], angle: m.angle,
    status, group, code, variant: m.variant ?? null, slants: m.slants ?? null,
    tentative: !!m.tentative, feature: !!m.feature, token: m.token, formToken: m.formToken,
    variantDescription: book.variants[m.variant]?.description, returnVariant, contact: contact ?? m.contact,
    originalGroup: m.originalGroup, parentGroup: m.component && m.group, role: m.role ?? m.reading,
    separate: m.separate && Array.from(m.separate), folio: m.folio, faint: m.faint,
    review: page.openReview?.[m.id] && Array.from(page.openReview[m.id]), note: page.inkNotes?.[m.id]
  }
}

function* pages({mode = 'forms', scans} = {}) {
  const {book, pieces, load, project} = viewer(mode)
  for (const scan of scans ?? book.pages.map(p => p.scan)) {
    const page = book.pages[scan - 1]
    if (page?.scan !== scan) throw Error('Unknown scan ' + scan)
    const rows = load(scan)
    if (rows?.length !== page.size) throw Error('Incomplete location data on scan ' + scan)
    const count = pieces(page)
    const panels = count === 1 ? [0] : Array.from({length: count}, (_, i) => i + 1)
    const full = project(page, 0, rows)
    const membership = new Map()
    for (const panel of panels) {
      const displayed = panel ? project(page, panel, rows) : full
      for (const id of new Set(displayed.map(m => m.id))) {
        if (membership.has(id)) throw Error('Repeated panel occurrence of ink ' + id)
        membership.set(id, [panel])
      }
    }
    const marks = [], byInk = new Map()
    for (const m of full) {
      if (!membership.has(m.id)) throw Error('No panel for ink ' + m.id)
      const mark = position(book, page, m, membership.get(m.id))
      marks.push(mark)
      for (const id of [m.id, ...mark.aliases]) {
        if (!byInk.has(id)) byInk.set(id, [])
        byInk.get(id).push(mark)
      }
    }
    if (byInk.size !== rows.length || rows.some(([id]) => !byInk.has(id)))
      throw Error('Ink index does not match scan ' + scan)
    yield {scan, label: page.label, panels, marks, byInk}
  }
}

module.exports = {pages}

if (require.main === module) {
  const {values, positionals} = parseArgs({
    args: process.argv.slice(2), options: {mode: {type: 'string'}}, allowPositionals: true
  })
  const scans = positionals.length ? positionals.map(Number) : undefined
  for (const {marks} of pages({mode: values.mode, scans})) {
    if (marks.length) process.stdout.write(marks.map(m => JSON.stringify(m)).join('\n') + '\n')
  }
}

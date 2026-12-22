'use strict'
// Search consecutive assigned positions within each visually mapped row. Leave
// unidentified script as a barrier. A run boundary does not break the search.
const fs = require('node:fs')
const path = require('node:path')
const {pages} = require('../../parallel/inventory.cjs')
const initial = 'G3 G87 G54 G64 G57 G63 G87 G64'.split(' ')
const book = 'G3 G296 G57 G54 G64 G57 G63 G87 G64'.split(' ')
const seven = 'G1 G87 G64 G75 G3 G296 G75'.split(' ')
const summary = [], hits = []
const probes = [
  ['first', initial, true], ['book', book, true], ['first-prefix', initial.slice(0,6)],
  ['last-five', initial.slice(3)], ['f77v-middle', seven]
]
const omit = (a,i) => a.slice(0,i).concat(a.slice(i+1))
const eq = (a,b) => a.length===b.length && a.every((k,j)=>k===b[j])
function test(q, a) {
  if(q.length===a.length) {
    const indices = []
    for (let j=0;j<a.length;j++) if (q[j]!==a[j]) {
      if (indices.length) return
      indices.push(j+1)
    }
    return indices.length ? 'change-'+indices[0] : 'exact'
  }
  const short = q.length < a.length ? q : a
  const long = q.length < a.length ? a : q
  // At least the first two positions must share a starting point.
  if(short[0]!==long[0] && short[0]!==long[1]) return
  const indices = []
  for (let j=0;j<long.length;j++) if (eq(omit(long,j),short)) indices.push(j+1)
  if (indices.length) return (long===q?'drop-':'add-')+indices.join('/')
}
for (const mode of ['forms','parts']) {
  const counts = {}
  for(const [name] of probes) counts[name] = {exact:0,change:0,drop:0,add:0}
  for(const {scan,label,marks} of pages({mode})) {
    for(let i=0;i<marks.length;i++) {
      const m = marks[i]
      if(m.line==null || !m.code)continue
      const a = []
      for(let j=i;j<marks.length && j<i+10;j++) {
        const cur=marks[j]
        if(!cur.code || cur.line!==m.line)break
        a.push(cur.code)
        if(a.length<5)continue
        for(const [name,q,edits] of probes) {
          if(Math.abs(q.length-a.length)>(edits?1:0)) continue
          const kind = edits?test(q,a):eq(q,a)?'exact':null
          if(!kind) continue
          const span=marks.slice(i,j+1)
          counts[name][kind.split('-')[0]]++
          hits.push([mode,name,kind,scan,label,m.line,m.id,cur.id,
            span.map(x=>x.variant||x.code).join(' '),
            [...new Set(span.map(x=>x.word))].join(' '),
            span.map(x=>[x.id,...x.aliases].join('/')+(x.part?'#'+x.part:'')+(x.tentative?'?':'')).join(' '),
            span.map(x=>x.box.join(' ')).join('|')])
        }
      }
    }
  }
  for(const [name,c] of Object.entries(counts))summary.push([mode,name,...Object.values(c)])
}
function save(file,header,rows){
  fs.writeFileSync(path.join(__dirname,file),[header,...rows.map(row=>row.join('\t'))].join('\n')+'\n')
}
save('probe.tsv','mode\tquery\tedit\tscan\tfolio\tline\tfirst_ink\tlast_ink\tgroups_with_variants\truns\tlocations\tboxes',hits)
save('counts.tsv','mode\tquery\texact\tchange\tdrop\tadd',summary)

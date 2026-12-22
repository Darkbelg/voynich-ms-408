// Recompute every trial boundary from the recorded gaps, geometry and locked
// ink positions, independently of the builder's classification and the DOM.
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const path=require('node:path')
const fs=require('node:fs')
const assert=require('node:assert/strict')
const test=require('node:test')
function table(name){
 const [head,...rows]=fs.readFileSync(path.join(__dirname,'layout',name+'.tsv'),'utf8').trimEnd().split('\n')
 const keys=head.split('\t')
 return rows.map(row=>Object.fromEntries(row.split('\t').map((v,i)=>[keys[i],v])))
}

test('earlier trial divisions, ink links and copies agree on every scan',async()=>{
 const b=await chromium.launch()
 try{
  const pg=await b.newPage({offline:true,viewport:{width:1360,height:940}})
  const errors=[]
  pg.on('pageerror',err=>errors.push(String(err)))
  await pg.goto(pathToFileURL(path.resolve(__dirname,'index.html')).href+'?earlier#5')
  await pg.waitForSelector('.division.stop')
  const coverage=table('coverage'),anchors=table('anchors')
  assert.equal(coverage.length,213)
  const totals=await pg.evaluate(({coverage,anchors})=>{
   const counts={scans:0,writing:0,spaces:0,stops:0,marked:0,anchors:0,signs:0}
   const map=new Map(anchors.map(r=>[+r.run,r]))
   for(const p of pages){
    display(p)
    const audit=coverage[p.scan-1]
    const check=(ok,message)=>{if(!ok)throw Error('Scan '+p.scan+' · '+message)}
    check(+audit.scan===p.scan && audit.folio===p.label && +audit.rows===p.rows.length,'wrong page')
    check(!!p.layout===!!p.rows.length && !document.getElementById('divisionKey').hidden,'review missing')
    check(+audit.runs===p.runs.length && p.divisions.length===p.runs.length,'run count')
    let clear=0,doubtful=0,stops=0,open=0,joins=0,wide=0
    const copy=[]
    for(const row of p.rows){
     let text=''
     for(const [i,run] of row.groups.entries()){
      const a=run.marks.at(-1),anchor=map.get(run.id)
      const next=row.groups[i+1] || (row.kind==='ring'?row.groups[0]:null)
      let boundary='none'
      if(anchor){
       check(+anchor.scan===p.scan && +anchor.row===row.n && anchor.kind===row.kind &&
        +anchor.ink===a.ink && +anchor.part===a.part && anchor.box===a.box.join(' '),'moved endpoint '+run.id)
       counts.anchors++
       if(anchor.decision==='end'){stops++;boundary='stop'}
       else open++
      }
      if(boundary!=='stop' && next){
       if(next.join){joins++}
       else{
        const [l,t,r,d]=a.box,[x,y,u,v]=next.marks[0].box
        const short=row.kind==='line'?x-r<=150:
         Math.max(x-r,l-u,0)**2+Math.max(y-d,t-v,0)**2<=150**2
        if(!short)wide++
        else{
         check(run.after===next.before && /^(possible|clear)/.test(next.before),'unrecorded space')
         boundary='space'
         if(next.before.startsWith('clear'))clear++
         else doubtful++
        }
       }
      }
      for(const m of run.marks){
       counts.signs++
       const expected=m===a?boundary:'none'
       check(m.earlierProposal===expected,'assignment at '+m.ink)
       const sibling=m.el.nextElementSibling
       const mark=sibling?.classList.contains('division')?sibling:null
       const glyph={none:'',space:'·',stop:'¶'}[expected]
       check((mark?.textContent||'')===glyph,'rendered mark at '+m.ink)
       if(mark)check(mark.classList.contains('doubtful')===(expected==='space' && run.after.startsWith('possible')),'doubt at '+m.ink)
       text+=m.glyph+glyph
      }
     }
     copy.push(text)
    }
    check(plain(p.all)===copy.join('\n'),'copy')
    check(clear===+audit.clear && doubtful===+audit.doubtful && stops===+audit.ends && open===+audit.open_ends &&
      joins===+audit.joins && wide===+audit.wide,'coverage')
    check(!p.rows.length || clear+doubtful>0,'unprocessed writing')
    check(pageArea.querySelectorAll('.division').length===clear+doubtful+stops,'extra marks')
    counts.scans++
    counts.writing+=+!!p.rows.length
    counts.marked+=+!!stops
    counts.stops+=stops
    counts.spaces+=clear+doubtful
   }
   return counts
  },{coverage,anchors})
  assert.deepEqual(totals,{scans:213,writing:204,spaces:33211,stops:750,marked:192,anchors:838,signs:176329})
  console.log(totals)
  await pg.selectOption('#folio','197')
  await pg.click('#pageNotes summary')
  await pg.getByRole('button',{name:'Line 22 · ink 197022017',exact:true}).click()
  assert.equal(await pg.evaluate(()=>pinned.ink),197022017)
  assert.match(await pg.getAttribute('#inkLink','href'),/#197\/0\/197022017$/)
  await pg.click('#reset')
  for(const [scan,kind] of [[114,'ring'],[117,'label'],[121,'turned'],[127,'ring']]){
   await pg.selectOption('#folio',String(scan))
   await pg.selectOption('#spacing','trial')
   await pg.selectOption('#scope','word')
   const sample=await pg.evaluate(kind=>page.runs.find(r=>r.row.kind===kind && r.marks.length>1 &&
     wordSpan(r.marks[0])?.end===r.end && wordSpan(r.marks[0])?.start===r.start).start,kind)
   await pg.locator('.sign[data-i="'+sample+'"]').click()
   assert.equal(await pg.inputValue('#scope'),'word')
   assert(await pg.evaluate(()=>focus?.p===page && page.all[focus.start].run.end===focus.end))
   await pg.click('#reset')
  }
  assert.match(await pg.textContent('#endLinks'),/No sentence end/)
  await pg.setViewportSize({width:390,height:844})
  await pg.click('#pageNotes summary')
  assert.match(await pg.innerText('#endLinks'),/No sentence end/)
  assert.equal(await pg.evaluate(()=>document.documentElement.scrollWidth),390)
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})

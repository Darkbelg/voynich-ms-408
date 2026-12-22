const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const path=require('node:path')
const fs=require('node:fs/promises')
const assert=require('node:assert/strict')
const test=require('node:test')
const url=pathToFileURL(path.resolve(__dirname,'index.html')).href

// Force both grades, a disputed internal cut, and a wrap on the same line.
// Apply the fixture only to this browser response. No book data is written.
const fixture=`
{
 const sample=manuscript.pages[25]
 const sites=sample.lines.flatMap(row=>row[2].flatMap(run=>run[5].map(()=>['none','joined','Test join'])))
 sites[1]=['space','strong','Strong space inside a run']
 sites[4]=['none','open','Unresolved "gap" < 10']
 sites[7]=['space','tentative','Tentative space']
 sites[12]=['stop','tentative','Tentative end']
 sites[18]=['stop','strong','Strong end']
 sites[30]=['none','open','Ordinary wrap']
 sample.evidence=sites
}
`
test('inspect and edit evidence, revisit open sites, and preserve earlier decisions',async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({offline:true,viewport:{width:1360,height:940}})
  const errors=[]
  p.on('pageerror',err=>errors.push(String(err)))
  p.setDefaultTimeout(7500)
  const editor=await fs.readFile(path.join(__dirname,'edits.js'),'utf8')
  await p.route('**/edits.js',route=>route.fulfill({contentType:'text/javascript',body:editor+fixture}))
  await p.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:s=>window.copied=s}}))
  const open=async params=>{
   await p.goto(url+params+'#26')
   await p.waitForSelector('.sign')
  }
  const mark=i=>p.locator('[data-after="'+i+'"]')
  const change=choice=>p.click('[data-boundary='+choice+']')
  const copy=async()=>{
   await p.click('#copyPage')
   return p.evaluate(()=>copied.split('\n')[0])
  }
  await open('')
  assert.equal(await p.inputValue('#spacing'),'trial')
  assert.deepEqual(await p.locator('.division').evaluateAll(nodes=>nodes.map(el=>
   [el.textContent,el.classList.contains('strong'),getComputedStyle(el,'::after').borderBottomStyle])),
   [['·',true,'none'],['·',false,'dotted'],['¶',false,'dotted'],['¶',true,'none']])
  assert.equal(await p.locator('.openSite:visible').count(),0)
  await mark(12).press('Enter')
  assert.equal(await p.evaluate(()=>pinned.i),12)
  assert.match(await p.innerText('#boundaryGrade'),/Tentative/)
  assert.equal(await p.innerText('#boundaryDetail'),'Tentative end')
  assert(await p.evaluate(()=>$('inkLink').href.endsWith(sourceLink(page.all[12]).slice(2))))
  await p.click('#readScores')
  assert(await p.locator('#scoreGuide[open]').isVisible())
  await p.click('#closeRules')
  await p.click('#readNotes')
  assert(await p.locator('#pageNotes[open]').isVisible())
  await mark(1).click()
  assert.equal(await p.innerText('#boundaryDetail'),'Strong space inside a run')
  await p.click('#afterSign')
  assert.match(await p.innerText('#boundaryGrade'),/Joined/)
  await p.click('#openTools [data-open-step="1"]')
  assert.equal(await p.locator('.openSite:visible').count(),2)
  assert.equal(await p.innerText('#boundaryDetail'),'Unresolved "gap" < 10')
  assert.equal(await p.locator('[data-boundary][aria-pressed=true]').count(),0)
  assert(await p.evaluate(()=>[2,4,5,7].every(i=>wordSpan(page.all[i])===null)))
  await change('none')
  assert.deepEqual(await p.evaluate(()=>wordSpan(page.all[4])),{start:2,end:8})
  assert.equal(await p.locator('.openSite:visible').count(),1)
  await p.reload()
  await mark(1).waitFor()
  assert.deepEqual(await p.evaluate(()=>wordSpan(page.all[5])),{start:2,end:8})
  await p.click('.sign[data-i="4"]')
  await change('reset')
  assert.equal(await p.evaluate(()=>wordSpan(page.all[4])),null)
  await p.click('#openNav [data-open-step="1"]')
  assert.equal(await p.innerText('#boundaryDetail'),'Ordinary wrap')
  await p.click('#openNav [data-open-step="-1"]')
  assert.equal(await p.evaluate(()=>pinned.i),4)
  await p.selectOption('#spacing','none')
  await change('stop')
  assert.equal(await p.inputValue('#spacing'),'trial')
  assert(await mark(4).evaluate(el=>el.classList.contains('manual')))
  const record=await p.evaluate(()=>JSON.parse(localStorage.getItem(localStorage.key(0))))
  assert.deepEqual([record.edition,record.proposal,record.to],[21,'none','stop'])
  assert.equal((await copy()).replace(/[^·¶]/g,''),'·¶·¶¶')
  await open('?earlier')
  assert.equal(await p.inputValue('#spacing'),'earlier')
  assert.equal((await copy()).replace(/[^·¶]/g,''),'······')
  assert.equal(await mark(4).textContent(),'·')
  await mark(4).click()
  assert.match(await p.innerText('#boundaryEarlier'),/Space/)
  assert.match(await p.innerText('#boundaryEdit'),/Sentence end/)
  await p.selectOption('#scope','word')
  assert.equal(await p.inputValue('#spacing'),'trial')
  assert.equal(await mark(4).textContent(),'¶')
  await change('reset')
  await open('?continuous')
  assert.equal(await p.inputValue('#spacing'),'none')
  assert(!/[·¶]/.test(await copy()))
  // A v2 correction can now agree with the publication or disagree with it.
  const legacy=await p.evaluate(()=>[1,4].map(i=>{
   const m=page.all[i]
   return {scan:page.scan,ink:m.ink,part:m.part,aliases:m.aliases,box:m.box,from:m.variant||m.code,
    tentative:!!m.tentative,kind:'boundary',edition:2,proposal:m.earlierProposal,to:i===1?'space':'stop',updated:new Date().toISOString()}
  }))
  await p.click('#reviewEdits')
  await p.setInputFiles('#importFile',{name:'v2.json',mimeType:'application/json',
   buffer:Buffer.from(JSON.stringify({format:'MS408-reading-edits-v1',edits:legacy}))})
  await p.waitForFunction(()=>$('editCount').textContent==='2')
  await p.click('#closeEdits')
  assert.equal(await p.inputValue('#spacing'),'trial')
  await open('?divisions')
  assert.deepEqual(await p.evaluate(()=>[1,4].map(i=>[page.all[i].boundaryEdited,page.all[i].boundary])),[[true,'space'],[true,'stop']])
  assert(await p.evaluate(()=>Object.values(localStorage).every(s=>JSON.parse(s).edition===2)))
  await p.setViewportSize({width:390,height:844})
  await p.click('#openTools [data-open-step="1"]')
  assert.equal(await p.innerText('#boundaryDetail'),'Ordinary wrap')
  assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),390)
  assert(await p.evaluate(()=>{
   const r=pinned.el.getBoundingClientRect()
   return r.right<=innerWidth && r.left>=0 && r.bottom<=$('finder').getBoundingClientRect().top &&
    r.top>=document.querySelector('header').getBoundingClientRect().bottom
  }))
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})

test('each published site, rendered mark and copy agrees with its evidence record',async()=>{
 const b=await chromium.launch()
 try{
  const pg=await b.newPage({offline:true,viewport:{width:1360,height:940}})
  const errors=[]
  pg.on('pageerror',err=>errors.push(String(err)))
  await pg.goto(url)
  await pg.waitForSelector('.sign')
  const counts=await pg.evaluate(()=>{
   const totals={scans:0,signs:0,space:{strong:0,tentative:0},stop:{strong:0,tentative:0},none:{joined:0,open:0}}
   const symbols={space:'·',stop:'¶',none:''}
   $('showOpen').checked=true
   for(const p of pages){
    display(p)
    const check=(ok,message,i='')=>{
     if(!ok)throw Error('Scan '+p.scan+' · '+message+' '+i)
    }
    check(p.evidence?.length===p.all.length,'length of evidence')
    let marks=0,opens=0
    const copy=[]
    for(const row of p.rows){
     let text=''
     for(const m of row.marks){
      const [decision,grade,detail]=p.evidence[m.i]
      check(Object.hasOwn(symbols,decision)&&Object.hasOwn(totals[decision],grade),'invalid proposal',m.i)
      check(m.proposal===decision&&m.boundary===decision&&m.grade===grade,'wrong proposal',m.i)
      check(!!detail.trim()&&m.detail===detail,'wrong explanation',m.i)
      const next=m.el.nextElementSibling
      const mark=next?.hasAttribute('data-after')?next:null
      if(grade==='joined'){
       check(!mark,'unexpected marker',m.i)
      }else{
       check(mark && +mark.dataset.after===m.i && mark.getAttribute('aria-label').includes(detail),'marker reference',m.i)
       check(mark.textContent===symbols[decision],'copied symbol',m.i)
       if(grade==='open'){
        check(mark.classList.contains('openSite'),'open site',m.i)
        if(m.i+1<row.end)check(!wordSpan(m)&&!wordSpan(p.all[m.i+1]),'word across open site',m.i)
        opens++
       }else{
        check(['division',decision,grade].every(c=>mark.classList.contains(c)),'mark styling',m.i)
        marks++
       }
      }
      text+=m.glyph+symbols[decision]
      totals[decision][grade]++
      totals.signs++
     }
     copy.push(text)
    }
    check(plain(p.all)===copy.join('\n'),'copy')
    check(pageArea.querySelectorAll('.division').length===marks,'mark count')
    check(pageArea.querySelectorAll('.openSite').length===opens,'open count')
    totals.scans++
   }
   return totals
  })
  assert.equal(counts.scans,213)
  assert.equal(counts.signs,176329)
  for(const grades of [counts.space,counts.stop,counts.none])assert(Object.values(grades).every(n=>n>0))
  console.log(counts)
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})

test('earlier edits survive the corrected reading order and refit',async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({offline:true})
  await p.goto(url+'?divisions#176')
  await p.waitForSelector('.sign')
  const edits=await p.evaluate(()=>[[176,176031037,'none','none'],[168,168028008,'space','stop'],
    [199,199037038,'none','space'],[197,197034033,'none','none'],[138,138009023,'none','stop'],[197,197024021,'space','stop'],[145,145101005,'space','stop'],[172,172010011,'none','stop'],[162,162040033,'space','none'],[37,37006015,'space','stop'],[39,39008008,'none','none'],[74,74018010,'space','stop'],[119,119011023,'none','space'],[135,135078026,'space','stop'],[44,44017007,'space','stop'],[101,101010001,'none','stop'],[69,69008008,'none','stop'],[149,149018005,'space','stop'],[192,192046038,'none','stop'],[18,18021011,'none','stop'],[193,193029024,'space','stop'],[97,97008012,'none','stop'],[195,195001005,'space','stop'],[186,186014022,'none','stop'],[17,17016012,'space','stop'],[167,167010010,'none','stop'],[183,183016007,'space','stop'],[200,200010054,'none','stop'],[119,119014003,'space','stop'],[120,120004040,'none','stop']].map(([scan,ink,proposal,to])=>{
   const m=pages[scan-1].all.find(m=>m.ink===ink&&(ink!==74018010||m.part===4))
   return {scan,ink,part:m.part,aliases:m.aliases,box:m.box,from:m.variant||m.code,tentative:!!m.tentative,
    kind:'boundary',edition:scan===120?20:scan===200||ink===119014003?19:scan===167||scan===183?18:scan===186||scan===17?17:scan===97||scan===195?16:scan===18||scan===193?15:scan===192?14:scan===69||scan===149?13:scan===101?12:scan===119||scan===135||scan===44?11:scan===39||scan===74?10:scan===37?9:scan===162||scan===172?8:scan===145?7:ink===197024021?6:scan===138?5:scan===197?4:3,proposal,to,updated:new Date().toISOString()}
  }))
  await p.click('#reviewEdits')
  await p.setInputFiles('#importFile',{name:'v3.json',mimeType:'application/json',
   buffer:Buffer.from(JSON.stringify({format:'MS408-reading-edits-v1',edits}))})
  await p.waitForFunction(()=>$('editCount').textContent==='30',null,{timeout:5000})
  await p.reload()
  await p.waitForSelector('.sign')
  assert.deepEqual(await p.evaluate(edits=>edits.map(({scan,ink})=>{
   const m=pages[scan-1].all.find(m=>m.ink===ink&&(ink!==74018010||m.part===4))
   return [m.boundaryEdited,m.boundary,m.grade,m.p.all[m.i+1].ink]
  }),edits),[[true,'none','joined',176031038],[true,'stop','open',168028009],[true,'space','joined',199037037],[true,'none','tentative',197035001],[true,'stop','tentative',138009024],[true,'stop','open',197024022],[true,'stop','open',145102001],[true,'stop','tentative',172010012],[true,'none','open',162040034],[true,'stop','open',37006016],[true,'none','tentative',39008009],[true,'stop','open',74018011],[true,'space','open',119011024],[true,'stop','strong',135078027],[true,'stop','open',44017008],[true,'stop','tentative',101010002],[true,'stop','tentative',69008009],[true,'stop','open',149018006],[true,'stop','open',192046039],[true,'stop','tentative',18021012],[true,'stop','open',193029025],[true,'stop','tentative',97008013],[true,'stop','open',195001006],[true,'stop','tentative',186014023],[true,'stop','open',17016013],[true,'stop','tentative',167010011],[true,'stop','open',183016008],[true,'stop','tentative',200010055],[true,'stop','open',119014004],[true,'stop','tentative',120005001]])
 }finally{await b.close()}
})

test('show the adjacent margin at a full-line star even without a stop',async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({offline:true})
  await p.goto(url+'?divisions#183/183041054/0')
  await p.waitForSelector('#marginNote summary')
  assert.match(await p.innerText('#boundaryGrade'),/Open/)
  await p.click('#marginNote summary')
  await p.waitForFunction(()=>getComputedStyle($('marginCrop')).backgroundImage.includes('183.jpg'))
  assert.match(await p.innerText('#marginCaption'),/183042001.*over 85%/)
  assert.equal(await p.evaluate(()=>{
   let n=0
   for(const p of pages)for(const m of p.all){
    const star=marginStars[m.ink]
    if(!star || star[0]!==m.part)continue
    if(p.all[m.i+1].ink!==star[3] || m.i!==m.row.end-1)return -1
    n++
   }
   return n===Object.keys(marginStars).length?n:-2
  }),227)
  await p.click('#afterSign')
  assert(await p.isHidden('#marginNote'))
  await p.goto(url+'?divisions#198/198030050/0')
  await p.waitForSelector('#marginNote summary')
  await p.click('#marginNote summary')
  assert.match(await p.innerText('#marginCaption'),/198031001.*198032001/)
 }finally{await b.close()}
})

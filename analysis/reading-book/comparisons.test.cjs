const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const path=require('node:path')
const assert=require('node:assert/strict')
const test=require('node:test')
const url=pathToFileURL(path.resolve(__dirname,'index.html')).href

test('compare live passages offline and revisit exact edited sites',async()=>{
 const browser=await chromium.launch()
 try{
  const p=await browser.newPage({offline:true,viewport:{width:1360,height:940}})
  const errors=[]
  p.on('pageerror',err=>errors.push(String(err)))
  p.setDefaultTimeout(7500)
  await p.goto(url+'#compare/echo')
  await p.waitForSelector('#comparisons[open]')
  const sets={echo:[15,15,13],attachment:[10,9,10,11],restart:[5,6,11,11,11],tips:[9,6,6,8],openings:[6,7,8,6],labels:[6,6,6,6],divided:[7,8,6,5],radial:[8,8,8,9],leaves:[8,11],arms:[13,3],across:[4,7,11,11],continuation:[12,12,12],tails:[9,9,9,9],carry:[6,6,6,6,7],highstar:[6,6,6,6,9],bent:[5,6,6,5],hookgap:[7,7,8,8],rays:[10,6,8,8,6],six:[8,9,9],alternatives:[11,9,12,11],reversal:[6,5,5,5],faint:[5,5,5,8],seal:[7,7,7,8],lone:[5,5,5,5,5],offset:[13,11,11],hookside:[7,8,8],border:[4,5,7,5,7],middle:[11,11,11,11],raised:[11,10,14,11],shortgap:[14,12,12,16],endings:[13,15,13,13],beforepair:[16,16,15],aftercups:[11,11,11],cupshift:[9,10,9],cupfoot:[8,8,9,11],cupbar:[11,11,7],cupedge:[5,5,7,5],cupfold:[8,8,9],cuphook:[7,8,7,5,8],cupstar:[5,5,8,8],parallelcups:[10,9,13,13,10],closecups:[13,7,9],guesses:[6,6,6],loopguess:[5,6,5,6,6],doubled:[8,9,8,6],isolated:[7,8,5],endingshort:[5,5,5,5,6],slit:[6,7,7,6,9],repeatedsix:[14,8,11],fullturn:[5,10,5,10],shortturn:[5,7,5,7],leafturn:[8,7,8,7],twosevens:[14,14,14,14],threesevens:[14,14,21,21],turntwelve:[6,6,12,12],beforecurl:[12,12,12,12],twinbowls:[12,12,12,15],nearbowls:[13,9,8,9],threebowls:[19,16,14],paleletter:[12,12,12,12],uprightcup:[6,7,7,5],loopchoice:[6,6,9,7,10],loosepair:[17,9,9,6],shortlabel:[9,9,7,5,9],tallspace:[12,8],insidebreak:[6,8,10,9,9],cupcount:[14,12,7,13],cupwidth:[13,7,7,6],cuplabel:[7,5,6,6,7],trianglefive:[12,7,12,14,7],triangleone:[15,15,6,11,10],trianglealone:[1,10,11,10,9],darkring:[12,14,10],palefoot:[10,10,12,6],brokencurl:[11,13,15],openrim:[12,5,6,11],loss:[5,6,6,8,5],acrossstar:[6,5,5,6],echoedge:[7,7,3,3],doubleend:[14,16,12,14],sixchanges:[6,6,6,6],twoparts:[6,8,11],shifted:[7,9,6],highloops:[8,6,8,8],labeltest:[6,4,8],faintbar:[6,6,4],firstloop:[7,7,7,7],oldtips:[8,8,8],gaptrial:[10,7,11],ringtest:[7,6,5],localcups:[15,15,12,12],wraptest:[6,6,6],countingonce:[8,8,11,8],twoheads:[12,12],cupcheck:[11,11],labelcurl:[6,6,5,5],labeldrop:[6,6,6,6,6,6],copychange:[12,12,9,9],threetips:[15,15,14,7],nextbowl:[11,9,14,11],startiptwo:[5,6,11,11],orderturn:[11,11,11,11,11],starterpair:[4,5,9],uncertainarch:[11,11,12,12],redstar:[4,3,5,6,7],filledtips:[5,6,11,11],overhang:[10,8,6],lowerbody:[7,11,10],pocketpair:[10,8,9],twinbar:[13,9],sixlabel:[11,6,12,6],tightgap:[8,4,6],tipchange:[6,6,7,6],repeatfive:[6,5,6,6],fivelines:[6,5,6,5],resetting:[7,6,10,7],threebeginnings:[6,7,8],tipcontrast:[6,7,8],tipreverse:[7,8,7],thinlink:[12,10,12],ringbreak:[7,7,9],assigned:[7,6,5,6],falseopening:[6,11,6,11],loopseries:[9,10,10,7],twodescents:[10,10,8],shorter:[5,4,4,4,5],tworoots:[7,4,7,4],plantcut:[6,6],reversedpair:[10,10,11],tightpair:[11,11,14],twiceafter:[7,9,11],loopforecast:[8,8,8],failedguess:[8,8,5,8],curlcut:[9,9,9,9],ringalone:[10,11,10],firstdivision:[8,10,7],paneljump:[6,10,7,12],doubleopening:[14,14,14],palestar:[7,6,9,9],uncertainloop:[7,10,8],changedhead:[11,11,11,11],twocontinuations:[16,14],twohooks:[6,9,4,6],longspan:[10,10,11,11],tallrings:[10,8,6,7],threeloops:[12,11,11,12],freecurl:[7,7,7],curledpair:[8,8,11,9],shortlines:[5,5,4],withorwithout:[4,4,4,4],threeacross:[7,8,8,8,8],cupending:[8,7,7,8],missedreturn:[8,6,8,7],downloop:[7,6,6,6],localtails:[6,8,11],starstarts:[8,8,11,8,8,11],curlside:[8,7,7,7],pocketcurl:[5,7,7,7],lonefoot:[8,5,7,7],highshaft:[9,7,7,5],onecurl:[13,14],lostbar:[13,13,13,13],barcurl:[14,14],looporshaft:[5,7,7,7],lastfoot:[9,5,8,8],beforepocket:[8,6,6],shortarch:[5,7,7],onscales:[7,7,7,8],archapart:[8,8,9,8],looseend:[7,7],threepockets:[14,6,8,6],tinypoint:[12,12,9],twostars:[12,6,6],turninside:[12,6,6],doubleguess:[9,7,7],beforetwo:[7,7,4],twofinishes:[6,6,6],acrossthree:[3,3,6,6],narrowloop:[6,6,6],nextcup:[6,6,6,6],eyegap:[13,13,13,13],eyetest:[7,7,7,7],beforebar:[6,6,6],doublepair:[7,7,7,7],bowlsagain:[8,8,8],samecentre:[11,11],facingstar:[8,8,8],touchingstars:[8,8],underarm:[11,4],rings:[4,6,5,5]}
  const keys=Array.from(require('node:fs').readFileSync(path.join(__dirname,'reader.js'),'utf8').matchAll(/^ (\w+):\{\n  title:/gm),m=>m[1])
  assert.equal(keys.length,new Set(keys).size,'Comparison addresses must be unique')
  assert.deepEqual(await p.locator('#comparisonSet option').evaluateAll(options=>options.map(o=>o.value).sort()),Object.keys(sets).sort())
  for(const [id,lengths] of Object.entries(sets)){
   await p.selectOption('#comparisonSet',id)
   assert.equal(p.url(),url+'#compare/'+id)
   assert.deepEqual(await p.locator('#passages section').evaluateAll(rows=>rows.map(row=>
    row.querySelectorAll('.sign').length)),lengths)
   await p.waitForFunction(()=>[...document.querySelectorAll('.passageInk img')].every(img=>img.naturalWidth))
   assert(await p.evaluate(()=>[...document.querySelectorAll('#passages section')].every((row,i)=>{
    const scan=row.dataset.scan,p=pages[scan-1],img=row.querySelector('img')
    const marks=[...row.querySelectorAll('.sign')].map(s=>p.all[s.dataset.i])
    const first=marks[0],link=row.querySelector('a').getAttribute('href')
    const box=img.parentElement.getBoundingClientRect(),rect=img.getBoundingClientRect()
    const [x,y,r,b]=comparisons[$('comparisonSet').value].ranges[i][3]||bounds(marks)
    if(!marks.every(({box})=>box[0]>=x && box[1]>=y && box[2]<=r && box[3]<=b))return false
    return link===siteURL([scan,first.ink,first.part].join('/')) &&
     img.src.endsWith('/'+scan.padStart(3,'0')+'.jpg') && img.naturalWidth===p.width && img.naturalHeight===p.height &&
     Math.abs(rect.left+x*rect.width/p.width-box.left)<1 &&
     Math.abs(rect.top+y*rect.height/p.height-box.top)<1 &&
     Math.abs(rect.left+r*rect.width/p.width-box.right)<1 &&
     Math.abs(rect.top+b*rect.height/p.height-box.bottom)<1 &&
     getComputedStyle(row.querySelector('.sign:not(.open)')).fontFamily.includes('MS 408 Forms')
   })))
   if(id==='cupcheck'){
    assert.equal(await p.locator('#passages .alternate').count(),2)
    assert(await p.evaluate(()=>[...document.querySelectorAll('#passages .proposal .forms')].every(s=>
     getComputedStyle(s).fontFamily.includes('MS 408 Forms') && !s.textContent.includes('?'))))
    assert(await p.evaluate(()=>document.querySelectorAll('#passages .proposal .forms')[3].textContent===
     ['G87','G3b','G296','G75'].map(shape).join('')))
   }
   await p.setViewportSize({width:320,height:710})
   assert(await p.evaluate(()=>[document.querySelector('#comparisons'),...document.querySelectorAll('#passages .letters,#passages .proposal')]
    .every(el=>el.scrollWidth<=el.clientWidth+1)),id)
   await p.setViewportSize({width:1360,height:940})
  }
  await p.locator('#passages .sign.open').first().click()
  await p.waitForSelector('#passages section',{state:'detached'})
  assert.equal(await p.getAttribute('#linkSite','href'),url+'?divisions#146/146006024/0')
  await p.click('#chooseSign')
  await p.click('#palette [data-change="G87"]')
  await p.click('#comparePassages')
  assert.equal(await p.inputValue('#comparisonSet'),'rings')
  assert.match(await p.locator('#passages .sign.corrected').first().getAttribute('title'),/^G87/)
  await p.selectOption('#comparisonSet','echo')
  await p.locator('#passages .division').first().press('Enter')
  assert.equal(await p.getAttribute('#linkSite','href'),url+'?divisions#135/135049010/3')
  await p.click('[data-boundary="stop"]')
  await p.goBack()
  await p.waitForSelector('#passages .division.stop.manual')
  await p.keyboard.press('Escape')
  await p.waitForSelector('#passages section',{state:'detached'})
  assert.match(p.url(),/#135\/135049010\/3$/)
  await p.goto(url+'?earlier#compare/restart')
  await p.click('#passages section:nth-child(3) a')
  assert.equal(await p.inputValue('#spacing'),'trial')
  assert.equal(await p.getAttribute('#linkSite','href'),url+'?divisions#193/193027018/0')
  await p.goto(url+'?divisions#compare/highstar')
  await p.click('#passages section:first-child .division.stop.tentative')
  assert.equal(await p.getAttribute('#linkSite','href'),url+'?divisions#197/197034033/0')
  await p.goto(url+'?divisions#compare/reversal')
  await p.click('#passages section:first-child .division.space.tentative')
  assert.equal(await p.getAttribute('#linkSite','href'),url+'?divisions#197/197024020/0')
  assert.deepEqual(errors,[])
 }finally{await browser.close()}
})

test('open the project shortcut offline and keep the requested passage',async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({offline:true})
  const shortcut=pathToFileURL(path.resolve(__dirname,'../../Reading Book.html')).href
  await p.goto(shortcut+'#compare/openings',{waitUntil:'commit'})
  await p.waitForURL(url+'?divisions#compare/openings')
  await p.waitForSelector('#comparisons[open]')
  assert.equal(await p.locator('.passageInk img').count(),4)
  assert.deepEqual(await p.locator('#passages section:nth-child(2) .sign').evaluateAll(els=>
   els.map(el=>pages[198].all[el.dataset.i].ink)),[199037036,199037038,199037037,199037039,199037040,199037041,199037042])
 }finally{await b.close()}
})

test('separate inscriptions remain editable and can be searched in the original order',async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({offline:true,viewport:{width:1360,height:940}})
  await p.goto(url+'?divisions#145')
  await p.waitForSelector('.sign')
  assert.match(await p.innerText('.sectionLabel:first-child'),/Detached groups/)
  const counts=await p.evaluate(()=>{
   let labels=0,blocked=0,allowed=0
   for(const scan of [139,145,158]){
    const pg=pages[scan-1]
    labels+=pg.rows.filter(r=>r.detached).length
    for(const a of pg.rows){
     const b=pg.rows[a.idx+1]
     if(!b||a.kind!=='line'||b.kind!=='line'||b.n!==a.n+1)continue
     const start=Math.max(a.start,a.end-4),end=Math.min(b.end,b.start+4)
     query=codes(pg.all.slice(start,end))
     for(const mode of ['across','indexed']){
      $('scope').value=mode
      search(null)
      const found=results.some(hit=>hit.p===pg&&hit.start===start&&hit.end===end)
      const expected=mode==='indexed'||!(a.detached||b.detached)
      if(found!==expected)throw Error([scan,a.n,mode,found])
     }
     if(a.detached||b.detached)blocked++
     else allowed++
    }
   }
   return [labels,blocked,allowed>0]
  })
  assert.deepEqual(counts,[22,23,true])
  await p.goto(url+'?divisions#145/145101005/0')
  await p.waitForFunction(()=>$('boundaryDetail').textContent.includes('among the figures'))
  assert.equal(await p.getAttribute('#boundaryGrade','data-grade'),'open')
  await p.click('[data-boundary=space]')
  await p.reload()
  await p.waitForSelector('.division.manual.space')
  assert(await p.evaluate(()=>page.all.find(m=>m.ink===145101005).boundaryEdited))
 }finally{await b.close()}
})

test('open the local shortcut and inspect alternative divisions without a server',async()=>{
 const b=await chromium.launch()
 try {
  const p=await b.newPage({offline:true,viewport:{width:390,height:844}})
  const shortcut=pathToFileURL(path.resolve(__dirname,'../../Reading Book.html')).href
  await p.goto(shortcut+'#compare/overhang',{waitUntil:'commit'})
  await p.waitForURL(url+'?divisions#compare/overhang')
  await p.waitForSelector('#comparisons[open]')
  for(const name of ['overhang','lowerbody','pocketpair','twinbar','sixlabel','tightgap','tipchange','repeatfive','fivelines','resetting','threebeginnings','tipcontrast','tipreverse','thinlink','ringbreak','assigned','falseopening','loopseries','twodescents','shorter','tworoots','plantcut','reversedpair','tightpair','twiceafter','loopforecast','failedguess','curlcut','ringalone','firstdivision','paneljump','doubleopening','palestar','uncertainloop','changedhead','twocontinuations','twohooks','longspan','tallrings','threeloops','freecurl','curledpair','shortlines','withorwithout','threeacross','cupending','missedreturn','downloop','localtails','starstarts','curlside','pocketcurl','lonefoot','highshaft','onecurl','lostbar','barcurl','looporshaft','lastfoot','beforepocket','shortarch','onscales','archapart','looseend','threepockets','tinypoint','twostars','turninside','doubleguess','beforetwo','twofinishes','acrossthree','narrowloop','nextcup','eyegap','eyetest','beforebar','doublepair','bowlsagain','samecentre','facingstar','touchingstars','underarm']){
   await p.selectOption('#comparisonSet',name)
   await p.waitForFunction(()=>[...document.querySelectorAll('.passageInk img')].every(i=>i.naturalWidth))
   await p.evaluate(()=>document.fonts.ready)
   assert(await p.evaluate(id=>{
    const groups=[...document.querySelectorAll('#passages .proposal .forms')]
    const uncertain=groups.filter(s=>s.textContent.includes('?')).map(s=>s.textContent)
    const expected={withorwithout:'G87 G3u G57 G63',cupending:'G3u G296 G296 G75'}[id]
    return (expected?uncertain.length===1 && uncertain[0]===expected.split(' ').map(shape).join(''):!uncertain.length)
     && groups.every(s=>getComputedStyle(s).fontFamily.includes('MS 408 Forms'))
   },name),name)
   assert(await p.evaluate(()=>$('comparisons').scrollWidth<=$('comparisons').clientWidth+1),name)
   assert(await p.evaluate(()=>[...document.querySelectorAll('#passages a')].every(a=>a.getAttribute('href').startsWith('file:///'))),name)
  }
 }finally{await b.close()}
})

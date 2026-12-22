// Run with Node and Playwright's chromium installed. Opens the offline book only.
const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const path=require('node:path')
const assert=require('node:assert/strict')
const test=require('node:test')

test('book layout, source alignment and sequence finder',async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({offline:true,viewport:{width:1360,height:940}})
  const errors=[]
  p.on('pageerror',err=>errors.push(String(err)))
  p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
  p.setDefaultTimeout(10000)
  await p.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{value:{writeText:s=>window.copied=s}}))
  const url=pathToFileURL(path.resolve(__dirname,'index.html')).href
  await p.goto(url+"?continuous")
  await p.locator('.row').first().waitFor()
  assert.equal(await p.locator('.row').count(),10)
  assert.equal(await p.locator('.join').count(),8)
  await p.waitForFunction(()=>document.body.style.getPropertyValue('--plate').includes('026.jpg'))
  assert.equal(await p.locator('.strip').count(),10)
  assert.equal(await p.inputValue('#spacing'),'none')
  assert(await p.evaluate(()=>!plain(page.all).includes(' ')&&[...pageArea.querySelectorAll('.run')].every(e=>getComputedStyle(e).marginLeft==='0px')))
  assert(await p.evaluate(()=>Array.from(document.fonts).some(f=>f.family==='MS 408 Forms'&&f.status==='loaded')))
  const row=p.locator('.row').nth(5)
  await p.locator('#showJoins').click()
  await row.evaluate(r=>r.scrollIntoView({block:'center'}))
  assert(await row.evaluate(r=>Array.from(r.querySelectorAll('.join')).every(e=>{
    const gap=e.getBoundingClientRect().left-e.previousElementSibling.getBoundingClientRect().right
    return Math.abs(gap)<.01 && getComputedStyle(e,'::before').content!=='none'
  })))
  // Verify projection independently using Yale pixel coordinates and the actual
  // rendered rectangle. Test both sides of both stems in both directions.
  const marks=await row.evaluate(r=>[...r.querySelectorAll('.join')].flatMap(el=>
    [el.previousElementSibling.lastElementChild,el.firstElementChild].map(s=>+s.dataset.i)))
  for(const i of marks){
   const sign=p.locator('.sign[data-i="'+i+'"]')
   await sign.hover()
   const pos=await p.evaluate(i=>{
    const m=page.all[i]
    const {left,top,width,height}=m.row.strip.getBoundingClientRect()
    const rect=m.row.strip.querySelector('.outline').getBoundingClientRect()
    const [l,t,r,b]=m.row.crop
    const [x,y,u,v]=m.box
    const cx=left+width*((x+u)/2-l)/(r-l),cy=top+height*((y+v)/2-t)/(b-t)
    if(Math.abs(rect.left+rect.width/2-cx)>1 || Math.abs(rect.top+rect.height/2-cy)>1)throw Error('Incorrect source outline')
    if(inspected!==m||!$('detail').href.endsWith(sourceLink(m).split('#')[1]))throw Error('Incorrect source link')
    return [cx,cy]
   },i)
   await p.mouse.move(10,100)
   await p.mouse.move(...pos)
   assert.equal(await p.evaluate(()=>inspected.i),i)
  }
  await p.locator('.sign[data-i="'+marks[1]+'"]').click()
  assert.equal(await p.locator('.chosen').count(),1)
  assert.equal(await p.locator('.picked').count(),1)
  assert.equal(await p.evaluate(()=>inspected.ink),26007001)
  await p.click('#toOriginal')
  assert(await p.locator('#full .outline').evaluate(e=>e.getBoundingClientRect().top<innerHeight))
  await p.click('#backText')
  await p.click('#reset')
  await p.click('#photos')
  assert(!await row.locator('.strip').isVisible())
  await p.click('#photos')
  await row.evaluate(r=>r.scrollIntoView({block:'center'}))
  // A real drag across a stem. Selection can begin or end inside an indexed group.
  const sides=await row.evaluate(r=>{
   const after=r.querySelector('.join')
   return [after.previousElementSibling.lastElementChild,after.firstElementChild].map(el=>{
    const {x,y,width,height}=el.getBoundingClientRect()
    return [x+width/2,y+height/2]
   })
  })
  await p.mouse.move(...sides[0]);await p.mouse.down();await p.mouse.move(...sides[1],{steps:5});await p.mouse.up()
  assert.equal(await p.locator('.chosen').count(),2)
  assert.match(await p.locator('#selection').innerText(),/1 interruption/)
  await p.click('#copySelection')
  assert.equal(await p.evaluate(()=>copied),await p.evaluate(()=>groupText(page.all.slice(focus.start,focus.end))))
  await p.click('#reset')
  await p.click('#copyPage')
  assert.equal(await p.evaluate(()=>copied.split('\n').length),10)
  const lengths=[]
  for(const mode of ['all','clear','none']){
   await p.selectOption('#spacing',mode)
   await p.click('#copyPage')
   lengths.push(await p.evaluate(()=>copied.length))
  }
  assert(lengths[0]>lengths[1] && lengths[1]>lengths[2])
  await p.selectOption('#spacing','none')
  await p.locator('[data-repeat]').first().click()
  assert.equal(await p.inputValue('#scope'),'run')
  assert.equal(await p.evaluate(()=>results.filter(r=>r.p===page).length),3)
  await p.click('#reset')
  await p.selectOption('#scope','line')
  await p.fill('#query','G3b')
  await p.press('#query','Enter')
  assert(await p.evaluate(()=>results.length>0&&results.every(r=>r.p.all[r.start].variant==='G3b')))
  await p.click('#variants')
  assert.equal(await p.evaluate(()=>results.length),16087)
  await p.locator('[data-result]').first().click()
  assert.equal(await p.locator('.chosen').count(),1)
  await p.click('#reset')
  await p.selectOption('#folio','26')
  await row.locator('.sign').last().click()
  await p.locator('.row').nth(6).locator('.sign').first().click({modifiers:['Shift']})
  assert.equal(await p.inputValue('#scope'),'across')
  assert(await p.evaluate(()=>focus.p===page && page.all[focus.start].row.n===6 && page.all[focus.end-1].row.n===7))
  await p.click('#reset')
  await p.click('#plus')
  await p.click('#fit')
  await p.click('#toggle')
  assert(!await p.locator('aside').isVisible())
  await p.click('#toggle')
  await p.click('#next')
  assert.match(p.url(),/#27$/)
  await p.click('#prev')
  assert.match(p.url(),/#26$/)
  const stats=await p.evaluate(()=>{
   let rows=0,signs=0,joins=0,overflows=0
   for(const pg of pages){
    display(pg)
    const nodes=pageArea.querySelectorAll('.row')
    if(nodes.length!==pg.rows.length)throw Error('Missing line '+pg.scan)
    if(pageArea.querySelectorAll('.strip').length!==pg.rows.length)throw Error('Missing photograph '+pg.scan)
    for(const row of pg.rows){
     const [a,c,d,f]=row.crop
     for(const m of row.marks){
      const [x,y,u,v]=m.box
      if(x<a||y<c||u>d||v>f)throw Error('Clipped ink '+m.ink)
     }
    }
    for(const el of nodes){
     const letters=el.querySelector('.letters')
     const first=letters.firstElementChild,last=letters.lastElementChild
     if(Math.abs(first.offsetTop-last.offsetTop)>1)throw Error('Wrapped row '+pg.scan)
    }
    const items=pageArea.querySelectorAll('.sign').length
    if(items!==pg.all.length)throw Error('Missing signs '+pg.scan)
    if($('scroll').scrollWidth>$('scroll').clientWidth+1)overflows++
    rows+=nodes.length;signs+=items;joins+=pageArea.querySelectorAll('.join').length
   }
   return {rows,signs,joins,overflows}
  })
  console.log(stats)
  assert.equal(stats.rows,5635);assert.equal(stats.signs,176329);assert.equal(stats.joins,627)
  for(const width of [390,760,1024]){
   await p.setViewportSize({width,height:820})
   for(const scan of ['24','26','158','203']){
    await p.selectOption('#folio',scan)
    assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width)
   }
  }
  await p.goto(pathToFileURL(path.resolve(__dirname,'../parallel/index.html')).href+'#24')
  await p.waitForFunction(()=>document.getElementById('readingBook').hash==='#24')
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})

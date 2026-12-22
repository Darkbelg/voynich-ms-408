const {chromium}=require('playwright')
const {pathToFileURL,fileURLToPath}=require('node:url')
const {existsSync}=require('node:fs')
const path=require('node:path')
const assert=require('node:assert/strict')
const url=pathToFileURL(path.resolve(__dirname,'index.html')).href
;(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME||'google-chrome',headless:true})
 try {
 const p=await b.newPage({viewport:{width:1420,height:940},offline:true})
 const failures=[]
 p.on('pageerror',err=>{console.error(err);failures.push(err.message)})
 p.on('requestfailed',r=>{if(r.failure()?.errorText!=='net::ERR_ABORTED')failures.push(r.url())})
 p.setDefaultTimeout(7500)
 await p.goto(url)
 await p.evaluate(()=>document.fonts.ready)
 assert(await p.evaluate(()=>[...document.fonts].some(f=>f.family.includes('408')&&f.status==='loaded')))
 console.log(await p.locator('#stats').innerText())
 await p.locator('.examples .plate img').first().evaluate(i=>i.decode())
 await p.screenshot({path:'/tmp/ms408-evidence.png'})
 await p.locator('.examples button').first().click()
 assert((await p.locator('#detail').innerText()).includes('50003020'))
 await p.locator('.close').click()
 const {totals,files}=await p.evaluate(()=>{
   const values={}
   const sources=new Set()
   const template=document.createElement('template')
   for(const [k,r] of Object.entries(atlas.focus)){
     const q=tokens(r.forms.split('|')[0])
     values[k]=['any','unit','trial'].map(scope=>findAll(q,{scope}).length)
   }
   for(const [k,renderPage] of Object.entries({plant:plantPage,drawing:drawingPage,use:usePage,study:studyPage,vessel:vesselPage,reading})){
     for(const [id] of records[k]){
       const h=renderPage(id)
       if(!h.includes('<h1>')||h.includes('undefined')) throw Error(k+' '+id+' invalid')
       template.innerHTML=h
       for(const el of template.content.querySelectorAll('a[href],img[src]')){
         const ref=el.getAttribute('href')||el.getAttribute('src')
         if(!ref||ref.startsWith('#'))continue
         const u=new URL(ref,location.href)
         if(u.protocol==='file:')sources.add(u.pathname)
       }
     }
   }
   return {totals:values,files:[...sources]}
 })
 console.log(totals)
 const missing=files.map(f=>fileURLToPath('file://'+f)).filter(f=>!existsSync(f))
 console.log(files.length,'local paths checked')
 assert.deepEqual(missing,[])
 await p.locator('#scope').selectOption('unit')
 await p.locator('#op').selectOption('edit')
 await p.locator('#parts').check()
 for(const page of ['plant/8','drawing/H010','drawing/F212','vessel/V22','use/cook','study/results','reading/timing','reading/neighbours','reading/carry','reading/poppy','plant/56','study/mixture','reading/thistle','reading/flowerseed','reading/heads','reading/drinkpair','reading/reversal','reading/centre','reading/series','reading/seeds','reading/cups','reading/strawberry','reading/arches','reading/spokes','reading/labour','reading/fiveleaf','reading/wash','reading/tubers','reading/piles','reading/veneris','reading/vervain','reading/jupiter','reading/equal','reading/thirds','reading/slants','reading/asphodel','reading/pairedcups','reading/glands','reading/chain','reading/comfrey','reading/inner','reading/powder','reading/between','reading/twins','reading/ivy','reading/zodiac','reading/house','reading/crowns','reading/wildginger','reading/coils','reading/borage','reading/blades','reading/drops','reading/leek','reading/stock','reading/flank','reading/refrain','reading/nested','reading/outlets','reading/sprays','reading/rim','reading/fourrows','reading/channel','reading/spout']){
   await p.goto(url+'#'+page)
   await p.waitForFunction(page=>section+'/'+key===page,page)
   await p.waitForTimeout(100)
   console.log(page,await p.locator('h1').innerText())
   if(page==='reading/carry'){
     const examples=await p.locator('.examples').innerText()
     for(const text of ['184035040 – 184035044','184036001 – 184036004','197019009 – 197019017'])assert(examples.includes(text))
   }
   if(['reading/carry','reading/poppy','reading/thistle','reading/flowerseed','reading/heads','reading/drinkpair','reading/reversal','reading/centre','reading/series','reading/seeds','reading/cups','reading/strawberry','reading/arches','reading/spokes','reading/labour','reading/fiveleaf','reading/wash','reading/tubers','reading/piles','reading/veneris','reading/vervain','reading/jupiter','reading/equal','reading/thirds','reading/slants','reading/asphodel','reading/pairedcups','reading/glands','reading/chain','reading/comfrey','reading/inner','reading/powder','reading/between','reading/twins','reading/ivy','reading/zodiac','reading/house','reading/crowns','reading/wildginger','reading/coils','reading/borage','reading/blades','reading/drops','reading/leek','reading/stock','reading/flank','reading/refrain','reading/nested','reading/outlets','reading/sprays','reading/rim','reading/fourrows','reading/channel','reading/spout'].includes(page)){
     const plates=p.locator('.examples .plate')
     assert.equal(await plates.count(),3)
     await plates.locator('img').evaluateAll(imgs=>Promise.all(imgs.map(img=>img.decode())))
     const clip=await plates.first().boundingBox(), end=await plates.last().boundingBox()
     clip.width=end.x+end.width-clip.x
     await p.screenshot({clip,path:path.join(__dirname,'plates',page.split('/')[1]+'-comparison.png')})
   }
 }
 await p.setViewportSize({width:390,height:844})
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 await p.screenshot({path:'/tmp/ms408-phone.png'})
 await p.goto(url+'#reading/strawberry')
 await p.waitForFunction(()=>section==='reading'&&key==='strawberry')
 await p.locator('#tip').selectOption('G3a')
 assert.equal(await p.evaluate(()=>hits.length),33)
 await p.goto(url+'#reading/poppy')
 await p.waitForFunction(()=>section==='reading'&&key==='poppy')
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 await p.locator('#tip').selectOption('G3a')
 assert.equal(await p.evaluate(()=>hits.length),5)
 await p.locator('#tip').selectOption('G3b')
 assert.equal(await p.evaluate(()=>hits.length),2)
 await p.locator('#tip').selectOption('G3')
 assert.equal(await p.evaluate(()=>hits.length),77)
 assert.deepEqual(failures,[])
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})

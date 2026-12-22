const {chromium}=require('playwright')
const {pathToFileURL,fileURLToPath}=require('node:url')
const fs=require('node:fs'),path=require('node:path')
const assert=require('node:assert/strict')
const url=pathToFileURL(path.resolve(__dirname,'index.html')).href
;(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME||'google-chrome',headless:true})
 try{
 const p=await b.newPage({viewport:{width:1200,height:940},offline:true})
 p.setDefaultTimeout(5000)
 const errors=[],sources=new Set(),photos=new Set()
 p.on('pageerror',err=>errors.push(err.message))
 p.on('requestfailed',r=>{if(r.failure()?.errorText!=='net::ERR_ABORTED')errors.push(r.url())})
 await p.goto(url)
 await p.evaluate(()=>document.fonts.ready)
 assert(await p.evaluate(()=>[...document.fonts].some(f=>f.family.includes('408')&&f.status==='loaded')))
 for(const k of ['slants','equal','thirds','vervain','veneris','jupiter','asphodel','pairedcups','glands','chain','comfrey','inner','powder','between','twins','ivy','zodiac','house','crowns','wildginger','coils','borage','blades','drops','leek','stock','flank','refrain','nested','outlets','sprays','rim','fourrows','channel','spout']){
   await p.click('nav a[href="#'+k+'"]')
   await p.waitForSelector('nav a[aria-current][href="#'+k+'"]')
   for(const body of k==='jupiter'?await p.evaluate(()=>planets):['']){
     if(body){
       await p.selectOption('#planet',body)
       await p.waitForFunction(x=>document.querySelector('h2').innerText.startsWith(x),body)
     }
     await p.evaluate(()=>Promise.all(Array.from(document.images,i=>i.decode())))
     for(const link of await p.evaluate(()=>[...document.links].map(a=>a.href))){
       if(link.startsWith('file:'))sources.add(fileURLToPath(link))
     }
     for(const src of await p.locator('article img').evaluateAll(imgs=>imgs.map(i=>i.src)))photos.add(src)
     assert(await p.evaluate(()=>Object.values(shots).every(r=>r.items.every(m=>m.codes.every(c=>glyphs[c]||(c==='?'&&[121114014,162316006].includes(m.id)))))))
     if(k==='equal'||k==='thirds'||k==='slants'||k==='chain'||k==='glands'){
       await p.screenshot({path:'/tmp/venus-'+k+'.png'})
     }
     for(const value of ['trial','none','cut'])await p.selectOption('#division',value)
     if(['crowns','wildginger','coils','borage','blades','drops','leek','stock','flank'].includes(k)){
       const summaries=()=>p.locator('summary').allTextContents()
       const base=await summaries()
       await p.check('#variants')
       assert.notDeepEqual(await summaries(),base)
       if(k!=='wildginger'){
         const tips=await summaries()
         await p.check('#low')
         assert.notDeepEqual(await summaries(),tips)
         await p.uncheck('#low')
       }
       if(k==='crowns'||k==='wildginger'||k==='leek'||k==='flank'||k==='stock')await p.screenshot({path:'/tmp/venus-'+k+'.png'})
       await p.uncheck('#variants')
       assert.deepEqual(await summaries(),base)
     }
     if(["refrain","nested","outlets","sprays","rim","fourrows","channel","spout"].includes(k)){
        assert(await p.locator('#outletReport').isVisible())
        for(const toggle of ['variants','low']){
          if(!await p.locator('#'+toggle+'Label').isVisible())continue
          const cards=p.locator('summary'), before=await cards.allTextContents()
          await p.check('#'+toggle)
          assert.notDeepEqual(await cards.allTextContents(),before,k+toggle)
          assert(await p.evaluate(()=>[...document.querySelectorAll('.forms')].every(e=>e.textContent&&!e.textContent.includes('undefined'))))
          await p.uncheck('#'+toggle)
          assert.deepEqual(await cards.allTextContents(),before)
        }
        if(['refrain','nested','outlets'].includes(k))await p.screenshot({path:'/tmp/venus-'+k+'.png'})
     }
     if(k==='zodiac'){
       await p.check('#tips')
       const tips=(await p.locator('summary').allTextContents()).slice(0,5).map(x=>x.match(/G3[ab]\?/)[0])
       assert.deepEqual(tips,['G3b?','G3a?','G3b?','G3b?','G3b?'])
       await p.screenshot({path:'/tmp/venus-zodiac.png'})
       await p.uncheck('#tips')
     }
     if(k==='powder'){
        const summary=p.locator('summary').first()
        await p.check('#powder')
        assert((await summary.innerText()).includes('G296 · G296? · G87?'))
        await p.selectOption('#leg','single')
        assert((await summary.innerText()).endsWith('G13.1?'))
        await p.selectOption('#leg','loose')
        assert((await summary.innerText()).endsWith('G8? · G8? · G9?'))
        await p.screenshot({path:'/tmp/venus-powder.png'})
        await p.selectOption('#leg','book')
        await p.uncheck('#powder')
     }
     if(['vervain','thirds','glands','inner','comfrey'].includes(k)){
        const button=['inner','comfrey'].includes(k)?'#inside':k==='glands'?'#hook':k==='vervain'?'#diagonal':'#one'
        const prev=await p.locator('.forms').allTextContents()
        await p.check(button)
        assert.notDeepEqual(prev,await p.locator('.forms').allTextContents())
        if(k==='comfrey'){
           assert.equal((await p.locator('summary').first().innerText()).split(' · ').length,7)
           await p.screenshot({path:'/tmp/venus-extra.png'})
        }
        if(k==='glands')await p.screenshot({path:'/tmp/venus-hooks.png'})
        await p.uncheck(button)
     }
     await p.locator('summary').first().click()
     await p.setViewportSize({width:375,height:812})
     assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),k+body)
     await p.setViewportSize({width:1200,height:940})
   }
 }
 assert.equal(photos.size,await p.evaluate(()=>Object.keys(shots).length))
 assert.deepEqual(errors,[])
 assert.deepEqual([...sources].filter(f=>!fs.existsSync(f)),[])
 console.log(photos.size,'photographs,',sources.size,'local links, font and controls verified offline')
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})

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
 assert.equal(await p.locator('#sample article').count(),3)
 await p.locator('#demo').screenshot({path:path.join(__dirname,'wheel.png')})
 for(const k of ['Kankaf','Stars','Pliny','India','Agrippa']){
   await p.selectOption('#source',k)
   for(const [g,n] of [['all',28],['test',3],['repeats',10]]){
     await p.selectOption('#scope',g)
     assert.equal(await p.locator('#results article').count(),n)
     const urls=await p.locator('a').evaluateAll(as=>as.map(a=>a.href))
     for(const u of urls.filter(u=>u.startsWith('file:')))assert(existsSync(fileURLToPath(u)),u)
     assert(!/undefined|NaN/.test(await p.locator('body').innerText()))
   }
 }
 await p.selectOption('#step','-1')
 await p.selectOption('#start','2')
 await p.locator('[data-pick="Kankaf 13 1"]').click()
 assert.equal(await p.locator('#results h3').allTextContents().then(x=>x.join(',')),'Spoke 2,Spoke 28,Spoke 15')
 await p.setViewportSize({width:378,height:806})
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 assert.deepEqual(failures,[])
 console.log('Wheel, sources, crops and phone width OK')
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})

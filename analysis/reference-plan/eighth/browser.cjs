const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch({executablePath:'/opt/google/chrome/chrome',headless:true})
 try{
 const p=await b.newPage({viewport:{width:888,height:1350},offline:true})
 const problems=[]
 p.on('pageerror',e=>problems.push(e.message))
 await p.goto(pathToFileURL(__dirname+'/index.html').href)
 await p.evaluate(()=>document.fonts.ready)
 const r=await p.locator('#lead').boundingBox()
 await p.screenshot({path:__dirname+'/comparison.png',clip:{x:0,y:0,width:888,height:r.y+r.height+2}})
 assert.equal(await p.locator('img').evaluateAll(nodes=>nodes.filter(n=>!n.naturalWidth).length),0)
 for(const i of [1,2,3,0]){
 await p.locator('[data-pair="'+i+'"]').click()
 assert.equal(await p.locator('#context rect').count(),i?2:6)
 }
 await p.locator('#toggle').click()
 assert.equal(await p.locator('#pairs svg:visible').count(),0)
 await p.locator('#toggle').click()
 for(const n of [1,0]){
   await p.locator('[data-fit="'+n+'"]').click()
   assert.match(await p.locator('#measurement').textContent(),n?/65 pixels/:/37 pixels/)
   await p.locator('#measure').screenshot({path:'/tmp/fit8-'+n+'.png'})
 }
 await p.locator('#context').screenshot({path:'/tmp/context8.png'})
 for(let width of [375,720,880,1024]){
   await p.setViewportSize({width,height:890})
   assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width)
 }
 assert.deepEqual(problems,[])
 process.stdout.write('Offline photographs, selection, overlays, mobile and desktop widths passed.\n')
 }finally{await b.close()}
})()

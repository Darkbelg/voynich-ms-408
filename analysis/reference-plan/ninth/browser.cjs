const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch({executablePath:'/opt/google/chrome/chrome',headless:true})
 try{
 const p=await b.newPage({viewport:{width:916,height:1390},offline:true})
 const problems=[]
 p.on('pageerror',e=>problems.push(e.message))
 p.on('requestfailed',e=>problems.push(e.url()))
 await p.goto(pathToFileURL(__dirname+'/index.html').href)
 await p.evaluate(()=>document.fonts.ready)
 const r=await p.locator('#lead').boundingBox()
 await p.screenshot({path:__dirname+'/comparison.png',clip:{x:0,y:0,width:916,height:r.y+r.height+2}})
 await p.locator('#four').screenshot({path:'/tmp/s9-four.png'})
 await p.locator('#rows').screenshot({path:'/tmp/s9-rows.png'})
 for(let i=0;i<8;i++){
 await p.locator('[data-pair="'+i+'"]').click()
 await p.evaluate(()=>Promise.all(Array.from(document.images).map(im=>im.decode())))
 await p.locator('#other').screenshot({path:'/tmp/s9-pair'+i+'.png'})
 await p.locator('#other button').last().click()
 assert((await p.locator('#context rect').count())>0)
 }
 await p.locator('#toggle').click()
 assert.equal(await p.locator('.mark:visible').count(),0)
 await p.locator('#toggle').click()
 for(let width of [375,720,880,1024]){
   await p.setViewportSize({width,height:890})
   assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width)
   if(width===375)await p.locator('#lead').screenshot({path:'/tmp/s9-mobile.png'})
 }
 assert.deepEqual(problems,[])
 process.stdout.write('Offline photographs, selection, overlays, mobile and desktop widths passed.\n')
 }finally{await b.close()}
})()

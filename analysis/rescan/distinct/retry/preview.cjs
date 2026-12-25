// Run with Playwright available on NODE_PATH. Render the same evidence in a compact still.
const { chromium }=require('playwright')
const { pathToFileURL }=require('node:url')
const path=require('node:path')
;(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME||undefined,headless:true})
 try{
 const p=await b.newPage({viewport:{width:1080,height:940}})
 await p.goto(pathToFileURL(path.join(__dirname,'index.html')).href)
 if(!await p.evaluate(()=>Array.from(document.querySelectorAll('figure img')).every(i=>i.naturalWidth===Number(i.getAttribute('width')))))throw new Error('Image size mismatch')
 await p.locator('#toggle').click()
 await p.locator('#third button').click()
 if(!await p.evaluate(()=>document.querySelector('dialog').open&&getComputedStyle(document.querySelector('b')).display==='none'))throw new Error('Zoom or marker controls')
 await p.keyboard.press('Escape')
 await p.locator('#toggle').click()
 await p.setViewportSize({width:390,height:805})
 if(await p.evaluate(()=>document.documentElement.scrollWidth>390||document.querySelector('dialog').open))throw new Error('Narrow view')
 await p.setViewportSize({width:1110,height:1310})
 await p.evaluate(()=>{
 const elt=document.createElement('main')
 elt.id='print'
 elt.innerHTML='<header><small>BEINECKE MS 408 &nbsp; / &nbsp; YALE UNIVERSITY LIBRARY</small><p><em class="name">F069 · red root</em><em class="four">F073 · open tubes</em><em class="tail">Three following positions</em></p></header>'
 for(const [id,title] of [['shelf','f99r   ·   Small plant drawings'],['row','f33v   ·   The same order on row 8'],['both','f33v   ·   Two lines higher, on both sides of the stem']]){
 const node=document.getElementById(id)
 node.querySelector('figcaption').textContent=title
 node.querySelector('p').remove()
 node.querySelector('small').remove()
 elt.appendChild(node)
 }
 document.body.replaceChildren(elt)
 })
 await p.addStyleTag({content:'main#print{padding:10px 0 20px;max-width:1070px}#print figure{margin-top:7px;padding:8px 11px}#print figcaption{font-size:20px;margin-bottom:5px}#print header{padding:0 12px}#print header p{margin:4px 0 10px}#print em{font-size:17px}'})
 await p.locator('#print').screenshot({path:path.join(__dirname,'comparison.jpg'),type:'jpeg',quality:96})
 console.log('Verified dimensions, marker toggle, zoom and 390px mobile layout, and rendered comparison.jpg')
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})

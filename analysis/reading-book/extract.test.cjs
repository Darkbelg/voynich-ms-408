const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const path=require('node:path')
const assert=require('node:assert/strict')
const test=require('node:test')

test('open illustrated extract offline and follow its absolute book links',async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({offline:true,viewport:{width:360,height:800}})
  p.setDefaultTimeout(7500)
  const book=pathToFileURL(path.resolve(__dirname,'index.html')).href
  const file=pathToFileURL(path.resolve(__dirname,'evidence/turn21/read.html')).href
  await p.goto(file)
  await p.evaluate(()=>document.fonts.ready)
  assert.equal(await p.locator('figure').count(),8)
  assert(await p.evaluate(()=>document.fonts.check('22px "MS 408 Forms"') &&
    [...document.images].every(i=>i.naturalWidth && i.src.startsWith('data:image/')) &&
    [...document.links].every(a=>/^(https:|file:\/\/\/)/.test(a.getAttribute('href'))) &&
    document.documentElement.scrollWidth<=innerWidth))
  assert.equal(await p.locator('section:first-of-type .forms .tentative').last().textContent(),'·')
  assert.equal(await p.locator('section:first-of-type .forms').last().locator('span').last().textContent(),'¶')
  for(const [i,key] of ['twofinishes','acrossthree','eyegap','doublepair'].entries()){
   if(i)await p.goto(file)
   await p.getByText('Inspect and edit these passages in the reading book').nth(i).click()
   await p.waitForSelector('#comparisons[open]')
   assert.equal(p.url(),book+'?divisions#compare/'+key)
   assert.equal(await p.inputValue('#comparisonSet'),key)
   await p.waitForFunction(()=>[...document.querySelectorAll('.passageInk img')].every(i=>i.naturalWidth))
  }
 }finally{await b.close()}
})

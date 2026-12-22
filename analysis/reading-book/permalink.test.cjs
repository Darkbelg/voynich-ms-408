const {chromium}=require('playwright')
const {pathToFileURL}=require('node:url')
const path=require('node:path')
const fs=require('node:fs/promises')
const assert=require('node:assert/strict')
const test=require('node:test')
const url=pathToFileURL(path.resolve(__dirname,'index.html')).href

test('open offline, follow an absolute link to the ink and revisit a contested division',async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({offline:true,viewport:{width:1360,height:940}})
  const errors=[]
  p.on('pageerror',err=>errors.push(String(err)))
  p.setDefaultTimeout(7500)
  await p.goto(url)
  await p.waitForSelector('.division.stop')
  assert.equal(await p.inputValue('#spacing'),'trial')
  for(const [hash,grade,text] of [['147/147008011/0','strong','two free cups'],
                               ['175/175002013/0','open','damaged ground'],
                               ['191/191009014/0','tentative','Reader B'],
                               ['158/158233012/4','open','star']]){
   await p.goto(url+'#'+hash)
   await p.waitForFunction(t=>document.querySelector('#boundaryDetail').textContent.includes(t),text)
   assert.equal(await p.getAttribute('#boundaryGrade','data-grade'),grade)
   assert.equal(await p.getAttribute('#linkSite','href'),url+'?divisions#'+hash)
   assert.deepEqual(await p.evaluate(()=>Array.from(document.querySelectorAll('a[href]'))
     .map(a=>a.getAttribute('href')).filter(h=>!URL.canParse(h))),[])
   if(grade==='open')assert(await p.isChecked('#showOpen'))
   await p.goto(url+'?divisions#'+hash)
   await p.waitForFunction(t=>document.querySelector('#boundaryDetail').textContent.includes(t),text)
   assert.equal(await p.getAttribute('#boundaryGrade','data-grade'),grade)
  }
  await p.goto(url)
  await p.click('#ruleHelp')
  await p.click('a[data-site="81/81006005/0"]')
  await p.waitForFunction(()=>document.querySelector('#boundaryDetail').textContent.includes('123 of 135'))
  assert.match(p.url(),/#81\/81006005\/0$/)
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})

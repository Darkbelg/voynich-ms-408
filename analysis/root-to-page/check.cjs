const {chromium}=require('playwright-core'),{pathToFileURL}=require('node:url'),assert=require('node:assert/strict');
(async()=>{
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true})
try{
const page=await browser.newPage({offline:true})
await page.goto(pathToFileURL(process.cwd()+'/index.html').href)
let result=await page.evaluate(async()=>{
 let check=(t,m)=>{if(!t)throw Error(m)}
 let go=hash=>{history.replaceState(null,'','#'+hash);draw()}
 check(document.querySelector('aside h2').textContent.includes('212'),'initial')
 for(let [k,n] of [['parts',238],['pages',134],['extra',4],['picks',18],['catalog',38],['f87v',2]]){
  go(k);check(main.querySelectorAll('.grid a').length==n,k)
  if(k=='parts'||k=='pages'){el('filter').selectedIndex=3;el('filter').onchange();check(main.querySelectorAll('.grid a').length==(k=='parts'?44:9),'filter')}
 }
 for(let k of ids){
  go(k);check(!!main.querySelector('aside'),k)
  check(main.querySelectorAll('article').length==matches(k).length,k+' links')
  for(let p of matches(k))check(!!main.querySelector('a[href="#'+other(k,p)+'/'+k+'"]'),k+' reverse')
 }
 for(let [s,v] of [['f1v','204'],['f29r','159'],['#212','f18v'],['H033','212']]){
  el('lookup').querySelector('input').value=s;el('lookup').requestSubmit()
  check(el('cards').innerText.includes(v),'search '+s)
 }
 go('212/H033');show('212',true);await el('stage').firstChild.decode();check(!!el('stage').querySelector('i'),'overlay');scale(1.4);el('zoom').close()
 go('findings');await Promise.all([...main.querySelectorAll('img')].map(i=>i.decode()))
 return [ids.length,E.length]
})
assert.deepEqual(result,[376,735]);console.log('Offline Chrome passed',result)
}finally{await browser.close()}
})()

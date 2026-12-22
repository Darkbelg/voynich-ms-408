const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const {chromium}=require(process.argv[2]);
const root=path.resolve(__dirname,'..');
const url=require('node:url').pathToFileURL(path.resolve(root,'index.html')).href;
(async()=>{
 const browser=await chromium.launch({executablePath:process.argv[3]});
 try{
  const p=await browser.newPage({viewport:{width:1250,height:910}}),errors=[];
  p.setDefaultTimeout(7500);
  p.on('pageerror',e=>errors.push(e.message));
  p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
  p.on('requestfailed',r=>{if(!r.failure()?.errorText.includes('ABORTED'))errors.push(r.url())});
  await p.goto(url+'#patterns/all/0/0');await p.waitForSelector('#patternList');
  const data=await p.evaluate(()=>{
   for(const t of patternData){
    if(t.first.n===t.next.n||t.options.some(o=>!o.options.includes(t)))throw Error(t.code);
    for(const o of t.options)if(o.code.slice(0,3)!==t.code.slice(0,3)||[...o.code].filter((c,i)=>t.code[i]!==c).length!==1)throw Error(o.code);
    const div=document.createElement('div');div.innerHTML=patternInfo(t);
    if(!div.querySelector('a[href^="#middles/"]')||div.textContent.includes('undefined'))throw Error(t.code);
   }
   for(const id of repeats){
    const t=interiors.slice(id-2,id+1);
    if(!t.every(r=>r.group&&r.n===t[0].n)||t[2].group!==t[0].group)throw Error(id);
   }
   return [patternData.length,patternData.filter(t=>t.options.length).length,patternData.filter(t=>t.close.length).length];
  });
  assert.equal(data[0],1044);assert.equal(data[2],287);
  await p.locator('#patternList a[href^="#related/"]').first().click();await p.waitForSelector('main h1:text("Change one feature")');
  await p.locator('#patternList a[href^="#middles/"]').first().click();await p.waitForSelector('#mfMode');
  await p.goto(url+'#patterns/all/0/0');await p.selectOption('#sortPatterns','ring');await p.waitForURL(/patterns\/ring/);
  await p.selectOption('#patternPage','134');await p.waitForURL(/ring\/134/);
  await p.click('main a[href="#repetition/53"]');
  for(let i=53;i<=57;i++){
   await p.goto(url+'#repetition/'+i);
   await p.waitForSelector('a[href="middles/passages/'+i+'.png"]');
   assert.equal(await p.locator('.triad article').count(),3);
   for(const ext of ['.png','-page.jpg'])assert.ok(fs.existsSync(path.resolve(root,'middles/passages/'+i+ext)));
  }
  await p.setViewportSize({width:390,height:790});
  await p.goto(url+'#patterns/change/0/8');await p.waitForSelector('#patternList');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.deepEqual(errors,[]);console.log(data);
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

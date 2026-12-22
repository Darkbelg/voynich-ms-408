// File-only check. Pass local paths to playwright-core and the Chrome executable.
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
const {chromium}=require(process.argv[2]);
const base=path.resolve(__dirname,'..');
const url=pathToFileURL(path.join(base,'index.html')).href;
const read=file=>JSON.parse(fs.readFileSync(path.join(base,file),'utf8').trim().split(/^[^=]*=/)[1].slice(0,-1));
async function check(browser){
  const page=await browser.newPage({viewport:{width:1280,height:940}});
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
  page.on('requestfailed',r=>{if(!r.failure()?.errorText.includes('ABORTED'))errors.push(r.url())});
  page.setDefaultTimeout(12000);
  await page.goto(url);
  const index=await page.evaluate(()=>mapIndex);
  const scans=read('atlas.js');
  assert.equal(await page.locator('.scans .card').count(),213);
  let count=0,drawn=0,circular;
  for(const p of scans){
    for(const src of [p.frame,p.file,...p.regions.map(z=>z.view)])assert.ok(fs.existsSync(path.resolve(base,src)),src);
    const n=p.n;
    if(n===3){count+=336;drawn+=336;continue}
    const s=index[n],auto=read('mapping/pages/'+n+'.js'),rows=[...auto,...s.marks];
    assert.ok(s.assessment&&s.reader);
    assert.equal(rows.length,s.count);
    assert.equal(new Set(rows.map(r=>r.id)).size,s.count);
    if(n>=4&&n<=206)assert.ok(rows.length,n);
    for(const r of rows){
      const [x,y,a,b]=r.b;
      assert.ok(x>=0&&y>=0&&x<a&&y<b&&a<=p.w&&b<=p.h,n+' '+r.id);
      if(r.zone){
        const z=p.regions.find(z=>z.id===r.zone);
        const [u,v,w,h]=r.uv;
        assert.ok(z&&u>=0&&v>=0&&w>u&&h>v&&w<=z.w&&h<=z.h&&r.guide<=z.lines,n+' '+r.id);
        if(n===121&&z.kind==='ring'&&!circular)circular=r;
      }else assert.ok(fs.existsSync(path.resolve(__dirname,r.source.split('#')[0])));
    }
    count+=rows.length;drawn+=s.marks.length;
  }
  console.log('Checked',scans.length,'scans,',count,'default boxes,',drawn,'drawn by readers');
  const go=async(hash,selector)=>{
    await page.evaluate(h=>location.hash=h,hash);
    await page.waitForSelector(selector);
  };
  await page.click('.scans [href="#3"]');
  await page.waitForSelector('#rects .on');
  assert.equal(await page.locator('#rects .unit').count(),336);
  await page.selectOption('#layer','2');
  assert.equal(await page.locator('#rects .unit').count(),338);
  await page.click('.leaf [href="#4"]');
  await page.waitForSelector('.leaf [href="#4/regions"]');
  assert.equal(await page.locator('#rects .unit').count(),index[4].count);
  assert.match(await page.textContent('#info'),/Two long thin uprights/);
  await page.click('#next');
  assert.match(page.url(),/#4\/1\/M2$/);
  await page.selectOption('#layer','marks');
  assert.equal(await page.locator('#rects .unit').count(),index[4].marks.length);
  await page.selectOption('#layer','1');
  await page.selectOption('#jump','G1');
  await page.selectOption('#size','in');
  await page.click('#boxes');
  assert.equal(await page.locator('#rects .on').isVisible(),false);
  await go('121/1/'+circular.id,'.leaf [href="#121/regions"]');
  assert.match(await page.textContent('#info'),/Ring/);
  assert.equal(await page.locator('#info svg.context').count(),2);
  assert.ok(await page.locator('#rects polygon.on').count());
  await page.click('#info a[href^="#121/s"]');
  await page.waitForSelector('#line');
  await go('158','.leaf [href="#158/regions"]');
  assert.equal(await page.locator('#rects .unit').count(),index[158].count);
  await go('194/1/M5','.leaf [href="#194/regions"]');
  assert.match(await page.textContent('#info'),/Fourth of six/);
  await page.waitForSelector('#info a[href="#194/check1"]');
  if(process.argv[4])await page.screenshot({path:process.argv[4]});
  await page.selectOption('#layer','old');
  assert.ok(await page.locator('#info [data-to="1"]').count());
  await go('1','.leaf [href="#1/regions"]');
  assert.match(await page.textContent('.leaf'),/No writing groups marked/);
  await go('find','#q');
  await page.selectOption('#type','manual');
  await page.fill('#q','194 fourth of six');
  await page.click('[href="#194/1/M5"]');
  await page.waitForSelector('#rects .on');
  await page.setViewportSize({width:390,height:844});
  await go('170/1/M1','.leaf [href="#170/regions"]');
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  assert.deepEqual(errors,[]);
  console.log('Offline map links, layers, zoom, search, guide links, mobile width and empty surface passed.');
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.argv[3]});
  try{await check(browser)}finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

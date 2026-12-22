/* Optional UI tests. Run with Node, Playwright and an installed Chromium. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL,fileURLToPath}=require('node:url');
const path=require('node:path');
const fs=require('node:fs');
const counts=require('./counts.json');
const recordCount=n=>n.toLocaleString('en-US')+' records';
const url=pathToFileURL(path.resolve(__dirname,'index.html')).href;

(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME||undefined,headless:true});
 try {
  const page=await browser.newPage({viewport:{width:1440,height:960},offline:true});
  page.setDefaultTimeout(7500);
  const errors=[];
  const capture=async name=>{
   if(process.env.PLANT_PREVIEWS)await page.screenshot({path:path.join(process.env.PLANT_PREVIEWS,name+'.png')});
  };
  page.on('pageerror',e=>errors.push(String(e)));
  page.on('requestfailed',r=>{if(r.failure()?.errorText!=='net::ERR_ABORTED')errors.push(r.url())});
  page.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())});
  async function links(){
   for(const link of await page.locator('a').evaluateAll(nodes=>nodes.map(el=>el.href))){
    if(link.startsWith('file:'))assert.ok(fs.existsSync(fileURLToPath(link)),link);
   }
  }
  async function go(hash,sel){
   await page.goto(url+hash);
   await page.waitForSelector(sel);
   await links();
  }
  const visible=s=>page.waitForSelector(s);
  const text=s=>page.locator(s).innerText();
  await go('','.plate[data-zoom="cotton-054-01"]');
  assert.equal(await page.locator('.item').count(),372);
  await page.locator('.plate').first().click();
  await page.click('#plus');
  assert.ok(await page.locator('dialog[open] .pan').evaluate(p=>p.scrollWidth>p.clientWidth));
  await page.keyboard.press('Escape');
  await page.fill('#rail','f37v');
  await page.click('.item[href="#compare/H072"]');
  await visible('[data-zoom="auslasser-143r"]');
  await page.selectOption('#group','tests');
  await page.fill('#rail','');
  assert.equal(await page.locator('.item').count(),5);
  await page.selectOption('#mode','shape');
  await visible('.scroll .tile[aria-current]');
  assert.ok((await text('.scroll .tile:first-child .kicker')).startsWith('SHAPE #1'));
  await page.selectOption('#book','cotton');
  await visible('.plate[data-zoom^="cotton-"]');
  await page.click('#next');
  await visible('.plate[data-zoom^="cotton-"]');
  await go('#drawings','.held');
  assert.equal(await page.locator('.held article').count(),3);
  await page.selectOption('#subset','review');
  assert.equal(await text('#count'),'13 records');
  await go('#index','#status');
  assert.ok(counts.entries>4659);
  assert.equal(await text('#count'),recordCount(counts.entries));
  await page.selectOption('#status','missing');
  assert.equal(await text('#count'),'55 records');
  await page.locator('#items a.tile').first().click();
  await visible('.blank');
  await go('#index/cotton','#status');
  await page.fill('#q','vervain');
  await page.click('a[href="#ref/cotton-054-01"]');
  await visible('[data-zoom="cotton-054-01"]');
  await page.selectOption('#group','');
  await page.click('.item[href="#ref/cotton-054-01/H001"]');
  await visible('[data-zoom="H001"]');
  await visible('[data-zoom="cotton-054-01"]');
  await go('#research','#scope');
  assert.equal(await text('#count'),'933 records');
  for(const [scope,count] of [['unplaced',4],['folio',68],['exact',861]]){
   await page.selectOption('#scope',scope);
   assert.equal(await text('#count'),count+' records');
  }
  await page.fill('#q','Salvia f3r');
  await page.click('a[href="#proposal/H004/garden-4289"]');
  await visible('.chosen');
  assert.match(await text('.chosen'),/Sherwood/);
  assert.match(await text('.study'),/Salvia/);
  await go('#proposal/H050/early-grolier-f27r','.chosen');
  await page.waitForFunction(()=>document.querySelector('.chosen')?.textContent.includes('folio only'));
  await go('#sources','.listing');
  assert.equal(await page.locator('.line').count(),counts.books);
  await go('#shelf','#batch');
  assert.equal(await text('#count'),'57 records');
  await capture('shelf');
  await page.selectOption('#batch','Latest 29');
  assert.equal(await text('#count'),'29 records');
  await page.fill('#q','MS.335');
  await page.click('#items a[href="#index/well335"]');
  await visible('#status');
  assert.equal(await text('#count'),'116 records');
  await page.fill('#q','Nenufar');
  await page.click('a[href="#ref/well335-v0273-01"]');
  await visible('[data-zoom="well335-v0273-01"]');
  await links();
  assert.match(await text('#evidence'),/view 274/);
  const well=await page.locator('a[href*="jcufy2hj.html#273/"]').getAttribute('href');
  assert.match(well,/273\/\d+$/);
  await go('#compare/H003/well335-v0273-01','a[href$="jcufy2hj.html#273/6"]');
  assert.match(await text('#evidence'),/Nymphaea/);
  await visible('a[href$="jcufy2hj.html#274/6"]');
  await capture('nenufar');
  await page.click('a[href$="jcufy2hj.html#274/6"]');
  await visible('#other');
  await page.waitForFunction(()=>['scan','other'].every(id=>document.getElementById(id).naturalWidth>0));
  assert.match(await page.locator('#scan').getAttribute('src'),/0274\.jpg$/);
  assert.match(await page.locator('#other').getAttribute('src'),/006\.jpg$/);
  await go('#index/latest','#status');
  const latestCount=await page.evaluate(()=>herbals.shelf.filter(b=>b.batch==='Latest 29').reduce((n,b)=>n+Number(b.pictures),0));
  assert.equal(await text('#count'),recordCount(latestCount));
  await page.waitForFunction(()=>document.querySelector('#items img').naturalWidth>0);
  await capture('newest');
  await page.fill('#q','hert worte');
  await visible('a[href="#ref/well409-v0269-01"]');
  await go('#index/sloane4016','#status');
  assert.equal(await text('#count'),'475 records');
  await page.fill('#q','Alimen');
  await page.click('a[href="#ref/sloane4016-016r-c"]');
  await visible('a[href*="sloane4016.html#41/"]');
  assert.match(await text('#evidence'),/Alumen/);
  assert.match(await text('#evidence'),/Alimen/);
  await go('#index/ljs62','#status');
  await page.fill('#q','περιστεροβότανο');
  assert.ok(await page.locator('#items a.tile').count()>=2);
  assert.ok(await page.locator('#items a.tile').count()<10);
  await go('#index/ljs278','#status');
  await page.fill('#q','درخت سیب');
  await visible('a[href="#ref/ljs278-v0013-01"]');
  assert.ok(await page.locator('#items a.tile').count()<32);
  await go('#shelf','#batch');
  await page.selectOption('#result','none');
  await page.fill('#q','MS.575');
  assert.equal(await text('#count'),'1 record');
  await links();
  await page.setViewportSize({width:390,height:844});
  for(const [hash,sel] of [['#compare/H004/cotton-054-01','.plate'],['#index','.grid'],['#drawings','.held'],['#research','#scope'],['#sources','.listing .line'],['#shelf','#batch'],['#index/latest','#status'],['#compare/H003/well335-v0273-01','a[href*="jcufy2hj.html"]']]){
   await go(hash,sel);
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),hash);
  }
  await capture('mobile');
  assert.deepEqual(errors,[]);
  console.log('Offline navigation, filters, zoom, missing images, both comparison directions, source links and phone widths passed.');
 } finally {await browser.close()}
})()

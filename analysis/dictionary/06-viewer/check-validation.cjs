'use strict';
const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require(process.argv[2]);
const entry = pathToFileURL(path.resolve(__dirname,'index.html')).href;
global.window = global;
require('./records.js');
require('./validation-data.js');
const all = Object.values(validation.cases).flat();
const targets = all.filter(r=>r.role!=='repeat');
const locations = new Map(dictionary.occurrences.map(o=>[o.id,o]));
assert.equal(targets.length,448);
for (const n of new Set(targets.map(r=>r.target_scan))) {
  const scan = dictionary.scans.find(s=>s.scan===n);
  global.document = {currentScript:{}};
  require('./'+scan.details);
  const chunk = document.currentScript.payload;
  for (const r of targets.filter(r=>r.target_scan===n)) {
    const row = chunk.index[r.target];
    assert.ok(row,r.code);
    assert.deepEqual(row.rect,r.rect,r.code);
    assert.deepEqual(row.box,r.core,r.code);
    assert.equal(row.parent,r.parent,r.code);
    const v = locations.get(row.parent).stored;
    if (r.target_view) assert.equal(path.resolve('../05-validation',r.target_view),path.resolve((v.arc||v).path),r.code);
  }
}
async function check(browser) {
  const page = await browser.newPage({viewport:{width:1360,height:910}});
  page.setDefaultTimeout(5000);
  const errors = [];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('requestfailed',r=>errors.push(r.url()));
  page.on('request',r=>{if(!r.url().startsWith('file:')) errors.push(r.url());});
  const read = sel => page.textContent(sel);
  const wait = (selector,value) => page.waitForFunction(([s,v])=>document.querySelector(s)?.textContent.includes(v),[selector,value]);
  const visit = async (id,check) => {
    await page.goto(entry+'#scan='+Number(id.slice(1,4))+'&id='+id+(check?'&check='+check:''));
    await wait('#transformed h3',id);
    if(check) await wait('#validation',check);
  };
  await page.goto(entry);
  assert.equal(await page.locator('#checks select option').count(),69);
  assert.match(await read('#checks'),/320 cell/);
  assert.equal(await page.evaluate(()=>dictionary.scans.filter(s=>s.preview && s.original && s.overlay).length),213);
  assert.equal(await page.evaluate(()=>dictionary.occurrences.filter(o=>o.state==='obscured').length),7);
  await page.click('#checks a[href*="422479"]');
  await wait('#validation','422479');
  assert.match(await read('#validation'),/0.686619/);
  assert.equal(await page.locator('#validation a[href$=".tsv"]').count(),2);
  await page.locator('#comparisonCard img').evaluate(img=>img.decode());
  await page.click('#validation article a[href*="scan=85"]');
  await wait('#retrieval','b-s085-001-0-72@21+1');
  assert.equal(await read('#extent'),'[2221, 185, 2295, 209)');
  await page.click('#validation article a[href*="scan=9&"]');
  await wait('#heading','4r');
  await page.selectOption('#validation select','6');
  await wait('#validation','234626');
  assert.match(await read('#validation'),/180° without a new search/);
  await page.selectOption('#validation select','3');
  await wait('#validation','Unreviewed');
  assert.equal(await page.locator('#comparisonCard img').count(),0);
  assert.equal(await page.locator('#comparisonCard svg.footprint').count(),2);
  await page.click('#checks a[href*="853250"]');
  await wait('#validation','853250');
  assert.match(await read('#validation'),/failed/);
  await page.click('#validation article a[href*="scan=139"]');
  await wait('#validation','s135-005');
  await visit('s009-005');
  assert.match(await read('#coverage'),/obscured100%/);
  assert.match(await read('#validation'),/Outside the 64/);
  await visit('s009-006');
  assert.match(await read('#coverage'),/unresolved100%/);
  await visit('s197-005','195525');
  assert.match(await read('#validation'),/Exclude from independent/);
  await visit('s133-010','420235');
  assert.match(await read('#validation'),/96, 0, 6272, 210/);
  for (const [id,x,y,u,v] of [['s133-004',40,1660,1160*19/44,170],['s134-001',400,1650,1005*18/38,130]]) {
    await visit(id);
    await page.click('#transformed button:has-text("Clipped projection")');
    await wait('#transformed h3','Clipped projection');
    assert.equal(await page.evaluate(([x,y,u,v])=>{
      const m = clippedMap(active.companion), p=m.inverse(u,v), q=m.forward(x,y);
      return Math.hypot(p[0]-x,p[1]-y,q[0]-u,q[1]-v)<1e-6 && m.inverse(0,0)===null && m.forward(2000,0)===null;
    },[x,y,u,v]),true,id);
  }
  await visit('s133-012');
  await page.click('#transformed button:has-text("Full revolution")');
  await wait('#transformed h3','Unrolled band');
  await page.click('#checks a[href*="994361"]');
  await wait('#validation','994361');
  await page.click('#validation article a[href*="scan=170"][href*="check="]');
  await wait('#extent','416, 850, 606, 3040');
  assert.equal(await page.inputValue('#angle'),'270');
  await page.click('#validation article a[href*="s157-005"]');
  await wait('#transformed h3','s157-005');
  assert.equal(await page.locator('#evidence article:first-of-type a.repeat').count(),10);
  assert.deepEqual(errors,[]);
  console.log('448 targets joined. Offline validation navigation, judgments, abstentions, controls, shared results, coverage, projections and repeat checks passed.');
}
(async () => {
  const browser = await chromium.launch({executablePath:process.argv[3]});
  try { await check(browser); } finally { await browser.close(); }
})().catch(err=>{console.error(err); process.exitCode=1;});

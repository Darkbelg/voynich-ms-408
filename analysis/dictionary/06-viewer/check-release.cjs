'use strict';
// Combined release only. Run locally with playwright-core and an installed Chrome.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {chromium} = require(process.argv[2]);
const {pathToFileURL} = require('node:url');
const path = require('node:path');
const url = pathToFileURL(path.resolve(__dirname,'index.html')).href;
const ref = JSON.parse(fs.readFileSync(path.resolve(__dirname,'browser-expected-all.jsonl'),'utf8'));
async function check(browser) {
  const page = await browser.newPage({viewport:{width:1380,height:940}});
  page.setDefaultTimeout(6000);
  const failures = [];
  page.on('pageerror',e=>failures.push(e.message));
  page.on('requestfailed',r=>failures.push(r.url()));
  page.on('request',r=>{if (!r.url().startsWith('file:')) failures.push(r.url());});
  const read = () => page.textContent('#retrieval');
  const wait = async (value,timeout=6000) => {
    await page.waitForFunction(v=>document.querySelector('#retrieval').textContent.includes(v),value,{timeout})
      .catch(async e=>{throw Error(value+' missing. '+(await read()).slice(0,480)+' '+failures+' '+e.message);});
  };
  const lookup = async (id,expected) => {
    await page.fill('#search',id);
    assert.equal(await page.locator('.tile').count(),1,id);
    await page.click('.tile');
    await wait(expected);
  };
  await page.goto(url);
  const audit = await page.evaluate(()=>{
    const files = new Set(), addPath = file=>{if (file) files.add(file);};
    for (const s of data.scans) {
      for (const key of ['original','preview','overlay','details','grid']) addPath(s[key]);
      for (const f of s.footprints||[]) addPath(f.path);
    }
    for (const o of records.values()) {
      for (const file of [o.stored?.path,o.stored?.arc?.path,o.companion?.path,o.site?.sheetPath,o.visibilityNotes?.path]) addPath(file);
      for (const row of o.intervals||[]) addPath(row.readerPath);
      for (const id of [...o.parents,...o.alternatives,...(o.repeats||[]).map(r=>r.id)]) if (!records.has(id)) throw Error(id);
    }
    addPath(data.spiral.path);
    for (const r of data.exposures) addPath(r.plate);
    for (const r of checkRows.values()) {
      if (r.judge1) {
        for (const suffix of ['.jpg','A.png','B.png']) addPath(auditRoot+'cards/'+r.code+suffix);
        for (const id of [r.judge1,r.judge2]) addPath(auditRoot+'judgments/'+id+'.tsv');
      }
      for (const side of [true,false]) if (!scans.has(+new URLSearchParams(checkURL(r,side).slice(1)).get('scan'))) throw Error(r.code);
    }
    for (const q of data.queries) {
      for (const id of [q.query_id,...q.hits.map(h=>h.id),...q.exclusions.map(e=>e.id)]) {
        const params = new URLSearchParams(indexURL(id).slice(1));
        if (records.get(params.get('id'))?.scan!==+params.get('scan')) throw Error(id);
      }
      for (const hit of q.hits) for (const note of hit.notes||[]) addPath('../04-families/all/'+note);
    }
    for (const a of document.querySelectorAll('script[src],link[href],a[target]')) addPath(a.getAttribute('src')||a.getAttribute('href'));
    return {files:[...files],phase:data.queries.filter(q=>q.phase==='post-scoring').length,
      cards:checkRows.size, grids:data.scans.filter(s=>s.grid).length};
  });
  assert.deepEqual([audit.phase,audit.cards,audit.grids],[56,452,206]);
  for (const file of audit.files) assert.ok(fs.statSync(path.resolve(__dirname,file)).isFile(),file);
  console.log(audit.files.length,'distinct local file references checked.');
  await page.click('#checks a[href*="853250"]');
  await page.click('#validation article a[href*="28%2B3"]');
  await wait('Saved after scoring');
  assert.match(await read(),/#1 · partial.*0.801296.*#2 · closest partial.*#3 · partial/);
  assert.equal(await page.locator('#retrieval .output article a[href*="notes.md"]').count(),6);
  assert.equal(await page.locator('#retrieval .output article').count(),5);
  await page.locator('#retrieval .output article:first-of-type a.context').click();
  await wait('Incoming comparisons');
  assert.match(await read(),/Saved after scoring/);
  await page.click('#retrieval .directions a.context[href*="28%2B3"]');
  await wait('0.801296');
  await page.click('#retrieval a[href*="28%2B2"]');
  await wait('b-s057-001-0-294@34+2');
  await page.click('#examples a[href*="s010-001"]');
  await wait('0.801296');
  await page.getByRole('button',{name:'180° · saved'}).click();
  await wait('#1 · control');
  await page.click('#retrieval .output a[href*="853250"]');
  await page.waitForFunction(()=>document.querySelector('#validation article')?.textContent.includes('0.745449'));
  await lookup('t02-s009-004-448-256','12 px contrast margin');
  assert.match(await read(),/Excluded as target · obscured-risk/);
  await lookup('f044-1078-976','Withheld');
  assert.equal(await page.locator('#retrieval .output article').count(),0);
  await lookup('t02-s134-011-6697-0','3510, 0, 3574, 64');
  const roundTrip = await page.evaluate(()=>{
    const m=storedView(active.stored), p=m.inverse(3542,32);
    return {p,uv:m.forward(...p)};
  });
  assert.ok(roundTrip.p[0]>=973 && roundTrip.p[0]<1051 && roundTrip.p[1]>=1782 && roundTrip.p[1]<1867);
  assert.ok(Math.hypot(roundTrip.uv[0]-3542,roundTrip.uv[1]-32)<1e-6);
  await page.click('#examples a[href*="s014-001"]');
  await wait('Frozen results · development index');
  assert.match(await read(),/#1 · counterexample.*0.798931.*#3 · closest partial.*0.784368/);
  await page.getByRole('button',{name:'90°',exact:true}).click();
  await wait('Compare across all scans');
  await page.getByRole('button',{name:'Compare across all scans'}).click();
  await wait('Exploratory browser search',60000);
  const actual = await page.evaluate(()=>localHits.get('b-s014-001-0-116@58+3/90').hits.map(h=>[h.id,h.score]));
  assert.deepEqual(actual.map(h=>h[0]),ref.hits.map(h=>h.id));
  const delta = Math.max(...actual.map((h,i)=>Math.abs(h[1]-ref.hits[i].score)));
  assert.ok(delta<=0.000002,delta);
  await page.click('#retrieval .output article:first-of-type a.context');
  await wait('Incoming comparisons');
  assert.match(await read(),/b-s014-001-0-116@58\+3/);
  await page.click('#retrieval .directions a.context[href*="extra=90"]');
  await wait('extra turn 90°');
  assert.deepEqual(failures,[]);
  console.log('Combined offline navigation, 4v links, controls, projected cautions, sector reverse map, saved phases and live 90-degree lookup passed. Maximum score difference',delta);
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.argv[3]});
  try { await check(browser); } finally { await browser.close(); }
})().catch(err=>{console.error(err);process.exitCode=1;});

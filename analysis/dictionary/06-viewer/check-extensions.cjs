'use strict';
// Exercise the 02 visibility overlay and the post-scoring 03 additions.
const assert = require('node:assert/strict');
const {chromium} = require(process.argv[2]);
const {pathToFileURL} = require('node:url');
const path = require('node:path');
const url = pathToFileURL(path.resolve(__dirname,'index.html')).href;
async function check(browser) {
  const page = await browser.newPage({viewport:{width:1380,height:940}});
  page.setDefaultTimeout(5000);
  const failures = [];
  page.on('pageerror',e=>failures.push(e.message));
  page.on('requestfailed',r=>failures.push(r.url()));
  page.on('request',r=>{if(!r.url().startsWith('file:')) failures.push(r.url());});
  const read = sel => page.textContent(sel);
  const wait = async (selector,value) => {
    await page.waitForFunction(([s,v])=>document.querySelector(s)?.textContent.includes(v),[selector,value])
      .catch(async e=>{throw Error(value+' missing. '+(await read(selector)).slice(0,500)+' '+failures+' '+e.message);});
  };
  const lookup = async (id,sel,expected) => {
    await page.fill('#search',id);
    assert.equal(await page.locator('.tile').count(),1,id);
    await page.click('.tile');
    await wait(sel,expected);
  };
  await page.goto(url);
  assert.deepEqual(await page.evaluate(()=>[records.size,data.comparisons.length,
    Object.keys(data.visibilityWarnings).length,data.occurrences.filter(o=>o.visibilityNotes).length,
    new Set(data.occurrences.flatMap(o=>(o.intervals||[]).map(r=>r.id))).size]),[2681,41,420,9,152]);
  await page.selectOption('#layer','closeCoverage');
  assert.deepEqual(await page.evaluate(()=>{
    const totals = {};
    for (const s of data.scans) for (const [k,p] of coverage(s,corners(frame(s)))) totals[k]=(totals[k]||0)+p;
    return totals;
  }),{inspected:3950185,unresolved:1730228,unexamined:2501717300});
  await lookup('f044-1078-976','#evidence','[962, 942, 1092, 1032)');
  assert.match(await read('#coverage'),/unresolved100%.*s044-005/);
  assert.match(await read('#evidence'),/ca · unobservable.*cb · absent/);
  assert.ok(await page.locator('#surface .obscuredOutline').count()>0);
  await page.click('#evidence a[href*="id=s044-005"][href*="pick="]');
  await wait('#evidence','edgesD');
  assert.equal(await read('#extent'),'[962, 942, 1092, 1032)');
  await lookup('f134-2544-2165','#evidence','Possible slant counts · 1 or 2');
  assert.match(await read('#evidence'),/Possible slant counts · 2 or 3/);
  assert.equal(await page.evaluate(()=>coverage(current,selected).find(r=>r[0]==='inspected')[1]),7440);
  await lookup('d025-867-513','#evidence','closeD · present / unclear');
  assert.equal(await page.locator('#evidence a[href*="id=d025-736-511"]').count(),2);
  await page.locator('#evidence a[href*="id=d025-736-511"]').first().click();
  await wait('#evidence','Incoming comparison');
  await lookup('t02-s009-004-448-64','#detail','[905, 900, 949, 928)');
  assert.match(await read('#detail'),/t02-s009-004-448-64 · measured/);
  await lookup('b-s009-004-0-224@454+1','#detail','occlusion-risk');
  assert.match(await read('#detail'),/Inspect obscured area · s009-005/);
  await wait('#detail','Uncertain colour edge');
  await lookup('t02-s134-011-6697-0','#detail','[3510, 0, 3574, 64)');
  assert.match(await read('#detail'),/259.9065° CCW/);
  await lookup('s169-006','#detail','s168-008');
  assert.match(await read('#coverage'),/R2 · repeated exposure/);
  await lookup('s170-003','#detail','Possible divisions · obscured');
  assert.match(await read('#evidence'),/Orientation unspecified/);
  await lookup('s198-004','#detail','Faint near-vertical streaks');
  await lookup('b-s197-001-0-109@1150+1','#detail','Join next');
  await page.locator('#detail .runs a').filter({hasText:'Join next'}).first().click();
  await wait('#detail','b-s197-001-0-109@1150+2');
  assert.deepEqual(failures,[]);
  console.log('Offline 02/03 extensions passed. Close area, uncertainty, colour, occlusion, alternate extents, sectors and physical reference links checked.');
}
(async () => {
  const browser = await chromium.launch({executablePath:process.argv[3]});
  try { await check(browser); } finally { await browser.close(); }
})().catch(err=>{console.error(err); process.exitCode=1;});

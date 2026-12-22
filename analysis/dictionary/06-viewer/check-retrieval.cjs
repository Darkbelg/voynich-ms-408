'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {chromium} = require(process.argv[2]);
const {pathToFileURL} = require('node:url');
const path = require('node:path');
const url = pathToFileURL(path.resolve(__dirname,'index.html')).href;
const ref = JSON.parse(fs.readFileSync(path.resolve(__dirname,'browser-expected-all.jsonl'),'utf8'));
async function check(browser) {
  const page = await browser.newPage({viewport:{width:1380,height:940}});
  const failures = [];
  page.on('pageerror',e=>failures.push(e.message));
  page.on('requestfailed',r=>failures.push(r.url()));
  page.on('request',r=>{if (!r.url().startsWith('file:')) failures.push(r.url());});
  const read = () => page.textContent('#retrieval');
  const wait = async (value,timeout=5000) => {
    await page.waitForFunction(v=>document.querySelector('#retrieval').textContent.includes(v),value,{timeout})
      .catch(async e=>{throw Error(value+' missing. '+(await read()).slice(0,600)+' '+failures+' '+e.message);});
  };
  const lookup = async (id,expected) => {
    await page.fill('#search',id);
    assert.equal(await page.locator('.tile').count(),1,id);
    await page.click('.tile');
    await wait(expected);
  };
  await page.goto(url);
  await page.click('#examples a:first-of-type');
  await wait('closest partial');
  assert.match(await read(),/#1 · counterexample.*0.798931.*#3 · closest partial.*0.784368/);
  assert.equal(await page.locator('#retrieval .output article').count(),5);
  assert.equal(await page.locator('#retrieval .output article a[href*="notes.md"]').count(),10);
  assert.equal(await page.locator('#transformed .searchWindow').count(),1);
  await page.getByRole('button',{name:'180° · saved'}).click();
  await wait('#1 · control');
  assert.match(await read(),/0.713627.*unreviewed/);
  await page.click('#retrieval a.context[href*="t02-s192-001-512-512"]');
  await wait('Incoming comparisons');
  assert.match(await read(),/#1 · control/);
  await page.click('#retrieval .directions a.context[href*="extra=180"]');
  await wait('extra turn 180°');
  await page.click('#retrieval a[href*="58%2B2"]');
  await wait('extra turn 0°');
  await page.click('#examples a[href*="s055-001"]');
  await wait('#3 · unclear');
  assert.match(await read(),/5984/);
  await lookup('f001-1465-1932','Withheld');
  assert.equal(await page.locator('#retrieval article').count(),0);
  await lookup('t02-s002-007-0-0','white-margin');
  assert.match(await read(),/127 white/);
  await lookup('t02-s126-056-1760-192','Incoming comparisons · 9');
  assert.match(await read(),/d005-742-2495/);
  assert.match(await read(),/d005-840-2589/);
  await lookup('f002-1406-1641','Withheld');
  assert.match(await read(),/Overlapping evidence · 55/);
  await page.click('#examples a:first-of-type');
  await wait('#1 · counterexample');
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
  assert.deepEqual(failures,[]);
  console.log('Offline saved turns, alternative cuts, review notes, withheld, padding, shared targets, joins, live 90-degree ranking and reverse links passed. Largest absolute score delta',delta);
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.argv[3]});
  try { await check(browser); } finally { await browser.close(); }
})().catch(err=>{console.error(err);process.exitCode=1;});

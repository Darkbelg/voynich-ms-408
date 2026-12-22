'use strict';
// Exercise actual, released development examples from 02 and 03.
const assert = require('node:assert/strict');
const {chromium} = require(process.argv[2]);
const {pathToFileURL} = require('node:url');
const path = require('node:path');
const url = pathToFileURL(path.resolve(__dirname,'index.html')).href;
async function check(browser) {
  const page = await browser.newPage({viewport:{width:1380,height:940}});
  const failures = [];
  page.on('pageerror',e => failures.push(e.message));
  page.on('requestfailed',r => failures.push(r.url()));
  page.on('request',r => { if (!r.url().startsWith('file:')) failures.push(r.url()); });
  const read = sel => page.textContent(sel);
  const wait = async (selector,value) => {
    await page.waitForFunction(([s,v]) => document.querySelector(s)?.textContent.includes(v),
      [selector,value],{timeout:5000}).catch(async e=>{throw Error(value+' missing. '+(await read(selector)).slice(0,600)+' '+failures+' '+e.message);});
  };
  const lookup = async (id,expected) => {
    await page.fill('#search',id);
    assert.equal(await page.locator('.tile').count(),1,id);
    await page.click('.tile');
    await wait('#detail',expected);
  };
  await page.goto(url);
  await page.selectOption('#layer','closeCoverage');
  assert.match(await read('#coverage'),/unexamined/);
  assert.match(await read('#detail'),/unexamined/);
  await page.fill('#search','d006-1080-792');
  await page.click('.tile');
  await wait('#evidence','closeA · present / touch');
  assert.match(await read('#evidence'),/closeB · present \/ unclear/);
  assert.equal(await page.locator('#evidence a.context').count(),2);
  await page.click('a.context[href*="id=d006-950-784"]');
  await wait('#evidence','Incoming comparison');
  await page.click('a.context[href*="id=d006-1080-792"]');
  await wait('#evidence','Outgoing comparison');
  await page.selectOption('#layer','coverage');
  await lookup('b-s157-005-0-94@50+2','Shared mask IDs 2372');
  assert.match(await read('#detail'),/Gap 8 px/);
  assert.match(await read('#detail'),/2460, 3003, 2484, 3027/);
  assert.match(await read('#detail'),/57, 63\).*6 columns/);
  assert.match(await read('#detail'),/56, 64\).*8 columns/);
  assert.equal(await page.locator('#surface .glyphBox').count(),2);
  assert.equal(await page.locator('#transformed .glyphBox').count(),2);
  await page.click('#detail .runs a:first-child');
  await wait('#detail','Following gap 8 px');
  await page.getByRole('link',{name:'Join next'}).click();
  await wait('#detail','Gap 8 px');
  await page.getByRole('button',{name:'Fit source'}).click();
  await wait('#detail','Nearby runs');
  assert.equal(await read('#extent'),'[2460, 3003, 2484, 3027)');
  await lookup('b-s114-002-160-153@7054+2','Shared mask IDs 8804');
  assert.match(await read('#detail'),/Gap 0 px · seam/);
  assert.equal(await page.locator('#detail .profile').count(),2);
  await lookup('b-s002-008-54-101@37+1','parent offset 1163');
  assert.match(await read('#detail'),/Open guide/);
  assert.match(await page.evaluate(()=>document.querySelector('#transformed .glyphBox').getAttribute('points')),/^91,/);
  await lookup('t02-s124-009-13-0','665 / 79 / 31');
  assert.match(await read('#detail'),/view \[54, 0, 118, 64\)/);
  assert.equal(await page.evaluate(()=>document.querySelector('#transformed .glyphBox').getAttribute('x')),'54');
  await lookup('s030-001','No qualifying guide');
  assert.match(await read('#detail'),/gaps 3, 1, 18/);
  await lookup('b-s020-006-0-161@203+1','leaf crossing');
  await lookup('b-s158-022-spiral-0-88','Alternative spiral fit');
  assert.equal(await page.locator('#detail .profile').count(),1);
  assert.deepEqual(failures,[]);
  console.log('Offline close coverage, paired notes, control links, joins, seam, partial sector, trace offset, guide failure, illustration and spiral checks passed.');
}
(async () => {
  const browser = await chromium.launch({executablePath:process.argv[3]});
  try { await check(browser); } finally { await browser.close(); }
})().catch(err=>{console.error(err); process.exitCode=1;});

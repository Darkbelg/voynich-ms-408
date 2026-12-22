'use strict';
// File-only browser exercise. Supply installed playwright-core and Chrome
// as arguments. Synthetic data is injected into one isolated test page.
const assert = require('node:assert/strict');
const {pathToFileURL} = require('node:url');
const path = require('node:path');
const {chromium} = require(process.argv[2]);
const entry = pathToFileURL(path.resolve(__dirname,'index.html')).href;

function fixture() {
  const shape = 'data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300"><path d="M110 210h40v20" fill="none" stroke="#333" stroke-width="4"/></svg>');
  const scans = [901,902,903].map((scan,i) => ({
    scan,image_id:'mock'+scan,group:i===2?'other':'shared',split:'development',label:'Fixture '+scan,
    preview:shape,original:shape,width:300,height:300,
    panels:i===0 ? [{panel:'A',box:[0,0,180,300]},{panel:'B',box:[180,0,300,300]}] :
      [{panel:'C',box:[0,0,300,300]}],
    coverage:i?[]:['inspected','obscured','blank','unresolved'].map((state,j) =>
      ({state,box:[j*50,0,j*50+50,150],basis:'synthetic'}))
  }));
  function record(id,i,extra={}) {
    const {scan,group,image_id,panels} = scans[i];
    return {id,scan,image_id,panel:panels[0].panel,box:[100,200,160,240],context:[40,150,230,285],
      angles:[90,270],basis:'fixture axes',scale:'window',parents:[],alternatives:[],uncertainty:['rotation uncertain'],
      group,support:i===2?[]:['same'],...extra};
  }
  return {stage:'Synthetic test only',scans,
    occurrences:[record('different',2),record('repeat',1),record('left',0,{parents:['whole'],box:[100,200,142,240]}),
      record('whole',0,{alternatives:['left','right'],stored:{kind:'box',box:[100,200,160,240],ccw:90,
        width:40,height:60,path:'data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="40" height="60"><path d="M10 50V10h20" stroke="#333" stroke-width="4" fill="none"/></svg>')}}),
      record('right',0,{parents:['whole'],box:[142,200,160,240]}),record('far',0,{box:[201,202,214,220]})],
    comparisons:[{query_id:'whole',query_angle:90,id:'different',angle:270,status:'ambiguous'},
      {query_id:'whole',query_angle:90,id:'repeat',angle:90,status:'rejected',detail:'same exposure'}]};
}

async function check(browser) {
  const errors = [];
  async function page() {
    const p = await browser.newPage({viewport:{width:1360,height:940}});
    p.on('pageerror',e => errors.push(e.message));
    p.on('requestfailed',r => errors.push(r.url()));
    p.on('request',r => { if (!/^(file|data):/.test(r.url())) errors.push(r.url()); });
    return p;
  }
  if (process.argv[4] !== 'synthetic') {
  const real = await page();
  await real.goto(entry);
  assert.deepEqual(errors,[]);
  assert.equal(await real.locator('.tile').count(),213);
  assert.match(await real.textContent('#totals'),/244 areas.*2681 records/);
  assert.match(await real.textContent('#coverage'),/inspected100%/);
  assert.match(await real.textContent('#detail'),/No released passage/);
  assert.equal(await real.evaluate(() => dictionary.scans.filter(s => s.split==='reserve' &&
    (s.original && s.preview && s.overlay && s.coverage.length)).length),32);
  await real.selectOption('#split','reserve');
  assert.equal(await real.locator('.tile').count(),32);
  await real.selectOption('#state','blank');
  assert.equal(await real.locator('.tile').count(),0);
  await real.click('#reset');
  await real.fill('#search','1006076');
  await real.click('.tile');
  await real.waitForFunction(() => document.getElementById('heading').textContent === '1r');
  await real.setViewportSize({width:385,height:790});
  assert.equal(await real.evaluate(() => document.body.scrollWidth <= innerWidth),true);
  await real.setViewportSize({width:1360,height:940});
  async function visit(id) {
    await real.goto(entry+'#scan='+Number(id.slice(1,4))+'&id='+id);
    await ready(id);
  }
  async function ready(id) {
    await real.waitForFunction(k => document.querySelector('#transformed h3')?.textContent.includes(k),id,{timeout:3500});
    await real.evaluate(async () => {
      for (const image of document.querySelectorAll('svg image')) {
        const decoder = new Image();
        decoder.src = image.getAttribute('href');
        await decoder.decode();
        if (decoder.naturalWidth!==Number(image.getAttribute('width')) ||
            decoder.naturalHeight!==Number(image.getAttribute('height'))) throw Error('Wrong dimensions');
      }
    });
    assert.equal(await real.locator('#surface .target').count(),1);
    assert.equal(await real.locator('#transformed image').count(),1);
  }
  await visit('s123-036');
  assert.match(await real.textContent('#transformed'),/228–490/);
  const strip = await real.locator('#transformed svg').boundingBox();
  await real.mouse.move(strip.x+strip.width*485/964,strip.y+strip.height*97/234);
  await real.mouse.down(); await real.mouse.up();
  await real.waitForFunction(() => document.querySelector('#surface .pick[points]'),null,{timeout:3500});
  const extent = await real.textContent('#extent');
  assert.ok(/^\[1(199|200), 24(32|33),/.test(extent),extent);
  await visit('s124-009');
  await real.click('#transformed button');
  assert.equal(await real.evaluate(() => document.querySelector('#transformed svg').getBoundingClientRect().width),
    await real.evaluate(() => +document.querySelector('#transformed image').getAttribute('width')));
  await visit('s121-021');
  assert.match(await real.textContent('#transformed'),/Facing unknown/);
  assert.match(await real.textContent('#coverage'),/s121-021/);
  await visit('s122-016');
  await real.click('#evidence article:first-of-type summary');
  await real.click('#evidence details a[href*="id=s122-049"]');
  await ready('s122-049');
  assert.equal(await real.evaluate(() => document.getElementById('angle').value),'316');
  assert.match(await real.textContent('#evidence'),/179°/);
  await visit('s157-005');
  assert.equal(await real.locator('#evidence article:first-of-type a.repeat').count(),10);
  await real.click('a.repeat[href*="id=s160-007"]');
  await ready('s160-007');
  await real.click('a.repeat[href*="id=s157-005"]');
  await ready('s157-005');
  await visit('s158-022');
  await real.getByRole('button',{name:'Show spiral'}).click();
  await real.waitForFunction(() => document.querySelector('#transformed h3').textContent.includes('Spiral'));
  await ready('s158-022');
  assert.deepEqual(errors,[]);
  await real.close();
  console.log('Offline development layout, file decoding, sector click, alternative turns, repeats and spiral passed.');
  return;
  }

  const p = await page();
  await p.addInitScript(test => {
    Object.defineProperty(window,'dictionary',{get:()=>test,set:()=>{}});
  },fixture());
  await p.goto(entry+'#scan=901');
  const text = sel => p.textContent(sel);
  const wait = str => p.waitForFunction(t => document.getElementById('evidence').textContent.includes(t),str,{timeout:3000});
  assert.match(await text('#coverage'),/unexamined66.67%/);
  for (const state of ['inspected','unresolved','blank','obscured']) {
    await p.selectOption('#state',state);
    assert.equal(await p.locator('.tile').count(),1);
  }
  await p.click('#reset');
  await p.selectOption('#panel','B');
  await p.waitForFunction(() => document.getElementById('extent').textContent === '[180, 0, 300, 300)');
  assert.equal(await p.locator('#evidence article').count(),1);
  await p.click('#selection a');
  await p.fill('#search','whole');
  await p.click('.tile');
  await wait('Comparisons for whole');
  assert.match(await text('#evidence'),/Alternative · left/);
  assert.match(await text('#evidence'),/ambiguous/);
  assert.match(await text('#evidence'),/rejected.*Shared ink/);
  assert.equal(await p.locator('#evidence .context image').count(),2);
  assert.equal(await p.evaluate(() => document.getElementById('angle').value),'90');
  // Independently calculated 90° turn for the 190 × 135 context. Drag
  // [56,81,65,93) in display coordinates, expecting [137,206,149,215).
  const b = await p.locator('#surface svg').boundingBox();
  const scale = Math.min(b.width/(135+.09*190), b.height/(190*1.09));
  const move = (u,v) => p.mouse.move(b.x+b.width/2+(u-67.5)*scale,b.y+b.height/2+(v-95)*scale);
  await move(56,81); await p.mouse.down(); await move(65,93); await p.mouse.up();
  await p.waitForFunction(() => document.querySelector('#surface .pick[points]'),null,{timeout:3000});
  const extent = await text('#extent');
  const xy = extent.slice(1,-1).split(', ').map(Number);
  assert.ok([137,206,149,215].every((n,i) => Math.abs(xy[i]-n)<.6),extent);
  await p.waitForFunction(() => document.getElementById('surface').querySelector('svg').viewBox.baseVal.width < 50);
  await p.click('#frame');
  await p.click('#zero');
  assert.equal(await text('#extent'),extent);
  await p.click('#evidence a.context[href*="id=different"]');
  await wait('Incoming comparison');
  assert.equal(await p.evaluate(() => document.getElementById('angle').value),'270');
  await p.goBack();
  await wait('Comparisons for whole');
  assert.equal(await text('#extent'),extent);
  await p.goto(entry+'#scan=903&id=different&turn=270');
  await wait('Incoming comparison');
  await p.click('#evidence a.context[href*="id=whole"]');
  await wait('Comparisons for whole');
  assert.equal(await p.evaluate(() => document.getElementById('angle').value),'90');
  assert.deepEqual(errors,[]);
  console.log('Offline metadata, filtering, mobile width, synthetic selection, competing divisions, duplicate, reverse and history checks passed.');
}
(async () => {
  const browser = await chromium.launch({executablePath:process.argv[3]});
  try { await check(browser); } finally { await browser.close(); }
})().catch(err => { console.error(err); process.exitCode = 1; });

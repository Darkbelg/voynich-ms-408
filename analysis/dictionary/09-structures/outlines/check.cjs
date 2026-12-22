const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const {chromium}=require(process.argv[2]);
const root=path.resolve(__dirname,'..');
const url=require('node:url').pathToFileURL(path.resolve(root,'index.html')).href;
(async()=>{
 const browser=await chromium.launch({executablePath:process.argv[3]});
 try{
  const p=await browser.newPage({viewport:{width:1250,height:910}});
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
  p.setDefaultTimeout(7500);
  await p.goto(url+'#profiles/---K--/0/0');
  await p.waitForSelector('#profiles article');
  const results=await p.evaluate(()=>{
   const files=new Set(),scans=new Set();
   let double=0;
   for(const [i,t] of outlineRows.entries()){
    const [n,k,j,a,r,v,b,w]=t;
    if(outlineByBox.get(n+'/'+k)!==t||!getBox(n,k)||30*(j-1)+a!==i+1)throw Error('Missing target '+t);
    if([37,83,127,145,178,195].some(l=>n>=l&&n<l+6)||turnLookup.has(n+'/'+k))throw Error('Ineligible scan or exposure '+t);
    for(const z of [r,b].filter(Boolean)){
     files.add('outlines/readings/'+z+'.md');files.add('outlines/readings/'+z+'.txt');
    }
    for(const code of [v,w].filter(Boolean))if(profileWords(code).split(' · ').filter(Boolean).length!==4)throw Error('Unparsed '+code);
    if(w)double++;
    scans.add(n);files.add('outlines/sheets/'+j+'.jpg');
   }
   return [outlineByBox.size,scans.size,double,[...files],outlineRows.filter(t=>t[5][0]==='O'&&t[5][3]==='K').length];
  });
  assert.deepEqual(results.slice(0,3),[21102,167,2100]);
  for(const file of results[3])assert.ok(fs.existsSync(path.resolve(root,file)),file);
  await p.selectOption('#trait0','O');
  await p.waitForFunction(()=>location.hash==='#profiles/O--K--/0/0');
  assert.ok((await p.textContent('#main')).includes(results[4].toLocaleString('en')));
  await p.selectOption('#trait4','c');await p.waitForSelector('#profiles .note');
  await p.click('#profiles article:first-child a:first-child');
  await p.waitForSelector('#info a[href^="outlines/sheets/"]');
  assert.equal(await p.locator('#info a[href^="outlines/readings/"]').count(),2);
  await p.click('#info a[href^="#profiles/"]');
  await p.waitForSelector('#profiles article');
  await p.goto(url+'#inventory/69/profiles');await p.waitForSelector('#windows a');
  await p.goto(url+'#map/69/G15.1');await p.waitForSelector('#info a[href="outlines/sheets/141.jpg"]');
  assert.equal(await p.locator('#boxes .gapMarker').count(),2);
  await p.locator('#boxes .gapMarker').first().click();
  await p.waitForSelector('#focus a[href^="outlines/contact/p"]');
  const extra=await p.evaluate(()=>{
   for(const [i,[n,a,b,j,x,u]]of gapsRead.entries()){
    if(!getBox(n,a)||!getBox(n,b)||u<=x||sites[gapEntry][i].scan!==n)throw Error('Crossing '+j)
   }
   for(const [i,v]of splitViews.entries()){
    const s=sites['outlines-return'][i];
    if(+v.site!==i+1||s.scan!==+v.scan||s.b[0]!==v.x-85||s.b[1]!==v.y-24)throw Error('Hidden shaft '+v.site)
   }
   for(const [n,a,b,g,...codes]of edgeScores){
    if(!getBox(n,a)||!getBox(n,b)||codes.length!==4||codes.some(c=>c.length!==5||[...c].some(v=>!edgeNames[v])))throw Error('Forecast '+a)
   }
   return [gapsRead.length,gapsRead.filter(v=>v[7]==='YY').length,splitViews.length,predictionByBox.size,sites['outlines-bars'].length,Object.keys(entries).filter(k=>!k.startsWith('recuts-')&&!k.startsWith('middles-')).length];
  });
  assert.deepEqual(extra,[79,23,274,2572,12,134]);
  await p.goto(url+'#return/82');await p.waitForSelector('#halves');
  await p.click('a[href="#entry/outlines-return/81"]');
  await p.waitForSelector('#focus a[href="#return/82"]');
  await p.goto(url+'#map/152/G7.1');await p.waitForSelector('#forecasts details');
  await p.locator('#forecasts summary').nth(2).click();
  assert.ok((await p.locator('#forecasts details').nth(2).innerText()).includes('Facing edge → Angle on a descent · Hit'));
  await p.setViewportSize({width:390,height:844});
  await p.goto(url+'#profiles/------/69/0');await p.waitForSelector('#profileScan');
  await p.selectOption('#trait5','O');await p.waitForFunction(()=>location.hash==='#profiles/-----O/69/0');
  assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  await p.goto(url+'#return/79');await p.waitForSelector('#halves');
  assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  assert.deepEqual(errors,[]);
  console.log('Passed 79 gap records, 23 crossing markers, 274 concealed comparisons, 1286 forecasts and 12 row selections.');
  console.log('Passed 21102 profile addresses, 2100 second readings, 167 scans, sheets and records, disagreement and neighbour filters, map links and mobile display offline.');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

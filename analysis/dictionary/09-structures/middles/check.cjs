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
  await p.goto(url+'#middles/*******/0/0');await p.waitForSelector('#mfMode');
  const data=await p.evaluate(()=>{
   const files=new Set(),flat=Object.values(sites).flat(),newSites=flat.filter(s=>s.middle);
   for(const [j,g]of interiors.entries()){
    const b=getBox(g.n,g.k),a=ledger[g.n][maps[g.n].indexOf(b)];
    if(g.id!==j+1||!b||g.state!==a[0]||a[3]||interiorByBox.get(g.n+'/'+g.k)!==g)throw Error('Missing opening '+j);
    files.add('middles/sheets/'+(1+Math.floor(j/24))+'.jpg');
    for(const v of [g.reader,g.checker])if(v)files.add('middles/votes/'+v+'.md');
    if(g.group&&(!interiorGroups.get(g.group).includes(g)||g.group!==intMask(g)))throw Error(g.group);
   }
   for(const [k,ss]of Object.entries(sites))for(const [i,s]of ss.entries()){
     if(!s.middle)continue;
     const r=interiors[s.middle-1];
     if(!r||s.scan!==r.n||r.state!=='close'||!ss[s.target]||ss[s.target].middle)throw Error(k+'/'+i);
     files.add(s.src);files.add(s.source);
   }
   const open=new Set();
   for(const e of echoes)if(e.scans>1)for(const k of [e.left,e.right])if(ledger[e.scan][maps[e.scan].indexOf(getBox(e.scan,k))][0]==='open')open.add(e.scan+'/'+k);
   return [[interiors.length,interiorByBox.size,interiors.filter(r=>r.w).length,flat.filter(s=>!s.middle&&!s.source.startsWith('middles/')).length,pages.length], [...files],newSites.length,open.size];
  });
  assert.deepEqual(data[0],[27542,27542,2304,4748,213]);
  for(const file of data[1])assert.ok(fs.existsSync(path.resolve(root,file)),file);
  assert.equal(data[2],2);
  assert.deepEqual(await p.evaluate(()=>{
   const seen=new Set();
   for(const t of interiorTrials){
    for(const k of ['base','A','B']){
     const o=t[k],r=interiors[o.id-1];
     if(!r||trialLookup.get(+o.id)!==t.i||intMask(r)!==o.features||seen.has(r.id))throw Error(t.i+k);
     seen.add(r.id);
    }
    if(t[t.same].features!==t.base.features)throw Error('choice '+t.i);
   }
   for(const n of expandedTrial)if(sites['middles-t'+n].length!==3)throw Error(n);
   return [seen.size,Object.keys(entries).length,interiorGroups.size];
  }),[480,150,1044]);
  await p.goto(url+'#compareInk/7');await p.click('#showVotes');
  await p.waitForSelector('a[href="#entry/middles-t7/0"]');
  assert.equal(await p.locator('.trialNotes img').count(),3);
  await p.click('a[href="#entry/middles-t7/0"]');
  await p.waitForSelector('#focus a[href="#compareInk/7"]');
  await p.goto(url+'#entry/outlines-return/275');await p.waitForSelector('#focus a[href="#middle/14615"]');
  await p.selectOption('#roles','reviewed');
  await p.click('#focus a[href="#middle/14615"]');await p.waitForSelector('a[href="middles/passages/7.png"]');
  await p.goto(url+'#middle/3094');await p.waitForSelector('a[href="middles/passages/1.png"]');
  assert.match(await p.textContent('main'),/Forecast/);
  await p.goto(url+'#middles/*******/0/0');await p.waitForSelector('#mfMode');
  await p.selectOption('#mfMode','ring');await p.waitForURL(/\/ring$/);
  await p.locator('#middleList a').first().click();await p.waitForSelector('a[href^="middles/sheets/"]');
  await p.locator('a[href^="#map/"]').first().click();await p.waitForSelector('#info a[href^="#middle/"]');
  await p.goto(url+'#middles/*******/0/0/diff');await p.waitForSelector('#middleList .note');
  await p.selectOption('#mf3','P');await p.waitForURL(/P\*\*\*/);
  await p.goto(url+'#middles/*******/0/0/leads');
  await p.locator('#middleList a').first().click();
  await p.waitForSelector('section a[href^="#entry/"]');
  await p.setViewportSize({width:390,height:790});
  await p.goto(url+'#middle/27542');
  await p.waitForSelector('a[href="middles/sheets/1148.jpg"]');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.deepEqual(errors,[]);
  console.log(data[0],data[1].length,'files',data.slice(2));
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});


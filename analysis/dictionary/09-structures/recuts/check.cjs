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
  await p.goto(url+'#cuts/0/all/0');await p.waitForSelector('#cutScan');
  const data=await p.evaluate(()=>{
   const files=new Set();
   for(const [j,g]of recuts.entries()){
    if(g.id!==j+1||!getBox(g.scan,g.box)||cutByBox.get(g.scan+'/'+g.box)!==g||!g.pro.area.length)throw Error('Missing opening '+j);
    files.add('recuts/ink/'+g.id+'.jpg');
    files.add('recuts/sheets/'+g.sheet+'.jpg');
    for(const a of [g.reader,g.check])if(a)files.add('recuts/votes/'+a+'.md');
   }
   for(const m of Object.values(cutMatches)){
    for(const [n,k]of [[m.whole,m.left],[m.whole,m.right],[m.parts,m.first],[m.parts,m.last]]){
     if(!getBox(+n,k)||!cutBack.get(n+'/'+k).includes(m.id))throw Error('Missing comparison '+m.id);
    }
   }
   for(const r of shaftCases){
    for(const k of [r.first,r.second])if(shaftAt.get(r.scan+'/'+k)!==r.id||!getBox(+r.scan,k))throw Error('Missing forecast '+r.id);
    for(const side of ['left','right'])files.add('recuts/angle/'+side+'/'+Math.ceil(+r[side]/20)+'.jpg');
   }
   for(const k of Object.keys(entries).filter(k=>k.startsWith('recuts-')))for(const s of sites[k])files.add(s.src);
   return [[recuts.length,cutByBox.size,Object.keys(cutMatches).length,Object.keys(cutGrades).length,Object.keys(cutSame).length,shaftCases.length,shaftAt.size,Object.keys(entries).length,Object.values(sites).flat().length,pages.length], [...files]];
  });
  assert.deepEqual(data[0],[4320,4320,933,96,40,480,960,150,4786,213]);
  for(const file of data[1])assert.ok(fs.existsSync(path.resolve(root,file)),file);

  await p.selectOption('#cutFilter','fixed');
  await p.waitForSelector('a[href="#recut/1566"]');
  assert.equal(await p.locator('.cutgrid a').count(),10);
  await p.click('a[href="#recut/1566"]');await p.waitForSelector('#cutPanels');
  assert.equal(await p.locator('#cutPanels section').count(),3);
  await p.uncheck('#cutToggle');assert.ok(!await p.locator('.cutmarks').first().isVisible());
  await p.click('a[href="#map/124/G54.23"]');await p.waitForSelector('#cutOverlay polygon');
  assert.ok(await p.locator('#cutOverlay polyline').count());
  await p.uncheck('#show');assert.ok(!await p.locator('#cutOverlay polygon').isVisible());
  await p.goto(url+'#map/98/G24.8');await p.waitForSelector('#info');
  assert.match(await p.textContent('#info'),/Excluded from writing/);
  await p.goto(url+'#recut/3874');await p.waitForSelector('#cutToggle');
  assert.match(await p.textContent('main'),/Trial 14/);
  await p.click('a[href="#entry/recuts-carry/0"]');await p.waitForSelector('#focus');
  await p.click('a[href="#shafts/1"]');await p.waitForSelector('#reveal');
  await p.click('#reveal button:first-child');await p.waitForSelector('#answer a');
  assert.match(await p.textContent('#answer'),/Joined tall pair/);
  await p.goto(url+'#recut/1861');await p.waitForSelector('#cutToggle');
  assert.match(await p.textContent('main'),/Same-choice trial 17/);
  await p.goto(url+'#map/158/G4.26');await p.waitForSelector('#info');
  assert.match(await p.textContent('#info'),/Retired/);
  await p.setViewportSize({width:390,height:840});
  for(const [route,el]of [['cuts/0/same/0','#cutScan'],['recut/116','#cutPanels'],['shafts/349','#reveal'],['chain','#five']]){
   await p.goto(url+'#'+route);await p.waitForSelector(el);
   assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),route);
  }
  assert.deepEqual(errors,[]);
  console.log('Offline views passed',data[0],data[1].length,'local resources');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

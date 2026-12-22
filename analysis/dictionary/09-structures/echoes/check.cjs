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
  await p.goto(url+'#echoes/------/0/repeat/0');await p.waitForSelector('#echoList');
  const data=await p.evaluate(()=>{
   const files=new Set(),open=new Set(),cross=new Set();
   for(const [j,g]of echoes.entries()){
    if(g.id!==j+1||!echoGroups.get(g.code).includes(g))throw Error('Missing combination '+j);
    const a=getBox(g.scan,g.left),b=getBox(g.scan,g.right);
    if(!a||!b||a.zone!==b.zone||b.uv[0]-a.uv[2]!==g.gap)throw Error('Mismatch '+j);
    files.add('../08-concordance/'+pages[g.scan-1].regions.find(z=>z.id===a.zone).view);
    for(const k of [g.left,g.right]){
     const id=g.scan+'/'+k;
     if(!echoByBox.get(id).includes(g)||!outlineByBox.get(id))throw Error('Missing profile '+id);
     const state=ledger[g.scan][maps[g.scan].indexOf(getBox(g.scan,k))];
     if(state[3])throw Error('Duplicate '+id);
     if(g.scans>1){
      cross.add(id);
      if(state[0]==='open')open.add(id);
     }
    }
   }
   for(const t of echoTests)files.add('echoes/sheets/'+Math.ceil(t.trial/10)+'.png');
   return [[echoes.length,echoGroups.size,echoes.filter(e=>e.scans>=2).length,cross.size,open.size,echoTests.length],[...files]];
  });
  assert.deepEqual(data[0],[9693,3687,7325,10572,9693,80]);
  for(const file of data[1])assert.ok(fs.existsSync(path.resolve(root,file)),file);
  await p.selectOption('#ef0','B');await p.waitForURL(/echoes\/B-----/);
  await p.selectOption('#efmode','open');await p.waitForURL(/open\/0$/);
  await p.goto(url+'#echo/2622');await p.waitForSelector('#echoFrames');
  assert.match(await p.textContent('main'),/107 occurrences/);
  await p.uncheck('#echoFrames');assert.equal(await p.locator('.box').first().isVisible(),false);
  await p.check('#echoFrames');await p.locator('article .box').first().click();await p.waitForSelector('#info');
  assert.ok(await p.locator('#info a[href="#echo/2622"]').count());
  await p.setViewportSize({width:390,height:840});
  for(const i of [2,80]){
   await p.goto(url+'#echoTest/'+i);await p.waitForSelector('#echoReveal');
   await p.click('#echoReveal button:first-child');
   assert.equal(await p.locator('#echoReveal article').count(),3);
   assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  }
  await p.goto(url+'#echoes/------/0/repeat/0');await p.waitForSelector('#echoList');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.deepEqual(errors,[]);
  console.log('Offline neighbour pairs, page links and masked continuations passed',data[0],data[1].length,'local files');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

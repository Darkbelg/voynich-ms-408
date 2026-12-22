const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const {chromium}=require(process.argv[2]);
const root=path.resolve(__dirname,'../..');
const url=require('node:url').pathToFileURL(path.resolve(root,'index.html')).href;
(async()=>{
 const browser=await chromium.launch({executablePath:process.argv[3]});
 try{
  const p=await browser.newPage({viewport:{width:1250,height:910}}),errors=[];
  p.setDefaultTimeout(7500);
  p.on('pageerror',e=>errors.push(e.message));
  p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
  await p.goto(url+'#angles');await p.waitForSelector('#quiz');
  for(let j=0;j<6;j++){
   await p.click('#quiz button[data-side="0"]');
   assert.equal(await p.locator('#quiz a').count(),2);
   assert.equal(await p.locator('#quiz strong').getByText('Angle',{exact:true}).count(),1);
   const v=await p.evaluate(()=>Array.from(document.querySelectorAll('#quiz a'),a=>lightGaps[+a.hash.split('/')[1]-1]));
   assert.equal(v[0].row,v[1].row);assert.equal(v[0].scan,v[1].scan);
   assert.equal(v.map(z=>z.right_shared).sort().join(''),'AO');assert.equal(v.map(z=>z.left_shared).sort().join(''),'FR');
   if(j<5)await p.click('#advance');
  }
  await p.click('#there0 a');await p.waitForSelector('#gapSides');
  const data=await p.evaluate(()=>{
   const files=new Set();
   for(const [j,g]of lightGaps.entries()){
    const s=sites['outlines-light-facing'][j];
    if(!s||s.scan!==+g.scan||s.b[0]!==g.x-96||s.b[2]!==+g.u+96)throw Error('Missing opening '+j);
    for(const k of (g.spans+' '+g.left_edge+' '+g.right_edge).split(' ').filter(Boolean)){
     if(!getBox(+g.scan,k)||!lightByBox.get(g.scan+'/'+k).includes(g.site))throw Error('Lost box '+k)
    }
    for(const side of ['left','right'])files.add('outlines/light/'+side+Math.ceil(+g[side]/42)+'.png');
    files.add('outlines/light/'+g.locator+'.md');
   }
   for(const k of ['outlines-light-facing','outlines-pool-oval','outlines-pool-carry'])for(const s of sites[k])files.add(s.src);
   return [lightGaps.length,sites['outlines-pool-oval'].length,sites['outlines-pool-carry'].length,Object.keys(entries).filter(k=>!k.startsWith('recuts-')&&!k.startsWith('middles-')).length,[...files]];
  });
  assert.deepEqual(data.slice(0,4),[537,6,19,134]);
  for(const file of data[4])assert.ok(fs.existsSync(path.resolve(root,file)),file);
  await p.goto(url+'#light/515');await p.waitForSelector('a[href="#map/202/S4"]');
  await p.click('a[href="#map/202/S4"]');await p.waitForSelector('#info a[href="#light/515"]');
  await p.goto(url+'#pool');await p.waitForSelector('#wheelPool');
  assert.equal(await p.locator('#wheelPool article').count(),8);
  await p.uncheck('#out');assert.equal(await p.locator('#wheelPool .outline').first().isVisible(),false);
  await p.locator('#wheelPool article').nth(5).locator('a').first().click();
  await p.waitForSelector('#focus a[href="#pool"]');
  await p.setViewportSize({width:390,height:844});
  for(const route of ['pool','angles','light/504']){
   await p.goto(url+'#'+route);await p.waitForSelector(route==='pool'?'#wheelPool':route==='angles'?'#quiz':'#gapSides');
   assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  }
  assert.deepEqual(errors,[]);
  console.log('Passed all 537 manual gap locations and linked map edges, six demonstrations, 25 wheel and pool selections, outline toggle, offline requests and phone width.');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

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
  await p.goto(url+'#poolRows/45');
  await p.waitForSelector('a[href="#middle/15857"]');
  await p.click('a[href="#entry/middles-crossing/0"]');
  await p.waitForSelector('#focus a[href="#poolRows/45"]');
  const data=await p.evaluate(()=>{
   const paths=new Set(),open=new Set();
   for(const [id,[s,i,a,b]]of Object.entries(lateEdges)){
    const row=interiors[id-1];
    if(!row.profile||outlineByBox.has(row.n+'/'+row.k)||interiorForecast[id]||trialLookup.get(+id))throw Error('Leak '+id);
    paths.add('middles/outer/sheets/'+s+'.png');
    paths.add('middles/outer/votes/'+a+'.md');
    if(b)paths.add('middles/outer/votes/'+b+'.md');
   }
   for(let j=0;j<21;j++){
    const n=j+32;
    wheelCompare(n);
    const id=poolRows[j],r=interiors[id-1];
    if(!document.querySelector('main a[href="#middle/'+id+'"]')||![133,134,153].includes(r.n))throw Error(n);
    for(const suf of ['.png','-page.jpg','-local.png'])paths.add('middles/passages/'+n+suf);
   }
   for(const s of sites['middles-crossing'])paths.add(s.src);
   for(const e of echoes)if(e.scans>1){
    if(e.open1)open.add(e.scan+'/'+e.left);
    if(e.open2)open.add(e.scan+'/'+e.right);
   }
   return [[Object.keys(lateEdges).length,interiorGroups.size,interiors.filter(r=>r.lead).length,interiors.filter(r=>r.group).length,open.size,Object.keys(entries).length,Object.values(sites).flat().length],[...paths]];
  });
  assert.deepEqual(data[0],[6454,1044,9797,19129,9693,150,4786]);
  for(const file of data[1])assert.ok(fs.existsSync(path.resolve(root,file)),file);
  await p.goto(url+'#poolRows/36');await p.click('a[href="#middle/11708"]');
  await p.waitForSelector('a[href^="middles/outer/sheets/"]');
  await p.goto(url+'#middles/*******'+'/0/0/extra');await p.waitForSelector('#mfMode');
  assert.match(await p.textContent('main'),/6,454 views/);
  await p.selectOption('#mfMode','conflict');
  await p.waitForURL(/conflict$/);
  await p.setViewportSize({width:390,height:790});
  await p.goto(url+'#poolRows/47');await p.waitForSelector('a[href="#middle/15871"]');
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.deepEqual(errors,[]);
  console.log(data[0],data[1].length,'late files');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

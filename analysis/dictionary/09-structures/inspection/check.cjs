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
  await p.goto(url+'#entry/trials-early-legs/38');
  await p.waitForSelector('#focus aside');
  assert.match(await p.textContent('#focus aside'),/Closure unresolved/);
  const links=await p.evaluate(()=>{
   const seen=new Set(),files=new Set();
   for(const [id,ss] of Object.entries(sites))for(const s of ss){
    if(!s.inspection)continue;
    if(!ss[s.target]||ss[s.target].inspection||seen.has(s.inspection))throw Error('Target '+id);
    seen.add(s.inspection);files.add(s.src);files.add(s.source);
   }
   for(const [id,rs] of Object.entries(suggestions))for(const [n,k,j]of rs){
    if(!sites[id][j]||sites[id][j].inspection||!getBox(n,k))throw Error('Unexpected referral');
   }
   return {count:seen.size,files:[...files],unassigned:Object.values(ledger).flat().filter(r=>r[0]==='open').length};
  });
  assert.equal(links.count,384);
  for(const file of links.files)assert.ok(fs.existsSync(path.resolve(root,file)),file);
  await p.selectOption('#roles','full');assert.equal(await p.locator('#matches a').count(),21);
  await p.selectOption('#roles','partial');assert.equal(await p.locator('#matches a').count(),47);
  await p.click('#focus aside a[href="#entry/trials-early-legs/4"]');
  await p.waitForSelector('[href="#map/28/site/trials-early-legs/4"]');
  await p.setViewportSize({width:390,height:844});
  await p.goto(url+'#entry/trials-early-legs/43');await p.waitForSelector('#focus aside');
  assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  assert.deepEqual(errors,[]);
  console.log(links.count,'paired comparisons, original targets, local files, status filters and mobile view passed.',links.unassigned,'unassigned.');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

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
  await p.goto(url+'#middles/*******/0/0/revised');await p.waitForSelector('#mfMode');
  assert.match(await p.textContent('main'),/21 views/);
  const links=await p.evaluate(()=>{
   for(const c of Object.values(interiorReview)){
    const r=interiors[c.id-1];
    if(!r||!interiorNote(r.n,r.k).includes(c.evidence)||!interiorTile(r).includes(c.evidence))throw Error(c.id);
    if(c.link.startsWith('#entry/')){
     const [,k,i]=c.link.split('/');
     if(sites[k][i].scan!==r.n)throw Error(c.id);
    }
   }
   return Object.values(interiorReview).filter(c=>!c.link.startsWith('#')).map(c=>c.link);
  });
  for(const file of links)assert.ok(fs.existsSync(path.resolve(root,file)),file);
  await p.goto(url+'#map/153/G12.5');await p.waitForSelector('#info a[href="#poolRows/41"]');
  assert.match(await p.textContent('#info'),/False match/);
  await p.click('#info a[href="#middle/15683"]');
  await p.waitForSelector('a[href="middles/sheets/654.jpg"]');
  assert.doesNotMatch(await p.textContent('main'),/Compare other scans/);
  await p.goto(url+'#middle/11693');await p.click('a[href="#entry/outlines-pool-oval/5"]');
  await p.waitForSelector('#focus');
  assert.deepEqual(errors,[]);
  console.log('21 reviews, alternatives and false match verified offline');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

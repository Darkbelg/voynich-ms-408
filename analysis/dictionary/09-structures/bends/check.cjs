const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const {chromium}=require(process.argv[2]);
const root=path.resolve(__dirname,'..');
const url=require('node:url').pathToFileURL(path.resolve(root,'index.html')).href;
(async()=>{
 const browser=await chromium.launch({executablePath:process.argv[3]});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844}});
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
  p.setDefaultTimeout(7500);
  await p.goto(url+'#entry/loss-hidden-mask/0');
  await p.waitForSelector('#bends');
  const files=await p.evaluate(()=>{
   const proof=sites['loss-hidden-mask'],files=new Set();
   if(proof.length!==125||bends.length!==125)throw Error('Incorrect count');
   bends.forEach((t,i)=>{
    const s=proof[i];
    if(+t.x!==s.b[0]+140||+t.y!==s.b[1]+88||+t.scan!==s.scan)throw Error('Wrong location '+i);
    for(const j of 'ab')files.add('bends/'+j+Math.ceil(t[j]/32)+'.png');
   });
   return [...files];
  });
  assert.equal(files.length,8);
  for(const file of files)assert.ok(fs.existsSync(path.resolve(root,file)),file);
  assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  await p.click('#bends a[href="#entry/turns-arc/1"]');
  await p.waitForSelector('#focus a[href="#map/124/site/turns-arc/1"]');
  await p.goto(url+'#bends');
  await p.waitForSelector('#uncover');
  assert.equal(await p.locator('.cover:visible').count(),4);
  await p.click('#uncover');
  assert.equal(await p.locator('#answer a.card:visible').count(),4);
  assert.equal(await p.locator('.cover:visible').count(),0);
  await p.click('#answer a[href="#entry/loss-hidden-mask/9"]');
  await p.waitForSelector('#bends');
  assert.match(await p.textContent('#bends'),/Sweeping tail head/);
  assert.deepEqual(errors,[]);
  console.log('125 matched locations, eight scoring sheets, links and mobile display passed offline.');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

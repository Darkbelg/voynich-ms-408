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
  await p.goto(url+'#turned/368');
  await p.waitForSelector('#subset');
  const results=await p.evaluate(()=>{
   const files=new Set(),proof=sites['turns-arc'];
   for(const [i,t] of turned.entries()){
    if(+t.id!==i+1||!getBox(+t.scan,t.box)||!getBox(+t.comparison,t.other)||turnLookup.get(t.scan+'/'+t.box)!==t||!turnBack.get(t.comparison+'/'+t.other).includes(t))throw Error('Missing comparison '+t.id);
    files.add('turns/s'+Math.ceil((i+1)/10)+'.jpg');
    if(t.item)files.add('turns/p'+Math.ceil(t.item/10)+'.png');
   }
   for(const s of proof)files.add(s.src);
   return [turned.length,proof.length,[...files],turned.filter(t=>t.second).length];
  });
  assert.equal(results[0],1646);assert.equal(results[1],17);assert.equal(results[3],160);
  for(const file of results[2])assert.ok(fs.existsSync(path.resolve(root,file)),file);
  await p.click('a[href="#map/124/G13.23"]');
  await p.click('#info a[href="#turned/368"]');
  await p.selectOption('#subset','agreed');
  await p.waitForFunction(()=>location.hash.endsWith('/agreed')&&document.querySelector('#which').length===66);
  await p.goto(url+'#turned/1157');
  await p.waitForSelector('a[href="#map/170/M3"]');
  assert.match(await p.textContent('#main'),/Possible repeated exposure/);
  await p.goto(url+'#map/121/G33.1');await p.waitForSelector('#boxes .flagged.selected');
  await p.goto(url+'#inventory/124/read');await p.waitForSelector('#windows');
  assert.match(await p.textContent('#main'),/Turned ink reviewed · 202/);
  await p.goto(url+'#map/205/G3.3');
  await p.click('#info a[href="#turned/366"]');
  await p.click('a[href="#entry/turns-arc/1"]');
  await p.waitForSelector('#matches a');
  assert.equal(await p.locator('#matches a').count(),17);
  await p.setViewportSize({width:390,height:844});
  await p.goto(url+'#turned/183');await p.waitForSelector('#which');
  assert.match(await p.textContent('#main'),/Possible repeated exposure/);
  assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
  assert.deepEqual(errors,[]);
  console.log('Passed 1646 two-way links, 160 second readings, 66 retained comparisons, 17 arc selections, inspection files, map cautions, filters and mobile view offline.');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

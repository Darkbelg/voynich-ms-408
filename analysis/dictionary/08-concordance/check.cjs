'use strict';
// File-only check. Pass a local playwright-core module path and a Chrome executable.
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
const {chromium}=require(process.argv[2]);
const url=pathToFileURL(path.resolve(__dirname,'index.html')).href;
async function check(browser){
 const page=await browser.newPage({viewport:{width:1250,height:850}});
 const errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 page.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
 page.on('requestfailed',r=>{if(!r.failure()?.errorText.includes('ABORTED'))errors.push(r.url())});
 page.setDefaultTimeout(15000);
 await page.goto(url);
 const stats=await page.evaluate(()=>{
   const files=new Set(),add=f=>{if(f)files.add(f.split('#')[0])};
   if(ids.size!==all.length)throw Error('Nonunique record ID');
   for(const [name,keys] of trails)for(const id of keys.split(' '))if(!ids.get(id))throw Error(name+' '+id);
   for(const p of pages){
     for(const f of [p.frame,p.map,p.file,'guides/'+p.n+'.js'])add(f);
     for(const z of p.regions){add(z.view);add(z.arc);add(z.full)}
     for(const r of records[p.n]){add(r.src);add(r.source);add(r.review)}
     const ts=tiles[p.n],levels=[...new Set(ts.map(t=>t[1]))].sort((a,b)=>a-b);
     let bottom=0;
     for(const y of levels){
       if(y>bottom)throw Error('Tile vertical gap '+p.n);
       let right=0;
       for(const [x,top,u,v] of ts.filter(t=>t[1]===y)){
         if(x>right||u>p.w||v>p.h)throw Error('Tile horizontal gap or outside '+p.n);
         right=u;bottom=v;
       }
       if(right!==p.w)throw Error('Missing right edge '+p.n);
     }
     if(bottom!==p.h)throw Error('Missing bottom '+p.n);
   }
   return {files:[...files],scans:pages.length,records:ids.size,groups:families.size};
 });
 for(const f of stats.files)assert.ok(fs.existsSync(path.resolve(__dirname,f)),f);
 console.log('Local files',stats.files.length,'scans',stats.scans,'records',stats.records,'groups',stats.groups,'all tiles covered');
 assert.equal(await page.locator('.scans .card').count(),213);
 await page.fill('#q','f4v');
 assert.equal(await page.locator('.scans .card').count(),1);
 await page.click('.scans .card');
 await page.waitForSelector('a[href="#10/regions"]');
 const go=async(hash,selector)=>{
   await page.evaluate(h=>location.hash=h,hash);
   await page.waitForSelector(selector);
 };
 await go('194/check1','.paper a[href="#form/core-10"]');
 assert.equal(await page.locator('#scene svg image').count(),1);
 await page.click('#rotate');
 assert.match(await page.locator('#scene g').first().getAttribute('transform'),/rotate\(90\)/);
 await page.click('#outlines');
 assert.ok(await page.locator('main.hide').count());
 await page.click('.paper a[href="#form/core-10"]');
 await page.waitForSelector('a[href="#194/check1"]');
 await go('129/f131','a[href="#group/f94"], #scene image');
 assert.match(await page.locator('#scene g').first().getAttribute('transform'),/rotate\(270\)/);
 await go('134/s134-011/1/1','#original svg');
 assert.match(await page.locator('#scene image').getAttribute('href'),/arcs\/s134-011/);
 await go('158/s158-022-spiral/1/1','#scene image[href*="spiral.png"]');
 await go('213/tile1','a[href="#213/tile2"]');
 await go('families','#results [href^="#group/"]');
 await go('find','#results a[href="#194/check1"]');
 await page.fill('#q','f108v check1');
 assert.equal(await page.locator('#results .card').count(),1);
 await go('trail/0','.grid [href="#194/j229"]');
 await page.goto(new URL('../07-lexicon/index.html#core-10',url).href);
 await page.waitForSelector('a[href="../08-concordance/index.html#form/core-10"]');
 assert.deepEqual(errors,[]);
 console.log('File-only search, scan, enlarged context, orientation, guides, arcs, spiral, families and dictionary links passed');
}
(async()=>{
 const browser=await chromium.launch({executablePath:process.argv[3]});
 try{await check(browser)}finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

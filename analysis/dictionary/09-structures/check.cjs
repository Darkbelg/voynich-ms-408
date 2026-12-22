// File-only gate. Arguments are a local playwright-core path and Chrome executable.
const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const {chromium}=require(process.argv[2]);
const url=require('node:url').pathToFileURL(path.resolve(__dirname,'index.html')).href;
async function check(browser){
 const p=await browser.newPage({viewport:{width:1290,height:925}});
 const errors=[];
 p.on('pageerror',e=>errors.push(e.message));
 p.on('requestfailed',r=>{if(!r.failure()?.errorText.includes('ABORTED'))errors.push(r.url())});
 p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
 p.setDefaultTimeout(9000);
 await p.goto(url);
 const stats=await p.evaluate(()=>{
   const files=new Set(),add=f=>files.add(f.split('#')[0]);
   let total=0,matches=0,examples=0;
   const lookup=pages.map(p=>new Set(maps[p.n].map(r=>r.id)));
   for(const p of pages){
     if(!reviews[p.n]?.checked||reviews[p.n].after!==maps[p.n].length)throw Error('Missing assessment '+p.n);
     add(p.file);add('../08-concordance/'+p.frame);add('../08-concordance/'+p.map);
     add(reviews[p.n].folder+'/report.md');
     for(const z of p.regions)add('../08-concordance/'+z.view);
     for(const r of maps[p.n]){
       total++;
       const links=near(p.n,r.id);
       if(links.length!==10)throw Error('Missing comparisons '+r.id);
       for(const [n,id] of links){
         if(n===p.n||!lookup[n-1].has(id))throw Error('Bad comparison '+n+' '+id);
         matches++;
       }
     }
   }
   for(const f of ['method.md','report.md','trials/report.md','ledger/report.md','ledger/scans.csv','ledger/inventory.csv','ledger/suggestions.csv'])add(f);
   for(const [id,rows] of Object.entries(suggestions)){
     for(const [n,k,j] of rows)assertSite(id,j,n,k);
   }
   function assertSite(id,j,n,k){
     if(!sites[id]?.[j]||!lookup[n-1].has(k))throw Error('Missing target '+[id,j,n,k]);
   }
   for(const [n,rs] of Object.entries(maps)){
     if(rs.length!==ledger[n].length)throw Error('Ledger '+n);
     for(const [,close,part,,other] of ledger[n]){
       for(const loc of close.concat(part)){
         const [id,j]=loc.split('/');
         if(!sites[id]?.[j]||sites[id][j].scan!==+n)throw Error(loc);
       }
       for(const [m,k] of other)if(!lookup[m-1].has(k))throw Error('Mutual '+k);
     }
   }
   for(const t of trials)for(const [n,k] of [[t.scan,t.query],[t.a_scan,t.a],[t.b_scan,t.b]])if(!getBox(+n,k))throw Error('Trial '+t.id);
   for(const e of Object.values(entries)){
     if(!['entries','earlier'].includes(e.lane))add(e.lane+'/report.md');
     if(!e.function||!e.rival||!e.against||!e.support)throw Error(e.id);
     if(sites[e.id].length<2)throw Error('Only one site '+e.id);
     for(const s of sites[e.id]){
       add(s.src);add(s.source);examples++;
       if(!roles[s.role])throw Error(s.role);
     }
   }
   return {files:[...files],total,matches,examples,entries:Object.keys(entries).length};
 });
 for(const f of stats.files)assert.ok(fs.existsSync(path.resolve(__dirname,f)),f);
 console.log({...stats,files:stats.files.length});
 assert.equal(await p.locator('#cards a').count(),stats.entries);
 const go=async(hash,selector)=>{
   await p.evaluate(h=>location.hash=h,hash);
   await p.waitForSelector(selector);
 };
 await p.fill('#q','f106r');
 await p.click('[href="#entry/entries-run/0"]');
 await p.waitForSelector('#roles');
 await p.click('#rotate');
 await p.click('#out');
 await p.selectOption('#roles','counter');
 assert.equal(await p.locator('#matches a').count(),2);
 await p.click('[href="#map/189/site/entries-run/0"]');
 await p.waitForSelector('#boxes .selected');
 await go('pairs/0/0','#pairlist section');
 assert.equal(await p.locator('#pairlist section').count(),8);
 await go('walk','#steps');await p.click('[data-step="2"]');
 assert.match(await p.textContent('#stage'),/sweeps/);
 await go('match/30','#trio');await p.click('#expand');
 assert.equal(await p.locator('#trio .surround').first().isVisible(),true);
 await go('inventory/207/warn','#windows a');
 assert.equal(await p.locator('#windows a').count(),1);
 await go('map/158/G4.26','#info a[href="#map/158/S1"]');
 await p.click('#info a[href="#map/158/S1"]');await p.waitForSelector('#info .mini');
 await p.click('#fine');
 await go('entry/trials-early-bridge/0','#queue .card');
 await go('map/176/R1','#info .mini');
 assert.equal(await p.locator('#info .mini a').count(),10);
 await p.click('#info .mini a');
 await p.waitForSelector('a[href="#map/118"]');
 await p.selectOption('#zoom','zoom');
 await p.click('#show');
 assert.equal(await p.locator('.selected').isVisible(),false);
 await go('scans','#cards.scans');
 assert.equal(await p.locator('.scans a').count(),213);
 await p.click('.scans [href="#map/158"]');
 await p.waitForSelector('#boxes polygon');
 await p.selectOption('#pick',await p.evaluate(()=>document.querySelector('#boxes polygon').dataset.i));
 await p.waitForSelector('#info a[href*="s158-"]');
 await go('map/1','a[href="#map/2"]');
 await go('tests','#controls');
 await p.click('[data-index="4"]');
 assert.match(await p.textContent('#read'),/tail above/);
 if(process.argv[4])await p.screenshot({path:process.argv[4]});
 await p.setViewportSize({width:390,height:844});
 await go('entry/challenge-CH1/0','#roles');
 assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
 await go('map/130','#pick');
 assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
 assert.deepEqual(errors,[]);
 console.log('Offline navigation, search, comparisons, map selection, zoom, rotation and mobile width passed.');
}
(async()=>{
 const browser=await chromium.launch({executablePath:process.argv[3]});
 try{await check(browser)}finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

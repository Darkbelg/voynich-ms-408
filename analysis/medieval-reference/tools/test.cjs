// Optional offline check. Needs Playwright and its Chromium or CHROMIUM pointing to a local binary.
const {chromium}=require("playwright"),A=require("node:assert/strict"),path=require("node:path"),fs=require("node:fs");
const {pathToFileURL,fileURLToPath}=require("node:url");
process.chdir(path.join(__dirname,".."));
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined});
 try{
 const errors=[],url=pathToFileURL(path.resolve("index.html")).href;
 const p=await browser.newPage({viewport:{width:1440,height:950},offline:true});
 p.on("pageerror",err=>errors.push(err.message));
 p.on("request",r=>{if(/^https?:/.test(r.url()))errors.push(r.url())});
 const shot=async n=>{if(process.env.PREVIEW){fs.mkdirSync("review/test",{recursive:true});await p.screenshot({path:"review/test/"+n+".png"})}};
 const count=()=>p.locator("#list button").count();
 const width=async()=>A.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 const checkLinks=async()=>{for(const r of await p.locator("a[href],img[src]").evaluateAll(nodes=>nodes.map(n=>n.href||n.src))){
    if(r.startsWith("file:"))A.ok(fs.existsSync(fileURLToPath(r)),r);
 }};
 await p.goto(url);A.equal(await count(),62);
 await shot("desktop");
 for(let i=0;i<62;i++){
   await p.locator('[data-idx="'+i+'"]').click();
   await p.locator("#photo").evaluate(img=>img.decode());
   A.ok(await p.evaluate(()=>{const img=document.querySelector("#photo"),p=data.find(x=>x.uid===key);
    return img.naturalWidth===p.width&&img.naturalHeight===p.height&&document.querySelectorAll("tbody tr").length===p.lines.length}));
   await width();await checkLinks();
 }
 await p.click("#full");A.ok(await p.isVisible("#marker"));
 await p.click("#cut");await p.click("#plus");await p.click("#minus");await p.click("#native");
 await p.uncheck("#show");A.equal(await p.locator("td small:visible").count(),0);
 await p.selectOption("#layer","diplomatic");await p.fill("#q","♡");A.equal(await count(),2);
 await p.fill("#q","impregnat steriles");A.equal(await count(),2);
 await p.selectOption("#mode","exact");A.equal(await count(),0);
 await p.fill("#q","Impregnat ſteriles");A.equal(await count(),1);
 await p.click("#reset");await p.selectOption("#layer","expanded");await p.fill("#q","complexio");A.equal(await count(),5);A.equal(await p.locator("#list button").filter({hasText:"Born under Aries"}).count(),1);
 await p.fill("#q","so der mon newe ist");A.equal(await count(),1);A.equal(await p.locator("tr.match").count(),2);
 await p.click("#reset");await p.selectOption("#lang","Occitan");A.equal(await count(),9);
 await p.selectOption("#topic","reproduction");A.equal(await count(),2);
 await p.click('[data-set="fertility"]');A.equal(await count(),18);
 await p.click("#next");A.ok(p.url().endsWith("#occitan/children"));
 await p.locator("#photo").evaluate(i=>i.decode());await shot("fertility");
 await p.setViewportSize({width:390,height:844});await width();await p.reload();await width();await shot("phone");
 await p.click('[data-set="zodiac"]');A.equal(await count(),4);await width();
 await p.click('[data-set="moon"]');A.equal(await count(),20);
 await p.locator('#photo').evaluate(i=>i.decode());await width();await checkLinks();
 await p.reload();A.equal(await count(),20);
 await p.setViewportSize({width:1400,height:940});
 await p.selectOption('#layer','expanded');await p.fill('#q','uxorem');A.equal(await count(),1);await p.fill('#q','vxorem');A.equal(await count(),3);
 await p.fill('#q','mater appellabitur');A.equal(await count(),1);A.ok(p.url().endsWith('#ghent/girl'));
 await p.locator('#photo').evaluate(i=>i.decode());await shot('aries');
 await p.click('#reset');await p.fill('#q','9· menſes');A.equal(await count(),1);
 await p.goto(url+'?moon#ghent/square');await p.reload();A.equal(await count(),20);
 await p.locator('#photo').evaluate(i=>i.decode());await shot('venus');
 await p.goto(pathToFileURL(path.resolve('guide/MOON.html')).href);
 await p.evaluate(()=>Promise.all(Array.from(document.images,i=>i.decode())));
 await width();A.equal(await p.locator('.detail img').count(),8);await shot('moon');
 await p.setViewportSize({width:390,height:844});await width();await shot('moon-phone');
 await p.setViewportSize({width:1400,height:940});
 for(const filename of fs.readdirSync("guide").filter(f=>f.endsWith(".html"))){
    await p.goto(pathToFileURL(path.resolve("guide",filename)).href);await checkLinks()
 }
 A.deepEqual(errors,[]);
 console.log("PASS. All 62 passages, scan dimensions, local links, offline mode, notes, zoom, filters, phrase matches and mobile width.");
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

const assert=require('node:assert/strict');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require(process.argv[2]);
const url=name=>pathToFileURL(path.resolve(__dirname,'..',name)).href;
(async()=>{
 const browser=await chromium.launch({executablePath:process.argv[3]});
 try{
   for(const single of [false,true]){
    const p=await browser.newPage({viewport:single?{width:390,height:844}:{width:1280,height:960}});
    p.setDefaultTimeout(7500);
    const errors=[];
    p.on('pageerror',err=>errors.push(err.message));
    p.on('requestfailed',req=>errors.push(req.url().slice(0,100)));
    await p.goto(single?url('scan-003.html'):url('index.html')+'#3');
    await p.waitForSelector('#rects .on');
    const count=async()=>p.locator('#rects rect').count();
    assert.equal(await count(),336);
    assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
    if(!single&&process.argv[4]) await p.screenshot({path:process.argv[4]});
    await p.selectOption('#jump','C1');
    await p.selectOption('#pick',{label:await p.evaluate(()=>[...document.querySelectorAll('#pick option')].find(o=>o.textContent.startsWith('C1.4 ')).textContent)});
    await p.click('#info [data-id="C1.4"]');
    assert.equal(await count(),338);
    assert.match(p.url(),/#3\/2\/C1.4$/);
    await p.selectOption('#layer','old');
    assert.equal(await count(),12);
    await p.selectOption('#layer','1');
    await p.selectOption('#size','in');
    await p.selectOption('#jump','D6');
    assert.match(p.url(),/#3\/1\/D6.1$/);
    await p.fill('#leafQuery','slants');
    await p.click('#hit');
    assert.match(await p.textContent('#info'),/slants/i);
    await p.click('#boxes');
    assert.equal(await p.locator('.unit.on').isVisible(),false);
    if(!single){
      await p.goto(url('index.html')+'#find');
      await p.fill('#q','f1r B3.4');
      await p.click('#results [href="#3/2/B3.4"]');
      await p.waitForSelector('#rects .on');
      assert.equal(await count(),338);
      assert.match(await p.textContent('#info'),/early-05.3/);
    }
    assert.deepEqual(errors,[]);
    console.log(single?'Standalone mobile':'Integrated desktop','passed');
    await p.close();
   }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});

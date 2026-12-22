/* Exercise the reader's navigation logic offline against the generated lists. */
const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm');
const read = p=>fs.readFileSync(__dirname+'/'+p,'utf8');
for (const file of fs.readdirSync(__dirname+'/books').filter(f=>f.endsWith('.html'))) {
    const html=read('books/'+file), elements={}, handlers={};
    for (const [,id] of html.matchAll(/ id="([^"]+)"/g)) elements[id]={};
    for (const [,id,children] of html.matchAll(/<select id="([^"]+)"[^>]*>(.*?)<\/select>/gs)) {
        elements[id].options=Array.from(children.matchAll(/<option(?: data-url="([^"]+)")?>([^<]*)<\/option>/g),
            ([,url,textContent])=>({textContent,dataset:{url}}));
    }
    const grid=Array.from(html.matchAll(/<a href="([^.][^"]*|\.\.\/[^"]*)" data-source="([^"]+)"(?: data-pdf="([^"]+)")?>/g),
        ([,href,source,pdf])=>({href,dataset:{source,pdf},addEventListener(key,fn){this[key]=fn},scrollIntoView(){}}));
    assert(grid.length>=2);
    assert.equal(grid.length,elements.page.options.length);
    assert.equal(elements.yale.options.length,214);
    const location={hash:'#1/7'};
    const context={window:{addEventListener(k,f){handlers[k]=f},scrollTo(){}},location,
        document:{getElementById:id=>elements[id],querySelectorAll:()=>grid}};
    vm.runInNewContext(read('reader.js'),context);
    assert.equal(elements.other.src,'../../parallel/plates/007.jpg');
    assert.equal(elements.scan.src,grid[0].href);
    assert(elements.prev.disabled);
    elements.next.onclick();
    assert.equal(location.hash,'#2/7');
    handlers.hashchange();
    assert.equal(elements.scan.src,grid[1].href);
    elements.mode.onclick();
    handlers.hashchange();
    assert(!elements.grid.hidden && elements.reader.hidden);
    grid.at(-1).click({button:0,preventDefault(){}});
    handlers.hashchange();
    assert.equal(elements.scan.src,grid.at(-1).href);
    assert.equal(elements.cite.href,grid.at(-1).dataset.pdf || grid.at(-1).href);
    assert(elements.next.disabled);
    assert(elements['other-label'].textContent.includes('3r'));
    elements.yale.selectedIndex=0;
    elements.yale.onchange();handlers.hashchange();
    assert(elements['yale-view'].hidden);
    location.hash='#9999/214';handlers.hashchange();
    assert.equal(elements.position.value,1);
    assert(elements['yale-view'].hidden);
}
console.log('Reader navigation and paired views passed for every manuscript.');

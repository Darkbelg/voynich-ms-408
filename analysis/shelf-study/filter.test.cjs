const assert=require('node:assert/strict'), vm=require('node:vm'),fs=require('node:fs');
const node=()=>({value:'',children:[],addEventListener(k,f){this[k]=f},replaceChildren(){this.children=[]},append(x){this.children.push(x)}});
const dom={scope:node(),keyword:node(),hits:node(),result:node()};
const document={getElementById:k=>dom[k],createElement:()=>node()};
vm.runInNewContext(fs.readFileSync(__dirname+'/find.js','utf8')+fs.readFileSync(__dirname+'/filter.js','utf8'),{document});
for(const [mode,count] of [['survey',2034],['close',820],['evidence',779]]){
 dom.scope.value=mode;dom.scope.change();assert.equal(dom.hits.children.length,count)
}
for(const [word,fragment] of [['Trifolio','ljs46-068'],['VeRvAin','ljs236-095'],['wine fever','ljs236-376'],['F120','ljs46-068'],['Virgo','ljs236-245']]){
 dom.keyword.value=word;dom.keyword.input();assert.ok(dom.hits.children.some(r=>r.href.includes(fragment)),word)
}
dom.scope.value='';dom.keyword.value='';dom.keyword.input();assert.equal(dom.hits.children.length,0);
console.log('Search types, terms, result links and reset passed');

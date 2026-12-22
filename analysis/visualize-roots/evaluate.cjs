const fs=require('node:fs'),vm=require('node:vm')
process.chdir(__dirname)
const ctx=vm.createContext({console,save:(n,text)=>fs.writeFileSync(n,text)})
for(const file of ['atlas.js','rank.js'])vm.runInContext(fs.readFileSync(file,'utf8'),ctx)
vm.runInContext(`{
let out=['small\\tfolio\\tlarge\\tplant\\tfeature_rank\\twith_colour_rank\\troot_rank\\tshared_features\\tprevious'],tally={}
for(const x of small){
 const base=ranked(x,'tags','base'),col=ranked(x,'tags','all',true),feat=ranked(x,'tags')
 const place=(items,e)=>e.score?items.findIndex(v=>Math.abs(v.score-e.score)<1e-10)+1:'-'
 const spot=(items,e)=>place(items,items.find(v=>v.y===e.y))
 for(const m of feat){
  let overlap=allTags(x).filter(t=>allTags(m.y).includes(t)&&!pigment.has(t.split('/')[1]))
  out.push([x.id,x.folio,m.y.id,m.y.folio,place(feat,m),spot(col,m),spot(base,m),overlap.join(' '),m.level||'-'].join('\\t'))
  if(m.level==='short'||m.level==='both'){
   for(const [name,list] of [['visual',feat],['colour',col],['roots',base]]){
    const t=tally[m.level+' '+name]??=[0,0,0,0]
    t[0]++
    let v=list.find(r=>r.y===m.y)
    // Count only results inside the first k places including all ties.
    let p=v.score?list.filter(r=>r.score>=v.score-1e-10).length:Infinity
    if(p<=1)t[1]++
    if(p<=5)t[2]++
    if(p<=10)t[3]++
   }
  }
 }
}
console.log(tally)
save('pairs.tsv',out.join('\\n')+'\\n')
}`,ctx)

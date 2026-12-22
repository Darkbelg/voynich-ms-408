// Compare identical searches in the browser and the offline research tables.
const fs=require('node:fs'),path=require('node:path')
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8')
function run(write,assert){
 const out=[]
 for(const {slug,forms,sites} of Object.values(atlas.focus)){
   for(const form of forms.split('|')){
     const q=tokens(form)
     for(const g of q)assert(Object.hasOwn(atlas.key,g),g)
     const count=opt=>findAll(q,opt).length
     const hits=findAll(q)
     const open=hits.filter(h=>h.ms.some(m=>m.tentative||m.code==='?'))
     const record={slug,form,rows:hits.length,scans:new Set(hits.map(h=>h.ms[0].scan)).size,uncertain:open.length}
     for(const scope of ['unit','trial','segment','label'])record[scope]=count({scope})
     for(const style of ['strict','tips','detail'])record[style]=count({style})
     for(const tip of ['G3','G3a','G3b','G3u'])record[tip]=q.some(g=>core(g)==='G3')?
       findAll(q.map(g=>core(g)==='G3'?tip:g),{style:'tips'}).length:''
     record.parts=count({parts:true})
     record.parts_strict=count({parts:true,style:'strict'})
     for(const op of ['edit','open','reverse','joins','ends'])record[op]=count({op})
     assert(record.strict<=record.rows && record.unit<=record.rows)
     out.push(record)
   }
   for(const x of tokens(sites)){
     const m=byInk.get(+x)
     if(!forms.split('|').some(f=>tokens(f).every((g,i)=>m.row[m.index+i]&&alike(g,m.row[m.index+i],'base'))))console.log('comparison only',slug,x)
   }
 }
 const first=Object.fromEntries([...out].reverse().map(r=>[r.slug,r]))
 assert.equal(first.plantain.unit,12)
 assert.equal(first.poppy.rows,84)
 assert.equal(first.part.parts,7)
 assert.equal(first.opening.rows,10)
 assert.equal(first.cooking.rows,7)
 assert.equal(first.carry.rows,1)
 console.log(out.length,'searches on',rows.length,'rows')
 write([Object.keys(out[0]),...out.map(r=>Object.values(r))].map(x=>x.join('\t')).join('\n')+'\n')
}
const code=['atlas.js','inkRows.js','search.js'].map(read).join('\n')
new Function('write','assert',code+'\n('+run.toString()+')(write,assert)')(s=>{
 const file='search-counts.tsv'
 if(process.argv.includes('--check')) require('node:assert/strict').equal(read(file),s)
 else fs.writeFileSync(path.join(__dirname,file),s)
},require('node:assert/strict'))

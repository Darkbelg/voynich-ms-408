// Reuse the visual book's own default projection, without opening the UI.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path')
const read=name=>fs.readFileSync(path.join(__dirname,'../parallel',name),'utf8')
const source=read('viewer.js')
const extract=(a,b)=>source.slice(source.indexOf(a),source.indexOf(b,source.indexOf(a)))
const context=vm.createContext({
  receive:(scan,rows)=>{context.rows=rows},
  emit:(page,marks,codes)=>{
    for(const m of marks){
      if(m.separate || m.folio || !m.word) continue
      const code=m.token==='?'?'?':codes[m.component || m.group]
      if(!code)throw Error('Missing code for '+m.id)
      process.stdout.write([page.scan,m.word,m.id,code,m.variant||'',m.token,+!!m.tentative,
        m.l,m.t,m.r,m.b,+!!m.feature].join('\t')+'\n')
    }
  }
})
vm.runInContext(read('book.js')+'\n'+read('parts.js')+'\n'+
  "let page;const clamp=(x,l,h)=>Math.max(l,Math.min(x,h));function mode(){return 'parts'};"+
  extract('const partNames','function matchesMark')+extract('function expand13','async function rowsFor')+
  extract('function positions','function raster'),context)
for(const n of process.argv.slice(2).map(Number)){
  vm.runInContext(read('data/'+String(n).padStart(3,'0')+'.js'),context)
  vm.runInContext('page=book.pages['+(n-1)+'];emit(page,positions(rows),book.codes)',context)
}

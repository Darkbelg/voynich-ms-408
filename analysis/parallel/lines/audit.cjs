// Exhaustively check the alternative layout without a browser or photograph load.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path')
const read=file=>fs.readFileSync(path.resolve(__dirname,'..',file),'utf8')
const source=read('viewer.js')
const extract=(a,b)=>source.slice(source.indexOf(a),source.indexOf(b,source.indexOf(a)))
const ctx=vm.createContext({console,read})
vm.runInContext([read('book.js'),read('parts.js'),read('lines/map.js'),read('lines/layout.js'),
  'let page; const clamp=(x,l,h)=>Math.max(l,Math.min(x,h)); let selected; function mode(){return selected}',
  extract('const partNames','function matchesMark'),extract('const forms=','function displayKey'),extract('function expand13','async function rowsFor'),
  extract('function positions','function raster'),`
function inside(x,y,polygon) {
  let prev=polygon.at(-1), v=false
  for(const [u,w] of polygon) {
    const [a,b]=prev
    if((b>y)!==(w>y) && x<(u-a)*(y-b)/(w-b)+a) v=!v
    prev=[u,w]
  }
  return v
}
let rows
function receive(n,data){rows=data}
for(selected of ['parts','joined','forms']){
 let total=0, lines=0,pages=0, adjusted=0, extreme=0
 const issues={}
 const bad=(kind,id)=>{(issues[kind]??=[]).push(id)}
 for(page of book.pages){
   eval(read('data/'+String(page.scan).padStart(3,'0')+'.js'))
   const marks=positions(rows)
   const grouped=straightRows(page.scan,marks)
   if(grouped.length) pages++
   lines+=grouped.length
   for(const row of grouped){
     for(const m of row.members){
       total++
       const q=m.level
       if(q.n!==row.n || q.y!==row.y || m.angle!==0 || !Number.isFinite(q.x+q.y+q.size)) bad('alignment',m.id)
       if(!inside(q.x,q.y,page.polygon)) bad('outside',m.id)
       if(Math.abs(q.x-m.x)>.01) adjusted++
       extreme=Math.max(extreme,Math.abs(q.x-m.x))
     }
   }
   const pt=m=>m.level||m
   const sorted=marks.slice().sort((a,b)=>pt(a).x-pt(b).x)
   sorted.forEach((m,i)=>{
     const p=pt(m)
     for(let j=i+1;j<sorted.length && pt(sorted[j]).x<p.x+40;j++){
       const v=sorted[j], q=pt(v)
       if(!(m.level || v.level))continue
       const dist=Math.hypot(p.x-q.x,p.y-q.y)
       if(dist<.54*(p.size+q.size) && !m.separate && !v.separate)bad('close',m.id+'/'+v.id+' '+dist.toFixed(1))
       if(dist<.01)bad('coincident',m.id+'/'+v.id)
     }
   })
   if(page.scan===202 || page.scan===203){
     const n=page.scan===202?41:45, k=page.scan===202?12:13
     if(grouped.length!==n || grouped.at(-1).block!==k) bad('missing blocks',page.scan)
     if(marks.some(m=>!m.level && !m.separate && !m.folio)) bad('extra',page.scan)
   }
 }
 console.log(selected,{pages,lines,total,adjusted,extreme})
 for(const [k,v] of Object.entries(issues)) console.log(k,v.length,v.slice(0,6))
 if(Object.keys(issues).length || pages!==194 || lines!==4165) throw Error('Unexpected layout')
}
`].join('\n'),ctx)

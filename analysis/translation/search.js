'use strict'
// Current reading-book order. A physical row is the default search domain.
const tokens=s=>s.trim()?s.trim().split(/\s+/):[]
const core=s=>s.split('.')[0].replace(/[a-z]$/,'')
const byInk=new Map(), byWord=new Map(), rows=[], expandedRows=[]
let expanded=false
for(const [scan,n,kind,data] of inkRows){
  const row=[],parts=[]
  for(const [ink,word,code,part,tentative,box,before,after,trial,panel,seg,aliases=[],components=[]] of data){
    const m={scan,n,kind,ink,word,code,part,tentative,box,before,after,trial,panel,seg,aliases,
      row,index:row.length,base:core(code),newTrial:!row.length||row.at(-1).trial!=='none'}
    row.push(m)
    for(const id of [ink,...aliases])if(!byInk.has(id))byInk.set(id,m)
    if(!byWord.has(word))byWord.set(word,[])
    byWord.get(word).push(m)
    const split=components.length?components:[]
    if(!split.length)parts.push(m)
    for(const [b,v,p,t,rect,cut] of split){
      parts.push({...m,base:b,code:v||b,part:p,tentative:t,box:rect,trial:cut,
        newTrial:!parts.length||parts.at(-1).trial!=='none',before:before&&p===1,
        after:after&&p===split.length,origin:m})
    }
  }
  rows.push(row)
  expandedRows.push(parts)
}
function shape(m){
  if(typeof m==='string')return atlas.key[m]||m
  return atlas.key[m.code]||m.code
}
function convert(q){
  return q.flatMap(c=>{
    const f=c.match(/^G13\.(\d)(G9[ab])?$/)
    return f?['G57',...Array(+f[1]).fill('G8'),f[2]||'G9']:c
  })
}
function cuts(xs,mode){
  return xs.map((m,i)=>i===xs.length-1?'':mode==='trial'?(m.trial==='stop'?'¶':m.trial==='space'?'·':''):m.after?'·':'')
}
function alike(query,m,style){
  if(query==='?')return true
  if(m.code==='?')return false
  if(style==='strict')return query===m.code
  if(style==='tips' && m.base==='G3')return query===m.code
  if(style==='detail' && m.base!=='G3')return query===m.code
  return core(query)===m.base
}
function patterns(q,op){
  const output=[]
  const add=(codes,label)=>output.push([codes,label])
  if(op==='exact')add(q,'')
  if(op==='reverse')add(q.slice().reverse(),'reversed')
  if(op==='ends'&&q.length>1){
    const n=Math.max(2,Math.ceil(q.length*.6))
    add(q.slice(0,n),'opening')
    if(n<q.length)add(q.slice(-n),'ending')
  }
  for(let i=0;i<q.length;i++){
    const change=(x,n=1)=>[...q.slice(0,i),...x,...q.slice(i+n)]
    if(op==='edit'||op==='open'){
      add(change(['?']),[op,i])
      if(op==='edit'){
        if(q.length>1)add(change([]),'missing '+(i+1))
        add(change(['?'],0),'extra before '+(i+1))
        if(i===q.length-1)add([...q,'?'],'extra at end')
      }
    }
    if(op==='joins'){
      for(const [from,to] of [['G4','G3 G2'],['G4','G2 G3'],['G6','G7 G2'],['G6','G2 G7'],['G2','G296 G296'],['G57','G296 G8'],['G87','G296 G57']]){
        const left=tokens(from),right=tokens(to)
        if(core(q[i])===from)add(change(right),'split '+(i+1))
        if(q.slice(i,i+2).map(core).join(' ')===to)add(change(left,2),'joined '+(i+1))
      }
    }
  }
  return output
}
function findAll(input,opt={}){
  const {style='base',scope='any',op='exact',sure=false,parts=false,scan=0}=opt
  const q=parts?convert(input):input
  if(!q.length)return []
  const hits=[], seen=new Set()
  const src=parts?expandedRows:rows
  const queries=patterns(q,op)
  for(const [path,rule] of queries){
    const bases=path.map(core)
    const n=path.length
    for(let ri=0;ri<src.length;ri++){
      const row=src[ri]
      if(row.length<n||scan&&row[0].scan!==scan)continue
      start:for(let i=0;i<=row.length-n;i++){
        const a=row[i],b=row[i+n-1]
        if(a.panel!==b.panel)continue
        if(scope==='unit'&&(!a.before||!b.after||a.word!==b.word))continue
        if(scope==='trial'&&(!a.newTrial||(b.trial==='none'&&i+n<row.length)))continue
        if(scope==='label'&&!(a.kind==='label'&&i===0&&n===row.length))continue
        if(scope==='segment'&&a.seg!==b.seg)continue
        for(let j=0;j<n;j++){
          const m=row[i+j]
          if(j&&scope==='trial'&&m.newTrial)continue start
          if(sure&&(m.tentative||m.code==='?'))continue start
          if(path[j]==='?')continue
          if(m.base!==bases[j])continue start
          if(style==='strict'||style==='tips'&&m.base==='G3'||style==='detail'&&m.base!=='G3'){
            if(path[j]!==m.code)continue start
          }
        }
        let label=rule
        if(Array.isArray(rule)){
          const [op,j]=rule,m=row[i+j]
          if(op==='open'){
            if(m.code!=='?'&&!m.tentative)continue
            label='uncertain '+(j+1)
          }else{
            if(alike(q[j],m,style))continue
            label=(m.code==='?'?'open ':'changed ')+(j+1)
          }
        }
        if(op==='edit'||op==='open'||op==='joins'){
          const id=ri+'-'+i+'-'+n
          if(seen.has(id))continue
          seen.add(id)
        }
        hits.push({ms:row.slice(i,i+n),label})
      }
    }
  }
  return hits.sort((x,y)=>x.ms[0].scan-y.ms[0].scan||x.ms[0].word-y.ms[0].word||x.ms[0].index-y.ms[0].index)
}

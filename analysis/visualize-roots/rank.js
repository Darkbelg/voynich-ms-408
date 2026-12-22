// The vocabulary is shared, but every observational tag belongs to one plant part.
const entries=atlas.entries, all=Object.values(entries)
const small=all.filter(e=>!e.id.startsWith('H')), large=all.filter(e=>e.id.startsWith('H'))
const organs=['base','blade','head'], pigment=new Set('red green dark pale ochre blue'.split(' '))
const allTags=e=>organs.flatMap(k=>e[k].map(tag=>k+'/'+tag))
const df={}
for(const e of large) for(const key of allTags(e))df[key]=(df[key]||0)+1
function weight(k,t,colour){
  if(pigment.has(t))return colour?0.7:0
  return Math.min(4,1+Math.log((1+large.length)/(1+(df[k+'/'+t]||0))))
}
function similarity(x,y,focus='all',colour=false){
  let sum=0,total=0
  for(const k of organs){
    if(focus!=='all' && focus!==k)continue
    let need=0,extra=0,shared=0
    for(const t of x[k]){
      const w=weight(k,t,colour)
      need+=w
      if(y[k].includes(t))shared+=w
    }
    if(!need)continue
    for(const t of y[k])if(!x[k].includes(t))extra+=weight(k,t,colour)
    const mult=k==='base'?2:1
    sum+=mult*shared/(need+.3*extra+2)
    total+=mult
  }
  return total?sum/total:0
}
function ranked(x,mode='readers',focus='all',colour=false){
  const candidates=large.map(y=>{
    const level=atlas.prior[x.id]?.[y.id]?.level||''
    const score=similarity(x,y,focus,colour)
    const tier=mode==='readers'?({short:3,both:2,one:1}[level]||0):0
    return {y,level,score,tier}
  })
  return candidates.sort((a,b)=>b.tier-a.tier||b.score-a.score||a.y.id.localeCompare(b.y.id))
}

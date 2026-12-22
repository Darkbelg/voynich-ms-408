'use strict'
// Every mark is relative to the photographed plant's tile, including on a full page.
let circles=true
let organ
const partNames={root:'Roots',leaf:'Leaves',head:'Flowers & fruit'}
const partsOf=e=>Object.keys(comparisons[e.id])
const mainPart=e=>partsOf(e).find(p=>comparisons[e.id][p].main)
const partSet=(e=x,p=organ)=>hasPart(e,p)?comparisons[e.id][p]:comparisons[e.id][mainPart(e)]
const hasPart=(e,p)=>partsOf(e).includes(p)
const hitParts=(e,h)=>partsOf(e).filter(p=>partSet(e,p).items.some(c=>c.id===h))
const selectPart=(e,h,p)=>hasPart(e,p)?p:hitParts(e,h)[0]||mainPart(e)
const best=(e,p)=>partSet(e,p).items.at(-1).id
// Rank the small drawings separately. Keep every five-picture list in its original order.
const closestMatch=Object.fromEntries(small.map(e=>{
  const primary=mainPart(e)
  let part=primary,score=partSet(e,primary).items.at(-1).score
  for(const p of Object.keys(partNames)){
    if(!hasPart(e,p))continue
    const value=partSet(e,p).items.at(-1).score
    if(value>score){part=p;score=value}
  }
  return [e.id,{part,score}]
}))
const closestFirst=[...small].sort((a,b)=>closestMatch[b.id].score-closestMatch[a.id].score||Number(a.id)-Number(b.id))
const suggestion=e=>partSet().items.find(c=>c.id===e.id)
const highlight=e=>e===x?(view==='top'||suggestion(y)?partSet():null):suggestion(e)
const topURL=(id,p)=>'#top/'+id+(p?'/'+p:'')
const pairURL=(id,h,section,p)=>'#'+id+'/'+h+'/'+section+'/'+p
function ringButton(){
  return `<button data-do="rings" class="btn ring-toggle" aria-pressed="${circles}"><i></i>${circles?'Hide':'Show'} circles</button>`
}
function toggleRings(){
  circles=!circles
  document.body.classList.toggle('no-circles',!circles)
  for(const button of document.querySelectorAll('.ring-toggle')){
    button.setAttribute('aria-pressed',String(circles))
    button.lastChild.textContent=(circles?'Hide':'Show')+' circles'
  }
}
function ringHTML(e,ox,oy,scale){
  const c=highlight(e)
  if(!c)return ''
  const [l,t,r,b]=extent(e,c.box)
  return `<span class="match-ring ${e===x?"target-ring":""}" aria-hidden="true" style="left:${ox+l*scale}px;top:${oy+t*scale}px;width:${(r-l)*scale}px;height:${(b-t)*scale}px"></span>`
}
function plantPicture(e,c,detail=false){
  const [a,d,r,b]=e.box,w=r-a,h=b-d
  const [l,t,u,v]=extent(e,c.box)
  const cx=(l+u)/2-a,cy=(t+v)/2-d,rx=(u-l)/2,ry=(v-t)/2
  const rect=detail?[cx-rx*1.08,cy-ry*1.08,2.16*rx,2.16*ry]:[0,0,w,h]
  const photo=`<image href="${tile(e)}" width="${w}" height="${h}" preserveAspectRatio="none"/>`
  // Keep the detail within its rectangle even where the box and viewport differ in shape.
  return `<svg viewBox="${rect.join(' ')}" class="plant-plate" aria-hidden="true">
     ${detail?`<svg x="${rect[0]}" y="${rect[1]}" width="${rect[2]}" height="${rect[3]}" viewBox="${rect.join(' ')}" overflow="hidden">${photo}</svg>`:photo}
     ${detail?'':`<ellipse class="plant-ring ${e===x?"target-ring":""}" cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" vector-effect="non-scaling-stroke"/>`}
   </svg>`
}
function earlierChoices(group){
  const trial=atlas.judgments[x.id]
  if(!trial)return ''
  const a=trial[0][1],b=trial[1][1]
  const label=h=>entries[h]?fmt(entries[h]):'no choice'
  const note=a===b?(a==='-'?'Both readers declined to choose.':'Both readers chose '+label(a)+'.'):
    `Reader A · ${label(a)} &nbsp; Reader B · ${label(b)}`
  return `<div class="prior-vote"><strong>Earlier four-picture test</strong> <span>${note}</span>
    <button class="text" data-do="candidate" data-id="${group[4].id}" data-tab="readers">Read their reasons ${icon('next',14)}</button></div>`
}

function scoreText(c){
  const [s,a,d]=c.points
  return `Outline ${s}/4 · Arrangement ${a}/3 · Detail ${d}/3`
}
const total=nums=>nums.reduce((a,b)=>a+b,0)
function scores(c){
  const [a,b]=c.readings
  const row=(term,u,v)=>`<tr><th>${term}</th><td>${u}</td><td>${v}</td></tr>`
  const tied=partSet().items.filter(item=>item.score===c.score).length>1
  return `<details class="score-breakdown"><summary>${c.strength} · ${total(a)} &amp; ${total(b)}</summary>
    <table aria-label="Scores by reader"><thead>${row('Reader','A','B')}</thead><tbody>
      ${['Outline /4','Arrangement /3','Detail /3'].map((t,j)=>row(t,a[j],b[j])).join('')}
      ${row('Total /10',total(a),total(b))}
    </tbody></table>
    <small>Average ${c.score} / 10${tied?' · tied':''}</small></details>`
}
function rankedCard(c,index){
  const e=entries[c.id],rank=5-index,part=partNames[organ].toLowerCase()
  const chosen=matchesFor(x).some(pair=>pair.plant===e&&pair.part===organ)
  return `<article class="proposal${chosen?' matched':''}" id="rank-${rank}" aria-label="Rank ${rank} · ${fmt(e)}${chosen?' · Saved match':''}">
    <div class="rank-line"><b class="ordinal">${rank}</b><h2>${e.folio}${e.pos==='whole'?'':`<small>${e.pos}</small>`}</h2>
      <button class="quality ${c.strength}" data-do="score" title="${scoreText(c)}" aria-label="Average ${c.score} of 10. Show both scores">${c.score}<small>/10</small></button></div>
    <button class="plate-view" data-do="zoom" data-id="${e.id}" aria-label="Enlarge ${fmt(e)} with ${part} circled">${plantPicture(e,c)}</button>
    <button class="detail-view" data-do="candidate" data-id="${e.id}" aria-label="Compare ${part} on ${fmt(e)}">${plantPicture(e,c,true)}</button>
    <div class="reason"><p>${esc(c.text)}</p>
    ${c.caution?`<small class="caution">${esc(c.caution)}</small>`:''}</div>
    ${scores(c)}
    <button class="btn compare-go" data-do="candidate" data-id="${e.id}" aria-label="${chosen?'Saved match · ':''}Compare drawing ${x.id} with ${fmt(e)}">${chosen?icon('check',15)+' Saved':icon('compare',15)+' Compare'} ${e.folio} ${icon('next',14)}</button>
    ${nameBox(e)}
  </article>`
}
function partPicker(){
  const parts=Object.keys(partNames).filter(p=>hasPart(x,p))
  return parts.length===1?`<h2>${partNames[organ]}</h2>`:switcher(parts.map(p=>[p,partNames[p]]),organ,'organ')
}
function scoreGuide(group){
  const first=group.at(-1),gap=first.score-group.at(-2).score
  const equal=group.filter(c=>c.score===first.score).length
  const leads=[0,1].map(reader=>{
    const high=Math.max(...group.map(c=>total(c.readings[reader])))
    return group.filter(c=>total(c.readings[reader])===high)
  })
  const [a,b]=leads
  const margin=equal>1?`${equal} tied at ${first.score}/10`:`${gap}-point lead`
  let detail
  if(a.length===1&&b.length===1)
    detail=a[0]===b[0]?'Both readers chose the same plant':'Readers chose different plants'
  else if(!a.some(c=>b.includes(c)))detail='No shared first choice'
  else detail=leads.map((set,j)=>set.length>1?`Reader ${j?'B':'A'} tied ${set.length} for first`:'').filter(Boolean).join(' · ')
  return margin+' · '+detail
}
function topView(){
  const a=partSet(),group=a.items
  const label=partNames[organ]
  const guide=scoreGuide(group)
  document.title=title(x)+' · '+label+' · Top 5 · Visualize Roots'
  $('stage').innerHTML=`<div class="top shortlist-bar">
    <div class="tools">${control('browse','grid','Find drawing','','icon phone')}<h1>Drawing #${x.id} <span>${x.folio}</span></h1>
    <span class="pager">${control('prev','prev','Previous drawing')+control('next','next','Next drawing')}</span></div>
    <div class="tools">${ringButton()}<button class="btn" data-do="all">${icon('grid',15)} All 134 plants</button></div></div>
    ${matchStrip()}
    <section class="reference" aria-label="Selected part of drawing ${x.id}">
      <button class="plate-view" data-do="zoom" data-id="${x.id}" aria-label="Enlarge drawing ${x.id}">${plantPicture(x,a)}</button>
      <button class="detail-view" data-do="zoom" data-id="${x.id}" aria-label="Inspect ${label.toLowerCase()} on drawing ${x.id}">${plantPicture(x,a,true)}</button>
      <div class="reference-text">
        <div class="bar"><span class="eyebrow">Compare</span>${partPicker()}
        ${a.low?'<strong class="uncertain">Part uncertain</strong>':''}</div>
        <p>${esc(a.visible)}.</p>
        ${a.caution?`<small class="caution">${esc(a.caution)}</small>`:''}
        <div class="bar"><button class="text" data-do="context" data-id="${x.id}">${icon('map',15)} Page context</button>
        <button class="text" data-do="candidate" data-id="${best(x,organ)}" data-tab="botany">${icon('leaf',15)} Botanical notes</button>
        <button class="text" data-do="method">${icon('info',15)} Scoring</button>
        ${x.id==='94'?'<a class="text" href="f99r-96v/index.html">Name test · f96v</a>':''}
        ${['213','222'].includes(x.id)?`<a class="text" href="last-pairs/index.html#d${x.id}">Independent comparison</a>`:''}</div>
      </div>
    </section>
    <div class="scale"><span>Least similar</span><span class="rule"></span><small>${guide}</small><span class="rule"></span><span>Most similar</span></div>
    <div class="rank-jumps">${group.map((c,i)=>`<button class="chip" data-do="jump" data-id="${5-i}">${5-i} · ${entries[c.id].folio}</button>`).join('')}</div>
    <section class="shortlist" aria-label="Five comparisons of ${label.toLowerCase()}, least to most similar">
      ${group.map(rankedCard).join('')}
    </section>
    <p class="small">Scores describe the selected part. Ties favour detail, then arrangement, then the first reader’s preference. Plant names follow the historical atlas.</p>
    ${earlierChoices(group)}
    <div class="ranking-info"><span>Review the <a href="parts/sheets/${x.id}-${organ}.jpg" target="_blank">initial photo sheet</a>, <a href="parts/second/${a.secondSheet}" target="_blank">second scoring sheet</a> and the full gallery
    ${[1,2,3].map(n=>`<a href="parts/sheets/all-${organ}-${n}.jpg" target="_blank">${n}</a>`).join(' · ')}.</span>
    <a href="top-five.tsv" download>${icon('download',15)} All 1,495 comparisons</a></div>
    <details><summary>Sources and scan coordinates</summary>${foot(x)+group.map(c=>foot(entries[c.id])).join('')}</details>`
  updatePager()
}
function rankedLinks(){
  const c=suggestion(y)
  return `<div class="ranked-links"><button class="text" data-do="top">${icon('top',16)} Top 5 · ${partNames[organ]}</button>
    ${partSet().items.map((p,i)=>`<button class="chip ${p===c?'on':''}" data-do="candidate" data-id="${p.id}">${5-i} · ${fmt(entries[p.id])}</button>`).join('')}
    ${c?ringButton():''}</div>`
}
function openTop(id,p){
  const dest=topURL(id,p)
  if(location.hash===dest)route()
  else location.hash=dest
}

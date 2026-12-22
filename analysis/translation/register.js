'use strict'
const $=id=>document.getElementById(id)
const e=x=>String(x??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const list=o=>Object.values(o)
const link=(href,title,cl='')=>'<a class="'+cl+'" href="'+e(href)+'">'+e(title)+'</a>'
const path=(mode,k)=>'#'+mode+'/'+encodeURIComponent(k)
const tag=(mode,k,title=k)=>link(path(mode,k),title,'pill')
const tags=(mode,keys)=>keys.map(k=>tag(mode,k)).join(' ')
const loc=(file,title='Local source')=>file?link('../../'+file,title):''
const ext=url=>url?link(url,'Original'):''
const thumb=k=>'../herbal-index/thumbs/'+k+'.jpg'
const forms=cs=>'<span class="form" title="'+e(cs.join(' '))+'">'+e(cs.map(shape).join(''))+'</span>'
const action=(cs,name)=>'<button data-q="'+e(cs.join(' '))+'">'+(name?e(name):forms(cs))+'</button>'
const flip=(head,x,open=false)=>'<details '+(open?'open':'')+'><summary>'+e(head)+'</summary>'+x+'</details>'
const textList=a=>a.filter(Boolean).join(' · ')
const {focus,dr,ev,props,lab,vessels}=atlas
const plants=list(atlas.numbers)
const plantTitle=i=>atlas.numbers[i]?.working||i
const plantTag=i=>tag('plant',i,plantTitle(i))
const propTag=t=>tag('use',t)
const drawingTitle=r=>r.id+' · '+r.folio
const evidenceFor=i=>ev.filter(r=>r.plant==i)
const documents={blades:'venus/index.html#leek',crowns:'venus/index.html#crowns',nineteen:'venus/index.html#chain',planets:'venus/index.html#glands','venus-f':'venus-f/index.html','venus-i':'venus-i/photos.html','venus-a':'venus-a/photos.html',venus:'venus/index.html','venus-names':'venus-names/index.html',count:'count/index.html',paired:'paired/index.html',second_reader:'second_reader/index.html',grammar:'grammar/index.html',
 baths:'baths/index.html',doses:'doses/index.html',parts:'parts/index.html',formulas:'formulas/plates.html'}
const studyLinks=s=>'<div class="links">'+link(s+'/README.md','Study & sources')+
 (s==='nineteen'?link('nineteen/powder-report.md','The powder and the extra cup'):'')+
 (s==='nineteen'?link('nineteen/ring-report.md','Venus and the Moon'):'')+
 (documents[s]?link(documents[s],'Photographic comparison'):'')+'</div>'
const original=s=>loc(atlas.source[s].file,'Yale TIFF')+ext(atlas.source[s].yale_original_url)
const source=m=>'<div class="links">'+link('../parallel/index.html#'+m.scan+'/0/'+m.ink,'Visual book')+
 link('../reading-book/index.html#'+m.scan+'/'+m.ink+'/'+m.part,'Reading book')+original(m.scan)+'</div>'
const markers=(ms,trial=false)=>{const cut=cuts(ms,trial?'trial':'index')
 return '<span class="form">'+ms.map((m,i)=>e(shape(m))+(m.tentative?'<sup>?</sup>':'')+cut[i]).join('')+'</span>'}
const mapFolio={}
for(const r of list(dr))mapFolio[r.context]=r.folio
function folio(m){return mapFolio[m.scan+'/'+m.panel]||'f'+atlas.source[m.scan].yale_label}
function bounds(ms){return [0,1,2,3].map((j)=>(j<2?Math.min:Math.max)(...ms.map(m=>m.box[j])))}
const groups=[]
function plate(s,rect,i,large=false){
  const [l,t,r,b]=rect,{width:w,height:h}=atlas.source[s]
  const pad=large?200:65, x=Math.max(0,l-pad),y=Math.max(0,t-pad)
  const dx=Math.min(w,r+pad)-x,dy=Math.min(h,b+pad)-y
  const css=(xx,yy,ww,hh)=>'left:'+100*xx/dx+'%;top:'+100*yy/dy+'%;width:'+100*ww/dx+'%;height:'+100*hh/dy+'%'
  const img='../parallel/plates/'+String(s).padStart(3,'0')+'.jpg'
  const control=i<0?'a href="'+img+'"':'button data-i="'+i+'"'
  return '<'+control+' class="plate" aria-label="Inspect scan '+s+' at '+l+', '+t+'"><span class="ink" style="aspect-ratio:'+dx+'/'+dy+';max-width:'+
   ((large?340:158)*dx/dy)+'px"><img loading="lazy" alt="Scan '+s+' detail" src="'+img+'" style="'+css(-x,-y,w,h)+'"><i style="'+css(l-x,t-y,r-l,b-t)+'"></i></span>'+(i<0?'</a>':'</button>')
}
function occ(ms,desc=''){
  if(!ms.length)return ''
  const m=ms[0],i=groups.push(ms)-1,box=bounds(ms)
  return '<div class="card occ">'+plate(m.scan,box,i)+'<div class="foot"><div class="bar"><b>'+e(folio(m))+
    '</b><small>'+e(desc||m.kind+' '+m.n)+'</small></div>'+markers(ms)+
    '<div class="mute">'+m.ink+(ms.length>1?' – '+ms.at(-1).ink:'')+'</div>'+source(m)+'</div></div>'
}
function site(x,n){
  const m=byInk.get(+x)
  return occ(n?m.row.slice(m.index,m.index+n):byWord.get(m.word))
}
function inspect(i){
  const ms=groups[i],m=ms[0]
  $('detail').innerHTML='<h2>'+e(folio(m))+' · Scan '+m.scan+'</h2>'+plate(m.scan,bounds(ms),i,true)+source(m)+
   '<h3>Indexed gaps</h3>'+markers(ms)+'<h3>Reading-book divisions</h3>'+markers(ms,true)+
   '<div class="scroll"><table><tr><th>Ink / part</th><th>Reading</th><th>Run</th><th>Original pixels</th><th>Aliases</th></tr>'+
   ms.map(x=>'<tr><td>'+x.ink+(x.part?' / '+x.part:'')+'</td><td>'+forms([x.code])+' '+x.code+(x.tentative?' tentative':'')+'</td><td>'+x.word+'</td><td>'+x.box.join(' ')+'</td><td>'+x.aliases.join(' ')+'</td></tr>').join('')+
   '</table></div><p class="mute">Each dot is an editorial division. A question mark leaves a reading open. The tinted area lies outside the recorded boxes.</p>'+
   action(ms.map(x=>x.code),'Find this sequence')
  if(!$('lens').open)$('lens').showModal()
  $('lens').scrollTop=0
}
let querySet=[],selected=0,hits=[],limit=0
function options(id,choices){
  return '<select aria-label="'+id+'" id="'+id+'">'+Object.entries(choices).map(([v,t])=>'<option value="'+v+'">'+e(t)+'</option>').join('')+'</select>'
}
function configure(sequences){
  querySet=sequences.filter(q=>q.length)
  const hasTips=querySet.some(q=>q.some(g=>core(g)==='G3'))
  selected=0
  $('search').innerHTML='<div class="query"><h2>Search the writing</h2><div class="tabs" id="choices"></div><div class="filter">'+
   options('scope',{any:'Within a row',segment:'Within a strip',unit:'One indexed run',trial:'One trial unit',label:'Entire detached row'})+
   options('style',{base:'Pool variants',strict:'Recorded detail',tips:'Keep G3 tips only',detail:'Pool G3 tips only'})+
   (hasTips?options('tip',{current:'As selected',G3:'Set all to G3',G3a:'Set all to G3a',G3b:'Set all to G3b',G3u:'Set all to G3u'}):'')+
   options('op',{exact:'Exact',edit:'One edit',open:'One uncertain position',joins:'Joined or split',ends:'Prefix or ending',reverse:'Reverse order'})+
   '<label><input id="sure" type="checkbox">Omit tentative and open groups</label><label><input id="parts" type="checkbox">Expand G13</label></div>'+
   '<p class="mute">Searches stop at panel and row edges. Recorded detail includes tip assignments and slant counts. Plain G3 leaves its tip unspecified. G3u marks an unresolved tip. Both remain available when omitting open groups. A dot marks an indexed break. Select a photograph for coordinates and trial divisions.</p>'+
   '<div id="stats"></div><div class="grid" id="matches"></div><button id="more" hidden>Show more</button></div>'
  $('more').onclick=showNext
  $('search').onchange=refresh
  refresh()
}
function refresh(){
  let q=querySet[selected]
  if(!q)return
  const tip=$('tip')?.value
  if(tip&&tip!=='current'){
    q=q.map(g=>core(g)==='G3'?tip:g)
    if(['base','detail'].includes($('style').value))$('style').value=$('style').value==='base'?'tips':'strict'
  }
  $('choices').innerHTML=querySet.map((cs,i)=>'<button data-choose="'+i+'" class="'+(i===selected?'on':'')+'">'+
     forms(i===selected?q:cs)+'<small>'+e((i===selected?q:cs).join(' '))+'</small></button>').join('')
  hits=findAll(q,{style:$('style').value,op:$('op').value,scope:$('scope').value,sure:$('sure').checked,parts:$('parts').checked})
  const uncertain=hits.filter(h=>h.ms.some(m=>m.tentative||m.code==='?')).length
  $('stats').innerHTML='<p><b>'+hits.length.toLocaleString()+' windows on '+new Set(hits.map(x=>x.ms[0].scan)).size+' scans</b> · '+uncertain+' with tentative or open ink</p>'
  $('matches').innerHTML=''
  limit=0
  showNext()
}
function showNext(){
  const next=hits.slice(limit,limit+12)
  limit+=next.length
  $('matches').insertAdjacentHTML('beforeend',next.map(({ms,label})=>occ(ms,label)).join(''))
  $('more').hidden=limit>=hits.length
  $('more').textContent='Show more · '+(hits.length-limit).toLocaleString()+' remaining'
}
const tile=r=>'<a class="tile card" href="'+path('drawing',r.id)+'"><img loading="lazy" class="pic" src="'+thumb(r.id)+'" alt="'+r.id+'"><b>'+e(drawingTitle(r))+'</b><small>'+e(textList([r.name,r.confidence,lab[r.id]?.status]))+'</small></a>'
const title=(kind,name)=>'<div class="kicker">'+e(kind)+'</div><h1>'+e(name)+'</h1>'
const obs=(r)=>'<article><div class="kicker">'+e(r.witness)+'</div><h3>'+e(r.name||'Unresolved identification')+'</h3>'+
 '<p>'+e(r.passage)+'</p><p><b>Historical sense</b> · '+e(r.gloss)+'</p><p class="mute">'+e(r.qualification)+'</p>'+
 (r.prediction?'<p>'+e(r.prediction)+'</p>':'')+(r.use==='tagged'?r.properties.toLowerCase().split('|').map(t=>propTag(t.trim())).join(''):r.use==='comparison'?'<small>Rival or uncertain identity, excluded from screening</small>':'')+
 '<div class="links">'+e(r.locator)+' '+loc(r.local)+ext(r.url)+link(r.source,'Record '+r.ref)+'</div></article>'
function record(r){
  return '<article><div class="bar">'+(r.thumb||r.crop?'<a href="../../'+e(r.local)+'"><img loading="lazy" class="thumb" alt="" src="'+e(r.thumb||'../../'+r.crop)+'"></a>':'')+
    '<div style="flex:1;min-width:170px"><div class="kicker">'+e(r.relation)+'</div><h3>'+e(r.form||r.label||'No recorded name')+'</h3>'+
    e(textList([r.title,r.location,r.box]))+'<p class="mute">'+e(textList([r.mode,r.note,r.source_note]))+'</p>'+
    '<div class="links">'+loc(r.local)+ext(r.url)+loc(r.register,'Source ledger')+loc(r.rubric_local,'Heading')+'</div></div></div></article>'
}
function related(keys){
  return '<div class="icons">'+[...new Set(keys)].map(k=>tag('reading',k,focus[k].title)).join('')+'</div>'
}
function plantPage(i){
  const ds=list(dr).filter(r=>r.plant==i)
  const names=atlas.names.filter(n=>n.plant==i)
  const hist=evidenceFor(i)
  const recipes=atlas.combinations.filter(r=>tokens(r.plants).includes(String(i)))
  const uses=[...new Set(hist.filter(r=>r.use==='tagged').flatMap(r=>r.properties.toLowerCase().split('|').map(t=>t.trim())))].sort()
  const pairs=atlas.pairs.filter(p=>p.strict==='1'&&ds.some(d=>d.id===p.a||d.id===p.b)&&p.mode==='index')
  return title('Plant '+i+' · '+atlas.numbers[i].result+' in the name register',plantTitle(i))+
    '<p class="lead">Select a drawing to read its surrounding text and inspect possible labels.</p><div class="cards">'+ds.map(tile).join('')+'</div>'+
    related(ds.flatMap(d=>d.mentions))+
    '<h2>Historical evidence</h2><p class="mute">Tags identify subjects in the selected passages. They can qualify another ingredient, a variety or a treatment. Read the passage before attributing them to the plant.</p>'+
    '<section>'+(uses.length?uses.map(propTag).join(''):'No property assigned in this selection.')+'</section>'+
    (pairs.length?'<h2>Shared indexed groups</h2>'+pairs.map(r=>'<article>'+tags('drawing',[r.a,r.b])+' '+r.shared+' shared. '+(r.best?'Rarest '+action(tokens(r.best))+' · '+r.rarest_pages+' botanical contexts. '+r.as_rare+' of '+r.matched+' comparison pairs shared something as rare.':'')+'</article>').join(''):'')+
    '<h2>Names and passages</h2>'+flip('Historical names and alternative identifications · '+names.length,names.map(record).join(''))+
    (recipes.length?flip('Historical ingredient lists · '+recipes.length,
      '<p class="mute">Associations use editorial identifications. Some refer to a broader plant group. Only complete lists enter the pairing test.</p>'+
      recipes.map(r=>'<article><div class="kicker">'+e(r.work)+'</div><h3>'+e(r.purpose||r.id)+'</h3>'+
        '<p dir="auto">'+e(r.original_names)+'</p><p>'+e(r.editorial)+'</p>'+
        '<p class="mute">'+e(textList([r.locator,r.date,r.notes]))+'</p>'+
        [...new Set(tokens(r.plants))].map(plantTag).join('')+
        '<div class="links">'+loc(r.source,r.id)+loc(r.local)+ext(r.url)+'</div></article>').join('')):'')+
    '<section>'+hist.map(obs).join('')+'</section>'
}
function usePage(k){
  const group=props[k]
  const setFor=v=>plants.filter(p=>v.includes(group[p.plant])).map(p=>p.plant)
  const pos=setFor(['attested','both']),neg=setFor(['opposite','both']),missing=setFor(['unknown'])
  const matches=atlas.assoc.filter(a=>a.property===k)
  const transfer=atlas.transfer.filter(a=>a.property===k)
  const entries=ev.filter(r=>r.use==='tagged'&&r.properties.toLowerCase().split('|').map(t=>t.trim()).includes(k))
  return title('Historical property',k[0].toUpperCase()+k.slice(1))+
    '<p class="lead">These are topics in historical passages. No sign has this established meaning.</p>'+
    '<h3>Documented in this selection</h3>'+(pos.map(plantTag).join('')||'No exact tag. Related terms may be indexed separately.')+
    (group.opposite?'<h3>Contrasting records · '+e(group.opposite)+'</h3>'+(neg.map(plantTag).join('')||'None'):'')+
    flip('Unresolved in this selection · '+missing.length,missing.map(plantTag).join(''))+
    '<h2>Exploratory comparisons</h2>'+(matches.length?'<p class="mute">The strongest result per rule is shown. None survived correction for all comparisons. Other passages lack the tag in our sample and are not confirmed negatives.</p>'+
      matches.map(a=>'<article>'+action(tokens(a.codes))+' '+a.mode+' · '+(a.strict==='1'?'recorded variants':'pooled variants')+
      '<p>'+a.hits+' / '+a.documented+' tagged and '+a.other_hits+' / '+a.others+' others · adjusted probability '+a.bonferroni+'</p>'+
      tags('drawing',tokens(a.same))+'<br>Other hits '+(tags('drawing',tokens(a.different))||'none')+'</article>').join(''):
      '<p>Insufficient repeated evidence in the large-plant sample for this exact tag.</p>')+
    (transfer.length?'<h2>Transfer to other drawings</h2><p class="mute">These drawings were left out when choosing these expressions. Both poppy pictures count together when scoring.</p>'+
      transfer.map(r=>'<article>'+action(tokens(r.codes))+' '+r.mode+' · '+(r.strict==='1'?'recorded variants':'pooled variants')+
       '<p>Predicted '+tags('drawing',tokens(r.tagged))+'<br>Found '+(tags('drawing',tokens(r.transfer))||'none')+
       '<br>Other hits '+(tags('drawing',tokens(r.others))||'none')+'</p></article>').join(''):'')+
    '<h2>Original passages and historical glosses</h2>'+entries.map(r=>'<section>'+plantTag(r.plant)+obs(r)+'</section>').join('')
}
function passage(r){
  const ll=rows.filter(l=>l[0].scan==r.scan&&l.some(m=>m.panel==r.panel))
  const lines=ll.map(l=>{
    const ww=[...new Set(l.filter(m=>m.panel==r.panel).map(m=>m.word))]
    return '<div class="line"><small>'+link('../reading-book/index.html#'+r.scan+'/'+l[0].ink+'/0',l[0].kind+' '+l[0].n)+'</small> '+
      ww.map(w=>action(byWord.get(w).map(m=>m.code))).join(' ')+'</div>'
  }).join('')
  return flip('All writing in this context · '+ll.length+' rows','<p class="mute">Select an indexed group to search it across the manuscript. A whole panel may contain several unrelated texts. Detached rows and writing around other drawings are included for context.</p>'+lines)
}
function caption(r){
  if(!r.words)return ''
  const ms=tokens(r.words).flatMap(w=>byWord.get(+w)||[])
  return ms.length?'<div class="grid">'+occ(ms)+'<div>'+action(ms.map(m=>m.code),'Search this inscription')+
   '<p class="small">'+e(textList([r.role,r.note]))+'</p><p class="mute">'+e(ms.map(m=>m.code).join(' '))+'</p></div></div>':''
}
function drawingPage(k){
  const r=dr[k],l=lab[k]
  const alt=atlas.alt.filter(x=>tokens(x.drawings).includes(k))
  const v=atlas.linkage[k]
  const cmp='../herbal-index/index.html#compare/'+k+(r.comparison?'/'+r.comparison:'')
  return title(r.scope,drawingTitle(r))+
    '<div class="grid"><a href="'+cmp+'"><img class="pic" src="../herbal-index/views/'+k+'.jpg" alt="'+k+'"></a>'+
    '<div>'+(r.name?plantTag(r.plant)+' '+e(r.confidence):'<b>Unidentified</b>')+
    '<p class="small">'+e(r.note?r.note.replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replace(/\*/g,''):r.features)+'</p>'+
    '<div class="links">'+link(cmp,'Compare pictures')+link('../parallel/index.html#'+r.context,'Visual book')+
    link('../reading-book/index.html#'+r.scan,'Reading book')+original(r.scan)+'</div><small>Drawing area · '+e(r.box)+'</small></div></div>'+
    related(r.mentions)+(r.scope==='shared leaf'?'<div class="note">Two drawings share this leaf. The same text is shown for both. Assignment to one side is open.</div>':'')+
    (l?'<h2>Label placement · '+e(l.status)+'</h2><p>'+e(l.note)+'</p>'+caption({...l,note:''})+
     (alt.length?flip('Other possible attachments · '+alt.length,alt.map(x=>caption(x)||e(x.note)).join('')):'')+
     '<h2>Nearby vessels</h2>'+(tags('vessel',r.vessels)||'No assigned vessel.')+
     (r.alt_vessels.length?' Other arrangements '+tags('vessel',r.alt_vessels):'')+
     (v?'<p class="small">Earlier picture comparison '+tag('drawing',v.target)+' · '+e(v.grade)+'. '+e(v.similar)+' · '+e(v.different)+'</p>':''):'')+
    '<h2>Surrounding passage</h2>'+passage(r)
}
function vesselPage(k){
  const v=vessels[k]
  const labels=atlas.inscriptions.filter(r=>r.vessel===k)
  const r=tokens(v.drawings).map(id=>dr[id])
  return title(v.folio+' · '+v.profile,'Vessel '+k.slice(1))+
    '<div class="grid">'+plate(v.scan,tokens(v.box).map(Number),-1,true)+'<div><p class="lead">'+e(v.construction)+'</p><p>'+e(v.context)+'</p>'+
    '<p class="mute">'+e(v.ambiguity)+'</p><div class="links">'+original(v.scan)+link('../parallel/index.html#'+v.scan,'Book')+
    link('vessels/README.md','Vessel test')+link('vessels/search.tsv','Search table')+'</div></div></div>'+
    '<h2>Writing inside and nearby</h2>'+(labels.map(x=>caption({words:x.run,note:x.site+' · '+x.run})).join('')||'No indexed candidate here.')+
    '<h2>Associated drawings</h2><div class="cards">'+r.map(tile).join('')+'</div>'+
    Object.entries(v.alternatives).map(([name,ids])=>'<p class="small">'+e(name)+' '+tags('drawing',ids)+'</p>').join('')
}
const moreStudies={plantain:['plantain','review36','reviewrings'],poppy:['marsh','review36','first_reader','second_reader'],hook:['first_reader','review180','review36'],roots:['history2/photographs','history4/photographs'],sorrel:['sorrel'],formula:['review180','second_reader'],local:['paired_labels'],vessel:['paired_labels'],degrees:['reviewrings']}
Object.assign(moreStudies,{
  zodiac:['arc-one','arc-two','arc-three','arc-four','dignities','venus-names','parts'],
  house:['dignities','venus-houses','arc-one','arc-two','arc-three','arc-four'],
  spokes:['sets-a','sets-b','spokes-a','spokes-b','tiny-a','tiny-b','marks-a','marks-b'],
  arches:['rays-a','rays-b','left-a','left-b','ends-a','ends-b','archer-a','archer-b','stations-c'],
  wash:['tips-a','tips-b','wash-a','wash-b','stations-d','baths'],
  fiveleaf:['leaf-names','leaf-a','leaf-b','leaf-c','leaves-a','leaves-b','veins'],
  labour:['stations-a','stations-b','delivery','herbs-a','herbs-b','mixture'],
  tubers:['tubers-a','tubers-b','labels','plantain','piles'],
  powder:['powder-a','powder-b','powder-c','powder-d','powder-g','powder-h','powder-source','powder-alternate','fern-source','parts'],
  between:['powder-i','powder-j','powder-k','powder-l','powder-a','powder-b','powder-source','formulas'],
  twins:['powder-e','powder-f','powder-c','powder-d','venus'],
  ivy:['ivy-a','ivy-b','chain-history','chain-e','chain-f'],
  chain:['chain-c','chain-d','chain-e','chain-f','chain-history','chain-mixtures','paired'],
  comfrey:['inner-c','inner-d','inner-g','inner-h','inner-k','inner-l','nineteen-a','nineteen-b','nineteen-c','nineteen-d'],
  inner:['inner-a','inner-b','inner-c','inner-d','inner-e','inner-f','inner-i','inner-j','inner-k','inner-l'],
  asphodel:['seven-a','seven-b','seven-c','seven-d','seven-e','seven-f','paired'],
  pairedcups:['seven-a','seven-b','seven-c','seven-d','seven-g','seven-h','piles'],
  glands:['chain-a','chain-b','seven-a','seven-b','seven-i','seven-j','seven-k','seven-l','seven-glands','seven-scrofula'],
  equal:['pocket-a','pocket-b','doses','history1'],
  thirds:['thirds-a','thirds-b','tips-c','tips-d','venus-houses'],
  veneris:['venus-names','venus-gloss','venus-houses','calendar'],
  vervain:['venus-a','venus-b','venus-c','venus-d','cooking','venus-houses','venus-time-a','venus-time-b'],
  jupiter:['venus-a','venus-b','venus-g','venus-h','venus-e','venus-f'],
  slants:['venus-i','venus-j','venus-a','venus-b','mixture'],
  piles:['piles','space-a','space-b','herbs-a','herbs-b'],
  drinkpair:['juice-a','juice-b','plantain','paired','formulas'],
  centre:['centre-a','centre-b','line-a','line-b','turn-a'],
  series:['series-a','series-b','line-a','line-b'],
  seeds:['star-a','star-b','history1','series-a','series-b'],
  cups:['star-a','star-b','steps-a','steps-b','other-a','other-b','doses'],
  reversal:['turn-a','turn-b','shelf','grammar'],
  strawberry:['heads/leafband','heads/strawberry','heads/ungula','spacing-a','spacing-b'],
  thistle:['heads/thistle','strap1','strap2','heads/tops-a','heads/tops-b'],
  heads:['heads/tops-a','heads/tops-b','heads/comparisons-a','heads/comparisons-b'],
  local:['mixture','rowa','rowb','rowink1','rowink2','paired_labels'],
  flowerseed:['heads/ungula','marsh','shelf'],
})
Object.assign(moreStudies,{
 "crowns": [
  "heads-a2",
  "heads-b2",
  "heads-c2",
  "heads-d2",
  "twice-a",
  "twice-b",
  "heads-names-a",
  "heads-names-b",
  "double-history",
  "double-history-b",
  "double-audit",
  "fruit-a",
  "fruit-b"
 ],
 "wildginger": [
  "edge-a", "edge-b",
  "round-a",
  "round-b",
  "round-c",
  "round-d",
  "round-e",
  "round-f",
  "fruit-a",
  "fruit-b",
  "round-history",
  "double-audit"
 ],
 "coils": [
  "coil-a",
  "coil-b",
  "coil-c",
  "coil-d",
  "low-a",
  "low-b",
  "low-c",
  "low-d"
 ],
 "channel": ["pose-bf","pose-bg","pose-bj","pose-bk"],
 "spout": ["pose-bh","pose-bi","pose-bj","pose-bk","pose-bd","pose-be"],
 "outlets": ["pose-audit","pose-elements","pose-liquids","pose-waters","pose-herbs","pose-q","pose-r","pose-u","pose-v","pose-ah","pose-ai","pose-aj","pose-ak","pose-al","pose-am"],
 "nested": ["pose-m","pose-n","pose-o","pose-p","pose-s","pose-t"],
 "sprays": ["pose-e","pose-f","pose-x","pose-y","pose-z","pose-aa"],
 "refrain": ["pose-ax","pose-ay","pose-az","pose-ba","pose-bb","pose-bc"],
 "rim": ["pose-k","pose-l","pose-history"],
 "fourrows": ["pose-ap","pose-aq","pose-ar","pose-as","pose-an","pose-ao","pose-at","pose-au","pose-av","pose-aw"],
 "stock": ["stock-a","stock-b","stock-c","stock-d","stock-e","neck-i","neck-j","mixture","crowns"],
 "flank": ["stock-f","stock-g","stock-h","drop-n","drop-o","drop-e","calendar","reviewrings","baths","formulas"],
 "blades": ["crowns", "neck-history", "neck-a", "neck-b", "neck-c", "neck-d", "neck-e", "neck-f", "neck-g", "neck-h", "neck-i", "neck-j", "neck-k", "neck-l", "neck-m", "neck-n", "part-a", "part-b", "part-c", "part-d", "part-e", "part-f"],
 "drops": ["neck-history", "drop-a", "drop-b", "drop-c", "drop-d", "drop-e", "drop-f", "drop-g", "drop-h", "drop-i", "drop-j", "drop-k"],
 "leek": ["crowns", "nineteen", "drop-a", "drop-b", "drop-g", "drop-h", "drop-l", "drop-m", "drop-n", "drop-o", "drop-p", "drop-q", "drop-r", "drop-s"],
 "borage": [
  "blue-a",
  "blue-b",
  "blue-c",
  "blue-d",
  "blue-e",
  "blue-f"
 ]
})
function reading(k){
 const r=focus[k]
 const cs=r.forms.split('|').map(tokens)
 const ex=tokens(r.sites).map(x=>{
   const m=byInk.get(+x)
   const f=cs.find(q=>q.every((g,i)=>m.row[m.index+i]&&(core(g)===m.row[m.index+i].base||g==='?')))
   return site(x,f?.length||((k==='hook'&&x==='162005012')?8:undefined))
 })
 return title('Unconfirmed · '+r.status,r.title)+'<p class="lead">'+e(r.test)+'</p>'+
   '<div class="grid examples">'+ex.slice(0,3).join('')+'</div><p>'+e(r.result)+'</p>'+
   '<div class="note"><b>Competing reading</b> · '+e(r.rival)+'</div><p>'+e(r.next)+'</p>'+
   '<p class="mute">Proposed function · '+e(r.function)+'</p>'+tokens(r.plants).map(plantTag).join('')+studyLinks(r.study)+(['venus','planets','nineteen','crowns','blades','outlets'].includes(r.study)?link('venus/index.html#'+(k==='jupiter'?k+'/Jupiter':k),'Compare these photographs','pill'):'')+
   (['fiveleaf','labour'].includes(k)?link('count/plants.md','Check the plant predictions','pill'):'')+
   (['tubers','piles'].includes(k)?link('count/tubers.md','Compare the divisions and recipes','pill'):'')+
   (['spokes','arches'].includes(k)?link('count/stars.md','Compare the counts','pill'):'')+
   (k==='timing'?link('timing.md','Read the combined timing test','pill'):'')+
   (['drinkpair','reversal','neighbours'].includes(k)?link('mixture/phrase.md','Inspect both orders','pill'):'')+
   (k==='heads'||k==='local'?link('mixture/heads.md','Compare the root and flower studies','pill'):'')+
   (['centre','series','reversal'].includes(k)?link('mixture/centre.md','Check the three names','pill'):'')+
   (['series','seeds','cups'].includes(k)?link('mixture/seeds.md','Check the order of the ingredients','pill'):'')+
   (['seeds','cups'].includes(k)?link('mixture/cups.md','Count the cups','pill'):'')+
   (k==='thistle'?link('mixture/harvest.md','Inspect the seasonal prediction','pill'):'')+
   '<div class="links">'+(moreStudies[k]||[]).map(s=>link(s+'/README.md',s.replaceAll('_',' '))).join('')+'</div>'+
   (ex.length>3?flip('Further comparisons · '+(ex.length-3),'<div class="grid">'+ex.slice(3).join('')+'</div>'):'')+
   '<section id="search"></section>'
}
const studies={
  outlets:'The two arches and four repeated lines',
  'powder-source':'The childbirth powder in three languages','powder-alternate':'Other recipes with mint and wormwood','fern-source':'Three ferns and two harvests','ivy-a':'Ivy comparison A','ivy-b':'Ivy comparison B',
  'arc-one':'Three rings · First reading','arc-two':'Three rings · Second reading',
  'arc-three':'Pisces and Libra · First reading','arc-four':'Pisces and Libra · Second reading',
  dignities:'Houses, exaltations and falls',
  blades:'From a root caption to a star',
  crowns:'The two paragraphs on f101r',
  nineteen:'Two first lines and the Nineteen Herbs', 'chain-history':'Forecasts from the three herbs','chain-mixtures':'Paired juices and other wound ingredients',
  'nineteen-a':'Montpellier · The nineteen entries A','nineteen-d':'Montpellier · The nineteen entries D',
  'nineteen-b':'London · The nineteen entries B','nineteen-c':'London · The nineteen entries C',
  planets:'Seven herbs, two wheels and a gland complaint',
  'seven-glands':'Remedies for swellings in Macer and other herbals','seven-scrofula':'Five French remedies',
  'seven-a':'Montpellier H 277 · A','seven-b':'Montpellier H 277 · B','seven-c':'London · A','seven-d':'London · B',
  'seven-e':'Two root labels · A','seven-f':'Two root labels · B','seven-g':'Two adjacent rows on the wheel · A','seven-h':'Two adjacent rows on the wheel · B',
  'seven-i':'The hook and its foot · A','seven-j':'The hook and its foot · B','seven-k':'Counting the free slants · A','seven-l':'Counting the free slants · B',
  venus:'Can the plant names identify planets?', 'venus-names':'The manuscript names of Venus',
  count:'The wheel, the pool and the plant names',
  mixture:'Water lily, strawberry and thistle',
  endings:'Right-edge endings',shelf:'F083 and the poppy pages',
  results:'Findings and methods',openings:'Poppy and henbane',boundaries:'The ring beside the shaft',flowers:'Flower colours A',petals:'Flower colours B',paired:'Plantain and bistort',plantain:'New plantain predictions',marsh:'Water lily and poppy',cooking:'Cooking and fever',cough:'Cough, roots and honey',
  labels:'Ingredient placement',paired_labels:'Ordered labels',parts:'The long f102v label',sorrel:'Sorrel and the triangular sign',vessels:'Containers and their contents',
  formulas:'Reversed phrases',doses:'Numbers and measures',calendar:'Astrology and gestation',baths:'Water and reproductive medicine',grammar:'Possible connectives',
  names:'Naming across herbals',history1:'Historical plants 1–12',history2:'Historical plants 13–26',history3:'Historical plants 27–41',history4:'Historical plants 42–55',history5:'Historical plants 56–71',
  first_reader:'First reading of F212',second_reader:'Alternative F212 reading',review180:'Comparing the shaft and cup',review36:'Opening on f18v',reviewrings:'Calendar and plant readings',
  'history2/photographs':'Ingredient comparisons A','history4/photographs':'Ingredient comparisons B'
}
function studyPage(k){
 const id=k==='results'?'':k+'/'
 return title('Offline research',studies[k])+
   '<p class="lead">No meaning has yet passed independent tests. Use the records below to check the readings against the photographs.</p>'+
   '<div class="bar">'+link(id+'README.md','Read the report','pill')+
    (documents[k]?link(documents[k],'Open illustrated study','pill'):'')+
    link('../font/notes/index.html','Font reader','pill')+'</div>'+
   '<h2>Evidence tables</h2><div class="grid">'+[
   ['Working vocabulary','dictionary.tsv','Each entry links a proposed reading to its rivals, predictions and observed results.'],
   ['Search counts','search-counts.tsv','Exact, expanded, approximate, reversed and variant searches for each proposed reading.'],
   ['Ingredient lists','combinations.tsv','Historical mixtures, original terms when available, editorial glosses and links.'],
   ['Tests of ingredient order','mixture/sources.tsv','Water lily, strawberry, plantain and thistle in five additional extracts.'],
   ['Gathering by month and Moon','heads/thistle/harvest.md','Latin passages and the distinction between gathering leaves and roots.'],
   ['Companion tests','companions.tsv','Caption searches on the pages of ingredients used alongside them.'],
   ['Related forms','relative-examples.tsv','Altered openings, endings, substitutions and neighbouring groups.'],
   ['Endings and labels','edge-labels.tsv','Results after allowing a final descent at the edge of a line.'],
   ['Across a line break','carry-ink.tsv','All searches with and without the extra descent, with the two lines and any continuous matches.'],
   ['Burnet and roots','burnet-ink.tsv','Recorded and pooled shaft tips in the longer and shorter readings.'],
   ['Rows of ingredients','shelves.tsv','Each large drawing with a complete match for a caption in a vessel row.'],
   ['Reversed neighbours','poppy-near.tsv','The two poppy candidates on the same row, in either order.'],
   ['Lunar timing and remedies','timing.md','Do the proposed medical terms recur beside the proposed calendar terms?'],
   ['Timing tests','timing-tests.tsv','The same comparison across multi-line starred entries.'],
   ['Three flower heads','heads/f53v.md','Independent predictions from the drawing on f53v.'],
   ['Paired groups','opening-ink.tsv','Outer spaces and internal divisions across all regular lines.'],
   ['Blue flower tests','colour-tests.tsv','How often a four-position reading predicts blue petals or buds elsewhere.'],
   ['Interrupted lines','interruptions.tsv','Other continuations of the f3r opening.'],
   ['Drawings','drawings.tsv','Current decisions, all associated contexts and individual label links.'],
   ['Text contexts','contexts.tsv','Index by scan and panel. Open the drawing for the ordered passage.'],
   ['Historical excerpts','history.tsv','Period statements, translations, qualifications and suggested tests.'],
   ['Properties','properties.tsv','Unknown, documented, opposite or both.'],
   ['Property tests','property-transfer.tsv','Prediction and result for each expression on other large drawings.'],
   ['Exploratory screen','associations.tsv','Strongest associations per historical tag and comparison rule.'],
   ['Repeated plants','pairs.tsv','Shared expressions, locations and matched controls.'],
   ['Poppy reserve','reserve.tsv','All nominations and held-out results.'],
   ['Hooked root','hook.tsv','Every candidate after allowing an insertion, omission or change.'],
   ['Photo source records','../../index.csv','Ordinary Yale originals, dimensions, URLs and checksums.'],
   ['Historical source records','local-files.tsv','Saved files used for source comparisons and their checksums.'],
   ['Guide','../dictionary/10-review/visual/reader-guide/index.html','Illustrated definitions and contrasts.']
   ].map(([t,f,d])=>'<article><h3>'+link(f,t)+'</h3>'+e(d)+'</article>').join('')+'</div>'
}
Object.assign(documents,{cooking:'cooking/index.html',cough:'cough/index.html'})
Object.assign(moreStudies,{tier:['labels','paired_labels','endings'],ending:['shelf','labels'],poppy:[...moreStudies.poppy,'shelf','openings','crowns'],asarum:['flowers','petals','grammar','crowns'],opening:['shelf','endings']})
const records={
 reading:list(focus).map(r=>[r.slug,r.title,'Unconfirmed',null,r.forms]),
 plant:plants.map(p=>{const ds=list(dr).filter(r=>r.plant==p.plant);return [p.plant,p.working,ds.map(r=>r.folio).join(' · '),ds[0]?.id,
   atlas.names.filter(r=>r.plant==p.plant).map(r=>r.form).join(' ')+' '+ds.map(r=>r.id).join(' ')]}),
 use:list(props).map(p=>[p.property,p.property,plants.filter(r=>['attested','both'].includes(p[r.plant])).length+' working names']),
 drawing:list(dr).map(r=>[r.id,drawingTitle(r),r.name||lab[r.id]?.status||'Open',r.id,r.features]),
 vessel:list(vessels).map(r=>[r.vessel,r.vessel+' · '+r.folio,r.profile,null,r.drawings+' '+r.construction]),
 study:Object.entries(studies).map(([k,t])=>[k,t,'Report and sources'])
}
let section='',key=''
function filter(){
 const q=$('find').value.toLowerCase().trim()
 const options=records[section].filter(r=>r.join(' ').toLowerCase().includes(q))
 $('list').innerHTML=options.map(([k,a,b,img])=>'<a class="'+(k===key?'sel':'')+'" href="'+path(section,k)+'">'+(img?'<img loading="lazy" src="'+thumb(img)+'" alt="">':'')+
   '<span><b>'+e(a)+'</b><small>'+e(b)+'</small></span></a>').join('')||'<p class="card">No matches here.</p>'
 $('browse').textContent=options.length+' '+({reading:'readings',plant:'plants',use:'properties',drawing:'drawings',vessel:'vessels',study:'studies'}[section])
}
function render(){
 let [s,...pathParts]=location.hash.slice(1).split('/')
 let k=decodeURIComponent(pathParts.join('/'))
 groups.length=0
 if(s==='search'&&tokens(k).length<=60&&tokens(k).every(g=>Object.hasOwn(atlas.key,g))&&k){
   section='reading';key=''
   $('view').innerHTML=title('Whole manuscript','Find a sequence')+'<section id="search"></section>'
   configure([tokens(k)])
 }else{
   if(!Object.hasOwn(records,s)||!records[s].some(r=>r[0]===k)){s='reading';k='plantain'}
   if(s!==section){$('find').value='';$('list').scrollTop=0}
   section=s;key=k
   $('view').innerHTML=({reading,plant:plantPage,use:usePage,drawing:drawingPage,vessel:vesselPage,study:studyPage})[s](k)
   if(s==='reading')configure(focus[k].forms.split('|').map(tokens))
 }
 if($('lens').open)$('lens').close()
 filter()
 for(const a of document.querySelectorAll('nav a'))a.classList.toggle('active',a.hash.startsWith('#'+section+'/'))
 const sel=document.querySelector('#list .sel')
 if(sel&&innerWidth>720)sel.scrollIntoView({block:'nearest'})
 window.scrollTo(0,0)
}
document.addEventListener('click',ev=>{
 const b=ev.target.closest('button')
 if(!b)return
 if(b.dataset.i!==undefined&&+b.dataset.i>=0)inspect(+b.dataset.i)
 if(b.dataset.choose!==undefined){selected=+b.dataset.choose;refresh()}
 if(b.dataset.q){
   if($('lens').open)$('lens').close()
   location.hash=path('search',b.dataset.q)
 }
})
$('find').oninput=filter
window.addEventListener('hashchange',render)
render()

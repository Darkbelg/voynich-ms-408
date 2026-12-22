'use strict'
const $=id=>document.getElementById(id)
const esc=s=>String(s??'').replace(/[<>&"']/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[c]))
const paths={
  top:'M2 5H6V19H2ZM10 5H14V19H10ZM18 5H22V19H18Z',
  compare:'M3 4H10V20H3ZM14 4H21V20H14Z',map:'M3 5L9 3L15 5L21 3V19L15 21L9 19L3 21ZM9 3V19M15 5V21',
  save:'M6 3H18V21L12 17L6 21Z', info:'M12 21A9 9 0 1 1 12 3A9 9 0 1 1 12 21ZM12 11V16M12 7V8',
  search:'M18 10.5A7.5 7.5 0 1 1 3 10.5A7.5 7.5 0 1 1 18 10.5ZM16 16L21 21',
  filter:'M3 7H8M12 7H21M3 17H13M17 17H21M8 5H12V9H8ZM13 15H17V19H13Z',
  prev:'M15 5L8 12L15 19',next:'M9 5L16 12L9 19',close:'M5 5L19 19M5 19L19 5',
  expand:'M3 9V3H9M15 3H21V9M21 15V21H15M3 15V21H9',
  source:'M5 5H12M5 5V19H19V12M13 3H21V11M21 3L11 13',
  eye:'M2 12Q12 -3 22 12Q12 27 2 12ZM15 12A3 3 0 1 1 9 12A3 3 0 1 1 15 12Z',
  grid:'M3 3H10V10H3ZM14 3H21V10H14ZM3 14H10V21H3ZM14 14H21V21H14Z',
  note:'M15 5L19 9M4 20L5 15L17 3Q19 1 22 5L9 18Z',
  pin:'M19 11A7 7 0 1 1 5 11A7 7 0 1 1 19 11ZM12 2V6M12 16V21M2 11H7M17 11H22',
  check:'M4 12L10 18L21 6',download:'M12 3V15M7 10L12 15L17 10M4 15V21H20V15',
  leaf:'M4 21L16 9M6 19C0 3 16 7 21 3C22 14 17 22 6 19Z',plus:'M4 12H20M12 4V20',minus:'M4 12H20'
}
const icon=(k,s=17,fill=false)=>`<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="${fill?'currentColor':'none'}" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${paths[k]}"/></svg>`
const control=(cmd,ico,label,data='',cls='icon')=>`<button type="button" class="${cls}" data-do="${cmd}" data-id="${esc(data)}" aria-label="${esc(label)}" title="${esc(label)}">${icon(ico)}</button>`
const option=(v,label,active)=>`<option value="${esc(v)}" ${v===active?'selected':''}>${esc(label)}</option>`
const fmt=e=>e.folio+(e.pos==='whole'||e.pos.startsWith('#')?'':' · '+e.pos)
const title=e=>e.id.startsWith('H')?fmt(e):e.folio+' · #'+e.id
const tile=e=>'tiles/'+e.id+'.jpg'
const plate=n=>'../parallel/plates/'+String(n).padStart(3,'0')+'.jpg'
const pairKey=()=>x.id+'/'+y.id
const pinned=new Set(Object.keys(atlas.points).map(k=>k.split('/')[0]))
const saveKey=()=>selectPart(x,y.id)===organ?pairKey():pairURL(x.id,y.id,'features',organ).slice(1)
function marked(){
  const all=atlas.points[pairKey()]||[],c=suggestion(y)
  if(!c||full)return all
  const inBox=([l,t,r,b],u,v)=>u>=l&&u<=r&&v>=t&&v<=b
  return all.filter(p=>inBox(partSet().box,p[3],p[4])&&inBox(c.box,p[5],p[6]))
}
const organTitle={base:'Base',blade:'Foliage',head:'Upper structures'}
const pages=[...new Set(small.map(e=>e.n))],folios=[...new Set(small.map(e=>e.folio))]
const storage='ms408-visualize-roots-v1'
let saved={},persist=true
try{saved=JSON.parse(localStorage.getItem(storage)||'{}')}catch{persist=false}
const jsonBackup=createJSONBackup()
let x,y,view,tab='features',full=false,showMarks=true,mark=0,mode='readers',focusPart='all',colour=false,activeFeature='',mapPage=175,results=[],filtered=[],notice
const levelTitle={short:'Two-way shortlist',both:'Two-way lead',one:'One-way lead',prior:'Earlier proposal',foil:'Earlier contrast'}
function msg(t){$('toast').hidden=false;$('toast').textContent=t;clearTimeout(notice);notice=setTimeout(()=>$('toast').hidden=true,3200)}
function storeSaved(t){
  indexMatches()
  try{localStorage.setItem(storage,JSON.stringify(saved))}catch{persist=false}
  msg(persist?t:'Kept for this session only. Export to retain your decisions.')
  nav()
  jsonBackup.save()
}
function nav(){
  $('nav').innerHTML=[['top','Top 5'],['compare','Compare'],['names','Plant names'],['map','Folio map'],['save','Saved']].map(([key,label])=>
    `<button data-do="${key==='names'?'nameIndex':key}" class="${view===key?'current':''}" ${view===key?'aria-current="page"':''}>${icon(key==='names'?'leaf':key)}${label}${key==='save'?' <span class="badge">'+Object.keys(saved).length+'</span>':''}</button>`).join('')
}
function match(e,q){
  const labels=Object.entries(comparisons[e.id]||{}).map(([p,a])=>partNames[p]+' '+a.visible)
  const words=[e.id,e.folio,e.note,...labels,...e.flora,...e.base,...e.blade,...e.head,nameSearch[e.id]||''].join(' ').toLowerCase()
  return q.trim().toLowerCase().replace(/^folio\s*/,'f').split(/\s+/).every(t=>
    /^#?\d+$/.test(t)?e.id===t.replace('#','')||e.folio.slice(1)===t:/^f?\d+[rv]\d*$/.test(t)?e.folio.startsWith('f'+t.replace(/^f/,'')):words.includes(t))
}
// Derive drawing status from existing pair keys, including separate saves for different parts.
const isMatch=item=>item?.state==='Keep for review'||item?.state==='Plausible'
function savedPairs(){
  return Object.entries(saved).map(([id,item])=>{
    const [a,b,,p]=id.split('/')
    return {id,item,drawing:entries[a],plant:entries[b],part:selectPart(entries[a],b,p)}
  })
}
let matchFilter='todo'
const matchesByDrawing=new Map()
const matchesFor=e=>matchesByDrawing.get(e.id)||[]
function indexMatches(){
  matchesByDrawing.clear()
  for(const pair of savedPairs()){
    if(!isMatch(pair.item))continue
    const id=pair.drawing.id
    if(!matchesByDrawing.has(id))matchesByDrawing.set(id,[])
    matchesByDrawing.get(id).push(pair)
  }
}
function matchStrip(){
  const pairs=matchesFor(x)
  if(!pairs.length)return ''
  return `<div class="match-strip drawing-matches">
    <strong>${icon('check',16)} Saved match${pairs.length>1?'es':''}</strong>
    ${pairs.map(({id,plant,part})=>`<a href="#${id}">${fmt(plant)} · ${partNames[part]}</a>`).join('')}
    ${matchFilter==='todo'&&filtered.length?`<button class="text" data-do="next">Next unmatched ${icon('next',15)}</button>`:''}
  </div>`
}
const matchesLabel=pairs=>pairs.length?'Saved match · '+pairs.map(r=>fmt(r.plant)+' · '+partNames[r.part]).join(', '):''
const focusRoot=()=>!full&&(focusPart==='base'||(organ==='root'&&focusPart==='all'))&&x.base.length>0&&focusPart!=='blade'&&focusPart!=='head'&&
  (focusPart==='base'||(!x.blade.length&&!x.head.length)||x.basebox[3]-x.basebox[1]>62)
function thumb(e,focus=false){
  const [l,t,r,b]=focus&&e.basebox?e.basebox:[0,0,100,100]
  const [a,c,d,f]=e.box,ar=(d-a)/(f-c)
  const target=e.id.startsWith('H')?1.55:1.05
  const factor=Math.min(100/(r-l),100*ar/(target*(b-t)))
  const w=100*factor
  const h=w/ar*target
  const pos=(len,mid)=>len<100?(100-len)/2:Math.min(0,Math.max(100-len,50-mid*len/100))
  return `<span class="thumbcrop" style="aspect-ratio:${target}"><img loading="lazy" decoding="async" src="${tile(e)}" alt="" style="width:${w}%;height:${h}%;left:${pos(w,(l+r)/2)}%;top:${pos(h,(t+b)/2)}%"></span>`
}
const rankedGallery=()=>$('drawingOrder').value==='score'
const galleryPart=e=>matchesFor(e)[0]?.part||(rankedGallery()?closestMatch[e.id].part:mainPart(e))
function openDrawing(e){
  const p=galleryPart(e)
  openTop(e.id,p===mainPart(e)?null:p)
}
function drawingTile(e){
  const {score,part}=closestMatch[e.id]
  const ranked=rankedGallery(),pin=pinned.has(e.id)
  const matches=matchesFor(e)
  if(matches.length){
    const info=`Drawing ${e.id} on ${e.folio} · ${matchesLabel(matches)}`
    const plants=[...new Set(matches.map(r=>r.plant))]
    return `<button data-do="small" data-id="${e.id}" aria-label="${info}" title="${info}&#10;${esc(e.note)}" class="tile matched ${x===e?'active':''}">
      ${thumb(e)}<span class="star">${icon('check',13)}</span>
      <span class="label">#${e.id} <small>${e.folio}</small></span>
      <span class="tile-match">${icon('check',13)} ${plants[0].folio}${plants.length>1?' +'+(plants.length-1):''}</span>
    </button>`
  }
  const info=ranked?` · ${partNames[part]} · ${score}/10`:''
  const label=`Drawing ${e.id} on ${e.folio}${info}`
  return `<button data-do="small" data-id="${e.id}" aria-label="${label}" title="${label}&#10;${esc(e.note)}" class="tile ${x===e?'active':''}">
    ${thumb(e)}
    ${pin&&ranked?'<span class="tile-pin">'+icon('pin',13)+'</span>':''}
    <span class="label">#${e.id}${ranked?`<span class="tile-score">${score}<small>/10</small></span>`:pin?icon('pin',14):''}</span>
    ${ranked?`<span class="tile-part"><span>${e.folio}</span><span>${esc(partNames[part])}</span></span>`:''}
  </button>`
}
function updatePager(){
  if(view!=='top'&&view!=='compare')return
  const disabled=!filtered.length||(filtered.length===1&&filtered[0]===x)
  for(const b of document.querySelectorAll('.pager button'))b.disabled=disabled
}
const acceptsStatus=e=>matchFilter==='all'||matchesByDrawing.has(e.id)===(matchFilter==='matched')
function drawGallery(reveal=false){
  const q=$('query').value,fol=$('folio').value
  const drawings=rankedGallery()?closestFirst:small
  const visible=drawings.filter(e=>(!fol||e.folio===fol)&&match(e,q)&&(!$('baseOnly').checked||e.base.length)&&(!$('pointOnly').checked||pinned.has(e.id))&&(!$('testOnly').checked||atlas.judgments[e.id]))
  filtered=visible.filter(acceptsStatus)
  $('matchedCount').textContent=matchesByDrawing.size
  for(const b of $('matchFilter').querySelectorAll('button')){
    b.classList.toggle('on',b.dataset.id===matchFilter)
    b.setAttribute('aria-pressed',String(b.dataset.id===matchFilter))
  }
  $('total').textContent=filtered.length+' / '+small.length
  $('filters').classList.toggle('on',!$('options').hidden||['baseOnly','pointOnly','testOnly'].some(k=>$(k).checked))
  const grid=items=>`<div class="thumbs">${items.map(drawingTile).join('')}</div>`
  $('gallery').classList.toggle('ranked',rankedGallery())
  if(!filtered.length&&visible.length){
    const todo=matchFilter==='todo'
    $('gallery').innerHTML=`<div class="empty">${todo?'All drawings in this selection have a saved match.':'No saved matches in this selection.'}<br><button class="text" data-do="matchFilter" data-id="${todo?'matched':'todo'}">${todo?'Show matched drawings':'Show drawings to match'}</button></div>`
  }else if(!filtered.length)$('gallery').innerHTML='<div class="empty">No drawings found.<br><button data-do="reset" class="text">Clear filters</button></div>'
  else if(rankedGallery())$('gallery').innerHTML=grid(filtered)
  else $('gallery').innerHTML=folios.map(f=>{
    const items=filtered.filter(e=>e.folio===f)
    if(!items.length)return ''
    return `<h3><button data-do="map" data-id="${items[0].n}">${f} ${icon('map',14)}</button><small>${items.length}</small></h3>${grid(items)}`
  }).join('')
  updatePager()
  const strip=document.querySelector('.drawing-matches')
  if(strip)strip.outerHTML=matchStrip()
  if(reveal){
    const sel=$('gallery').querySelector('.active'),g=$('gallery')
    if(sel){
      const offset=sel.getBoundingClientRect().top-g.getBoundingClientRect().top
      if(offset<0||offset+sel.offsetHeight>g.clientHeight)g.scrollTop+=offset-(g.clientHeight-sel.offsetHeight)/2
    }
  }
  return visible.includes(x)
}
function resetFilter(){
  $('query').value='';$('folio').value=''
  for(const id of ['baseOnly','pointOnly','testOnly'])$(id).checked=false
  drawGallery(true)
}
function order(){
  results=ranked(x,mode,focusPart,colour)
  if(activeFeature)results.sort((a,b)=>+allTags(b.y).includes(activeFeature)-+allTags(a.y).includes(activeFeature))
}
function choose(id,h='',section='features'){
  if(!h && mode==='readers'&&!id.startsWith('H')){
    const leads=ranked(entries[id]);if(!leads[0].tier && !leads[0].score)msg('No ranked match. Browse all plants to compare.')
  }
  const dest=h?pairURL(id,h,section,id===x.id?organ:mainPart(entries[id])):'#'+id
  if(location.hash===dest)route()
  else location.hash=dest
}
function route(){
  if($('modal').open)$('modal').close()
  document.body.classList.remove('drawer')
  let [i,j,t,p]=location.hash.slice(1).split('/')
  if(!x){x=closestFirst[0];organ=galleryPart(x);y=entries[best(x,organ)];drawGallery(true)}
  view=!i||i==='top'?'top':i==='map'?'map':i==='names'?'names':i==='saved'?'save':'compare'
  if(view==='names'){
    y=large.find(e=>e.id===j)||large[0]
    x=small.find(e=>e.id===t)||small.find(e=>hitParts(e,y.id).length)||x
    organ=selectPart(x,y.id,p)
    activeFeature='';focusPart='all';tab='features';full=false
    if(!drawGallery(true))resetFilter()
    namesView()
  }else if(view==='top'){
    if(!j&&!filtered.length&&matchesByDrawing.size===small.length){location.hash='saved';return}
    if(!j){j=filtered[0]?.id||closestFirst[0].id;t=galleryPart(entries[j])}
    x=small.find(e=>e.id===j)||closestFirst[0]
    organ=hasPart(x,t)?t:mainPart(x)
    y=entries[best(x,organ)]
    activeFeature='';focusPart='all';full=false;tab='features'
    const url=topURL(x.id,hasPart(x,t)?t:null)
    if(location.hash!==url)history.replaceState(null,'',url)
    if(!drawGallery(true))resetFilter()
    topView()
  }else if(view==='compare'){
    const next=small.find(e=>e.id===i)||closestFirst[0]
    if(x!==next){activeFeature='';focusPart='all';full=false}
    x=next
    organ=selectPart(x,j,p)
    order()
    y=large.find(e=>e.id===j)||entries[best(x,organ)]
    mark=0
    tab=['features','botany','readers','writing'].includes(t)?t:'features'
    if(!marked().length&&tab==='features'&&!t)tab='botany'
    if(i!==x.id||y.id!==j)history.replaceState(null,'',pairURL(x.id,y.id,tab,organ))
    document.title=title(x)+' × '+fmt(y)+' · Visualize Roots'
    if(!drawGallery(true))resetFilter()
    compareView()
  }else if(view==='map'){
    mapPage=pages.includes(+j)?+j:(x?.n||175)
    mapView()
  }else savedView()
  nav();window.scrollTo(0,0)
}


function book(e,ink=''){
  const p=atlas.pages[e.n],cx=(e.box[0]+e.box[2])/2
  return '../parallel/index.html#'+e.n+'/'+(p.splits.length?1+p.splits.filter(u=>u<cx).length:0)+(ink?'/'+ink:'')
}
function foot(e){
  const page=atlas.pages[e.n]
  return `<div class="sourceline"><strong>${title(e)}</strong> <span>Scan ${e.n} · ${e.box.join(', ')}</span><a href="${book(e)}" target="_blank">Visual book</a><a href="${page.file}">Local TIFF</a><a href="${page.url}">Yale ↗</a></div>`
}
const switcher=(items,current,cmd)=>`<div class="seg">${items.map(([k,label])=>`<button data-do="${cmd}" data-id="${k}" class="${current===k?'on':''}" aria-pressed="${current===k}">${label}</button>`).join('')}</div>`
function photos(e,side){
  return `<article><div class="overline"><strong>${fmt(e)}</strong><span class="eyebrow">${side?'Large plant':'Small drawing'}</span><button class="text" data-do="context" data-id="${e.id}">${icon('map',15)} Page context</button></div>
    <div class="photo" id="photo${side}"><button data-do="zoom" data-id="${e.id}" class="surface" aria-label="Enlarge ${title(e)}"><canvas></canvas></button>${control('zoom','expand','Enlarge '+title(e),e.id,'icon expand')}</div>
    </article>`
}
function compareView(){
  $('stage').innerHTML=`<div class="top">
  <div class="tools">${control('browse','grid','Find drawing','','icon phone')}<h1>Drawing #${x.id}</h1>
   <span class="pager">${control('prev','prev','Previous drawing')+control('next','next','Next drawing')}</span></div>
   <div class="tools">${switcher([['detail','Detail'],['full','Full drawing']],full?'full':'detail','view')}
    ${control('note','note','Record your judgment')}
    <button class="btn ${saved[saveKey()]?'on':'primary'}" data-do="bookmark">${icon('save',16,!!saved[saveKey()])} ${saved[saveKey()]?'Saved':'Save pair'}</button>
   </div></div>
  ${matchStrip()}
  ${rankedLinks()}
  <div class="twins">${photos(x,0)}${photos(y,1)}</div>
  <div class="pair-names">${nameBox(y,true)}</div>
  ${suggestion(y)?`<p class="pair-observation"><b>${partNames[organ]}${partSet().low?' (uncertain)':''} · ${suggestion(y).score}/10</b> ${esc(suggestion(y).text)} <small>${scoreText(suggestion(y))}</small></p>`:''}
  <section class="panel"><div class="tabs" id="tabs"></div><div id="details"></div></section>
  <section class="candidates"><div class="row"><h2>More plants</h2><div class="tools">
  <select id="sort" aria-label="Order candidates">${option('readers','Earlier choices',mode)}${option('tags','Feature matches',mode)}</select>
  <button class="text" data-do="all">All 134 ${icon('next',15)}</button></div></div>
  <div id="criteria"></div><div id="ribbon" class="ribbon"></div></section>
  <div class="sourceline"><a href="botanical-index.tsv" download>Download botanical index</a><a href="pairs.tsv" download>Download comparisons</a></div><details><summary>Sources and scan coordinates</summary>${foot(x)+foot(y)}</details>`
  updatePager()
  $('sort').onchange=ev=>{mode=ev.target.value;activeFeature='';focusPart='all';colour=false;order();listCandidates();drawPhotos()}
  updateDetails();listCandidates();drawPhotos()
}
const extent=(e,b)=>{const [l,t,r,d]=e.box;return b.map((num,j)=>j%2?t+(d-t)*num/100:l+(r-l)*num/100)}
function cropBox(e,side){
  if(full)return e.box
  let b=focusRoot()&&e.basebox?[...e.basebox]:[0,0,100,100]
  if(highlight(e))b=highlight(e).box.map((n,j)=>n+(j<2?-3:3))
  if(showMarks) for(const p of marked()){
    const u=p[3+side*2],v=p[4+side*2]
    b=[Math.min(b[0],u-3),Math.min(b[1],v-3),Math.max(b[2],u+3),Math.max(b[3],v+3)]
  }
  return extent(e,b)
}
// Rectangles use original pixels. Scale equally on both axes, never stretch a root.
function renderPhoto(e,side){
  const area=$('photo'+side)
  if(!area)return
  const cv=area.querySelector('canvas'),pw=area.clientWidth,ph=area.clientHeight
  const p=atlas.pages[e.n],target=cropBox(e,side)
  const [l,t,r,d]=target,scale=Math.min(pw/(r-l),ph/(d-t))*(full?1:.94)
  const left=(l+r)/2-pw/(2*scale),top=(t+d)/2-ph/(2*scale)
  area.querySelectorAll('.pin,.match-ring').forEach(el=>el.remove())
  area.insertAdjacentHTML('beforeend',ringHTML(e,-left*scale,-top*scale,scale))
  const image=new Image(),stamp=String(Math.random())
  cv.dataset.stamp=stamp
  image.onload=()=>{
    if(!cv.isConnected||cv.dataset.stamp!==stamp)return
    const ratio=Math.max(1.5,devicePixelRatio)
    cv.width=pw*ratio;cv.height=ph*ratio
    const ctx=cv.getContext('2d')
    ctx.scale(ratio,ratio)
    ctx.imageSmoothingQuality='high'
    ctx.fillStyle='#ded1bb';ctx.fillRect(0,0,pw,ph)
    const source=image.dataset.fallback?e.box:[0,0,p.w,p.h]
    const ox=(source[0]-left)*scale,oy=(source[1]-top)*scale
    const iw=(source[2]-source[0])*scale,ih=(source[3]-source[1])*scale
    if(full){
      ctx.drawImage(image,...(image.dataset.fallback?[0,0,image.naturalWidth,image.naturalHeight]:[l,t,r-l,d-t]),(pw-(r-l)*scale)/2,(ph-(d-t)*scale)/2,(r-l)*scale,(d-t)*scale)
    }else ctx.drawImage(image,ox,oy,iw,ih)
    // Keep the surroundings visible but quiet where tall or narrow examples need extra width.
    const a=(l-left)*scale,b=(t-top)*scale
    if(!full&&(a>pw*.12||b>ph*.12)){
      ctx.beginPath();ctx.rect(0,0,pw,ph)
      ctx.roundRect(Math.max(0,a-7),Math.max(0,b-7),pw-2*Math.max(0,a-7),ph-2*Math.max(0,b-7),4)
      ctx.fillStyle='rgba(242,235,215,.48)';ctx.fill('evenodd')
    }
    cv.dataset.ready='true'
  }
  image.onerror=()=>{if(!image.dataset.fallback){image.dataset.fallback=1;image.src=tile(e)}}
  image.src=plate(e.n)
  const placed=[]
  if(showMarks)marked().forEach((p,i)=>{
    const [u,v]=extent(e,[p[3+2*side],p[4+2*side]])
    const a=(u-left)*scale,b=(v-top)*scale
    const btn=document.createElement('button')
    btn.className='pin '+p[0]+(i===mark?' active':'')
    btn.style.left=Math.max(13,Math.min(pw-13,a))+'px'
    const offset=innerWidth<=735?22:25
    const above=b-offset,below=b+offset
    const clashes=py=>placed.some(([x,y])=>Math.abs(x-a)<28&&Math.abs(y-py)<28)
    const upper=below>ph-15||(above>=15&&!clashes(above)&&!(b>ph*.71&&a<pw-50&&!clashes(below)))
    btn.classList.add(upper?'above':'below')
    btn.style.top=(upper?above:below)+'px'
    placed.push([a,upper?above:below])
    btn.textContent=i+1;btn.title=p[1];btn.setAttribute('aria-label',(i+1)+' · '+p[1]);btn.dataset.do='point';btn.dataset.id=i
    area.append(btn)
  })
}
function drawPhotos(){if(view==='compare'){renderPhoto(x,0);renderPhoto(y,1)}}
let resize
window.addEventListener('resize',()=>{clearTimeout(resize);resize=setTimeout(()=>view==='map'?layoutLabels():drawPhotos(),110)})
function candidateCard(item){
  const e=item.y,org=focusRoot()&&e.basebox&&$('sortPlants')?.value!=='folio'
  const badge=atlas.points[x.id+'/'+e.id]?icon('pin',14):''
  const words=plantRecords[e.id].atlas.slice(0,3)
  return `<button data-do="plant" data-id="${e.id}" class="tile ${y===e?'active':''}" aria-pressed="${y===e}" title="${esc(fmt(e)+' · '+words.map(c=>c.common+' ('+c.latin+')').join(' · '))}">${thumb(e,org)}<span class="label">${fmt(e)} ${badge||'<small>'+esc(e.id)+'</small>'}</span><span class="tile-names">${words.map((c,i)=>`<span>${i+1} · ${esc(c.common)}</span>`).join('')}</span></button>`
}
function listCandidates(){
  const label=activeFeature?activeFeature.split('/').join(' · '):''
  $('criteria').innerHTML=mode==='tags'?`<div class="bar" style="margin-bottom:13px">
    ${switcher([['all','All parts'],...organs.filter(k=>x[k].length).map(k=>[k,organTitle[k]])],focusPart,'part')}
    <label class="small"><input type="checkbox" id="pigment" ${colour?'checked':''}> Include colour</label>
    ${label?`<button class="chip" data-do="clearfeature">${label} ×</button>`:''}
    <span class="small">${results.filter(m=>m.score>0).length} with shared traits</span></div>`:''
  if($('pigment'))$('pigment').onchange=ev=>{colour=ev.target.checked;order();listCandidates()}
  if(mode==='readers'&&!results[0].tier)$('criteria').innerHTML='<div class="tagline">No positive lead from the two earlier searches. Showing feature matches for inspection.</div>'
  const annotated=Object.keys(atlas.points).filter(k=>k.startsWith(x.id+'/')).map(k=>entries[k.split('/')[1]])
  const hidden=annotated.filter(e=>!results.slice(0,6).some(m=>m.y===e))
  if(hidden.length)$('criteria').insertAdjacentHTML('beforeend','<div class="tagline">Also annotated · '+hidden.map(e=>'<button class="text" data-do="plant" data-id="'+e.id+'">'+fmt(e)+'</button>').join(' · ')+'</div>')
  $('ribbon').innerHTML=results.slice(0,6).map(candidateCard).join('')
}
function chips(e,k,other){
  return e[k].map(tag=>{
    const ref=k+'/'+tag
    return `<button class="chip ${other[k].includes(tag)?'':'only'} ${activeFeature===ref?'selected':''}" data-do="feature" data-id="${ref}" title="Find large plants with this feature">${tag}</button>`
  }).join('')
}
function tagDetails(){
  return `<p class="small">Green marks a feature recorded on both drawings. Select any term to find other plants with that feature.</p><div class="notegrid" style="margin-top:12px">${[x,y].map((e,i)=>`<div><h3>${title(e)}</h3><p>${esc(e.note)}</p>${organs.filter(k=>e[k].length).map(k=>`<div class="legend" style="margin-top:10px"><strong class="small">${organTitle[k]}</strong>${chips(e,k,i?x:y)}</div>`).join('')}</div>`).join('')}</div>`
}
function features(){
  if(!marked().length)return tagDetails()
  return `<div class="legend">${marked().map(([kind,t],i)=>`<button class="pick ${kind} ${mark===i?'on':''}" data-do="point" data-id="${i}"><b>${i+1}</b>${esc(t)}</button>`).join('')}</div>
   <p class="observation"><strong>${marked()[mark][0]==='different'?'Difference':'Shared detail'}.</strong> ${esc(marked()[mark][2])}</p>
   <details><summary>All recorded features</summary>${tagDetails()}</details>`
}
function botany(){
  return `<div class="notegrid">${[x,y].map(e=>`<div><h3>${title(e)}</h3>${e.flora.map((s,i)=>s?`<p class="${i===3?'sub':''}"><strong>${['Base','Foliage','Upper structures','Uncertain'][i]}</strong> · ${termText(s)}</p>`:'').join('')}</div>`).join('')}</div><div id="meaning" class="definition" hidden></div>
    <div class="bar" style="margin-top:14px"><button class="text" data-do="glossary">${icon('leaf')} Botanical glossary</button><small>Choose an underlined term for its meaning.</small></div>`
}
function readers(){
  const edge=atlas.prior[x.id]?.[y.id],trial=atlas.judgments[x.id]
  return `<div class="notegrid"><div><h3>Earlier comparisons</h3>${edge?`<p><b>${levelTitle[edge.level]||'Prior record'}</b></p>`+edge.voices.map(([v,g,k,a,b])=>`<p><small>${esc(v)} · ${esc(k)} · ${g}</small>${esc(a)}<br><span style="color:var(--rust)">${esc(b)}</span></p>`).join(''):'<p>No earlier judgment on this pair.</p>'}</div>
    <div><h3>Blind comparison</h3>${trial?'<p class="small">Two readers saw the same four alternatives without names or rankings.</p>'+trial.map(([id,h,reason])=>`<p><strong>Reader ${id.toUpperCase()}</strong> · ${entries[h]?`<button class="text" data-do="plant" data-id="${h}">${fmt(entries[h])} ↗</button>`:'No choice'}<br>${esc(reason)}</p>`).join('')+`<p><a href="trial/${atlas.tests[x.id]}.jpg">See the four pictures</a></p>`:'<p>This drawing was outside the 16 comparison sets.</p>'}</div></div>`
}


function runCard(e,run,box){
  const b=run?.box||box
  return `<canvas class="writing" data-scan="${e.n}" data-box="${b.join(',')}" aria-label="Inscription on ${e.folio}"></canvas>
  ${run?`<div class="symbols">${run.signs.map(([sig,code,id,t])=>`<a class="${t||sig==='?'?'doubt':''}" target="_blank" title="Ink ${id}${t?' · tentative':''}" href="${book(e,id)}">${t?'['+sig+']':sig}<small>${code}</small></a>`).join('')}</div>
  <p class="small"><a target="_blank" href="${book(e,run.ink)}">Ink ${run.ink} ↗</a> · ${run.strict?'Firm outer spaces':'Doubtful outer space'}</p>`:''}`
}
function writing(){
  const ink=atlas.ink[x.id],hits=ink.hits[y.id]||[],other=Object.keys(ink.hits).filter(k=>k!==y.id)
  const clean=ink.runs.length===1&&ink.runs[0].signs.every(m=>m[0]!=='?'&&!m[3])
  const label={uncertain:'Uncertain placement',clear:'Proposed placement',none:'No separate label'}[ink.place]
  return `<div class="notegrid"><div><h3>${x.folio} · ${label}</h3>
    ${ink.runs.length?ink.runs.map(r=>runCard(x,r)).join(''):ink.box?runCard(x,null,ink.box):''}
    <p>${esc(ink.note)}</p>
    ${x.id==='105'?`<p><b>Check the boundary.</b> The four groups also end the longer run by #103. The group beside #104 sits over the left arm of #105. Compare their placement in the <a href="check105/row.png">complete row</a>.</p>
    ${runCard(entries['103'],atlas.ink['103'].runs[0])}
    <p class="small"><a href="check105/large.png">Between the blue stalks on f47v</a> · <a href="check105/reader.md">Independent reading</a></p>`:''}</div><div><h3>${fmt(y)} · Visual book</h3>
    ${hits.length?`<p>${hits.length} identical group sequence${hits.length===1?'':'s'} in the index.</p>${hits.map(r=>runCard(y,r)).join('')}`:`<p>${clean?'No complete occurrence of the indexed group sequence in this panel.':'The placement window needs one complete, unambiguous reading for a lookup.'}</p>`}
    ${other.length?`<p>Other panels with this sequence</p><div class="legend">${other.map(h=>`<button class="chip" data-do="inkhit" data-id="${h}">${fmt(entries[h])}</button>`).join('')}</div>`:''}
    <p class="small">The search includes doubtful spaces and groups tip variants together. A repeated sequence alone cannot identify a plant.</p>
    ${x.id==='94'?'<p><a href="f99r-96v/index.html">Compare the caption with f96v</a> · Three groups recur on the last three lines. The full sequence is absent.</p>':''}
    ${x.id==='69'?'<p><a href="../grounding/f99r/ending/index.html">Check the corrected f41r ending</a></p>':''}</div></div>`
}
function drawInk(){
  for(const canvas of document.querySelectorAll('canvas.writing')){
    const [l,t,r,b]=canvas.dataset.box.split(',').map(Number),img=new Image()
    img.onload=()=>{
      canvas.width=r-l+30;canvas.height=b-t+24
      canvas.getContext('2d').drawImage(img,15-l,12-t)
    }
    img.src=plate(canvas.dataset.scan)
  }
}
function updateDetails(){
  const names={features:'Features',botany:'Botanical notes',readers:'Readers',writing:'Writing'}
  $('tabs').innerHTML=Object.entries(names).map(([id,name])=>`<button data-do="tab" data-id="${id}" aria-pressed="${id===tab}" class="${id===tab?'active':''}">${name}</button>`).join('')+
    (marked().length?`<button class="toggle" data-do="markers">${icon('pin',16)} ${showMarks?'Hide points':'Show points'}</button>`:'')
  $('details').innerHTML=({features,botany,readers,writing})[tab]()
  if(tab==='writing')drawInk()
}
function modal(title,body,wide=false){
  $('modal').classList.toggle('wide',wide)
  $('inside').innerHTML=`<div class="row"><h2>${esc(title)}</h2>${control('close','close','Close dialog')}</div>${body}`
  if(!$('modal').open)$('modal').showModal()
  $('modal').scrollTop=0
}
function showAll(){
  const feature=activeFeature?activeFeature.split('/')[1]:''
  modal('Large plants',`<div class="pad"><div class="row"><div class="search">${icon('search')}<input id="findPlant" type="search" placeholder="Name, folio, feature or ID" aria-label="Find a large plant"></div>
  <div class="tools"><select id="sortPlants" aria-label="Sort large plants">${option('readers','Earlier choices',mode)}${option('tags','Feature matches',mode)}${option('folio','Manuscript order',mode)}</select></div>
  <span class="counter" id="amount"></span></div>
  ${feature?`<div style="margin-top:9px"><label><input id="limit" type="checkbox" checked> Only plants with ${esc(activeFeature.replace('/',' · '))}</label></div>`:''}
  <div id="results" class="grid"></div><small>Three atlas suggestions per plant. Search also includes researchers’ proposals. Select a plant to ${view==='names'?'view its names':'compare it'}. <a href="plant-names.tsv" download>Download the atlas names</a></small></div>`,true)
  if(!feature)$('sortPlants').value='folio'
  function show(){
    const sort=$('sortPlants').value,q=$('findPlant').value
    let matches=ranked(x,sort,focusPart,colour).filter(r=>match(r.y,q)&&(!$('limit')?.checked||allTags(r.y).includes(activeFeature)))
    if(sort==='folio')matches.sort((a,b)=>a.y.id.localeCompare(b.y.id))
    $('amount').textContent=matches.length+' / '+large.length
    $('results').innerHTML=matches.map(candidateCard).join('')||'<p>No plants found.</p>'
    $('results').scrollTop=0
  }
  $('sortPlants').onchange=show;$('findPlant').oninput=show
  if($('limit'))$('limit').onchange=show
  show();$('findPlant').focus()
}
function layoutLabels(){
  if(!$('map'))return
  const boxes=[]
  const regions=[...document.querySelectorAll('.region')]
  for(const button of regions){
    const tag=button.firstElementChild,rect=button.getBoundingClientRect()
    const w=tag.offsetWidth,h=tag.offsetHeight
    const far=Math.max(1,rect.width-w-3),low=Math.max(1,rect.height-h-3)
    const choices=[[1,1],[far,1],[1,low],[far,low],[1,low/2],[far,low/2]]
    const pos=choices.find(([x,y])=>boxes.every(([u,v])=>Math.abs(u-rect.x-x)>=w+2||Math.abs(v-rect.y-y)>=h+2))||choices[0]
    boxes.push([rect.x+pos[0],rect.y+pos[1]])
    tag.style.left=pos[0]+'px';tag.style.top=pos[1]+'px'
    // Keep label hit areas above neighbouring transparent rectangles.
    tag.style.zIndex=2
  }
}
function mapView(){
  const n=mapPage,p=atlas.pages[n],items=small.filter(e=>e.n===n)
  document.title='Folio map · '+p.label
  const captions={175:'f99r',176:'f99v',177:'f100r',178:'f100v and f101r',179:'f101v · first part',180:'f101v · second part and f102r',181:'f102v2',182:'f102v1'}
  $('stage').innerHTML=`<div class="top"><div class="tools">${control('browse','grid','Find drawing','','icon phone')}<h1>Folio map</h1></div>
  <div class="tools"><select id="mapSelect" aria-label="Show scan">${pages.map(i=>option(i,captions[i],n)).join('')}</select><span class="pager">${control('mapPrev','prev','Previous scan')+control('mapNext','next','Next scan')}</span></div></div>
  <div class="row"><p class="small">Select one of ${items.length} drawings to compare it with the large plants.</p><div class="tools">${control('mapZoom','plus','Enlarge map')+control('showBoxes','eye','Toggle outlines')}</div></div>
  <div class="scrollmap" style="margin-top:12px"><div class="map" id="map" style="width:100%;max-width:${Math.round(1150*p.w/p.h)}px"><img src="overview/${n}.jpg" alt="Folio ${esc(p.label)}">
  ${items.map(e=>{
    const [l,t,r,b]=e.box,pairs=matchesFor(e)
    const label='Drawing '+e.id+(pairs.length?' · '+matchesLabel(pairs):'')
    return `<button class="region ${x===e?'selected':''} ${pairs.length?'matched':''}" data-do="small" data-id="${e.id}" style="left:${l*100/p.w}%;top:${t*100/p.h}%;width:${(r-l)*100/p.w}%;height:${(b-t)*100/p.h}%" title="${label}&#10;${esc(e.note)}" aria-label="${label}"><span>${pairs.length?'✓ ':''}${e.id}</span></button>`
  }).join('')}</div></div>
  <p class="small" style="margin-top:8px">${atlas.extras.filter(z=>z.n===n).map(z=>esc(z.text)+' · '+z.box.join(', ')).join('<br>')}</p>
  <div class="sourceline">Scan ${n} · ${esc(p.label)} <a href="${p.file}">Local TIFF</a><a href="${p.url}">Yale ↗</a><a href="${book(items[0])}">Visual book</a></div>`
  $('map').querySelector('img').onload=layoutLabels
  layoutLabels()
  $('mapSelect').onchange=ev=>location.hash='map/'+ev.target.value
}
function zoom(e,context){
  const p=atlas.pages[e.n]
  modal(title(e),`<div class="zoom" id="zoom"><img alt="${esc(e.note)}" id="original"><div class="outline" id="outline"></div></div>
  <div class="zoomtools">${control('zoomOut','minus','Zoom out')}${control('zoomIn','plus','Zoom in')}
  <button class="btn" data-do="fit">Drawing</button><button class="btn" data-do="page">Full page</button><button class="btn" data-do="box">Outline</button>${highlight(e)?ringButton():''}<a href="${book(e)}" target="_blank" class="text">Visual book ↗</a></div>`,true)
  const viewport=$('zoom'),image=$('original'),outline=$('outline'),[l,t,r,b]=e.box
  let scale=1,ox=0,oy=0,drag
  function redraw(){
    const w=viewport.clientWidth,h=viewport.clientHeight
    ox=Math.max(Math.min(w-p.w*scale,0),Math.min(ox,Math.max(w-p.w*scale,0)))
    oy=Math.max(Math.min(h-p.h*scale,0),Math.min(oy,Math.max(h-p.h*scale,0)))
    if(p.w*scale<w)ox=(w-p.w*scale)/2
    if(p.h*scale<h)oy=(h-p.h*scale)/2
    image.style.cssText=`left:${ox}px;top:${oy}px;width:${p.w*scale}px;height:${p.h*scale}px`
    outline.style.cssText=`left:${ox+l*scale}px;top:${oy+t*scale}px;width:${(r-l)*scale}px;height:${(b-t)*scale}px`
    viewport.querySelector('.match-ring')?.remove()
    viewport.insertAdjacentHTML('beforeend',ringHTML(e,ox,oy,scale))
  }
  function fit(page){
    const w=viewport.clientWidth,h=viewport.clientHeight
    scale=page?Math.min(w/p.w,h/p.h):.85*Math.min(w/(r-l),h/(b-t))
    ox=w/2-(page?p.w:l+r)*scale/2;oy=h/2-(page?p.h:t+b)*scale/2
    outline.hidden=!page;redraw()
  }
  function enlarge(f,mx=viewport.clientWidth/2,my=viewport.clientHeight/2){
    const s=Math.max(.04,Math.min(14,scale*f))
    ox=mx-(mx-ox)*s/scale;oy=my-(my-oy)*s/scale;scale=s;redraw()
  }
  viewport.onwheel=ev=>{ev.preventDefault();const a=viewport.getBoundingClientRect();enlarge(ev.deltaY<0?1.18:1/1.18,ev.clientX-a.left,ev.clientY-a.top)}
  viewport.onpointerdown=ev=>{viewport.setPointerCapture(ev.pointerId);drag=[ev.clientX-ox,ev.clientY-oy]}
  viewport.onpointermove=ev=>{if(drag){ox=ev.clientX-drag[0];oy=ev.clientY-drag[1];redraw()}}
  viewport.onlostpointercapture=()=>drag=null
  for(const b of document.querySelectorAll('.zoomtools button:not(.ring-toggle)'))b.onclick=()=>({zoomOut:()=>enlarge(.75),zoomIn:()=>enlarge(1.33),fit:()=>fit(false),page:()=>fit(true),box:()=>outline.hidden=!outline.hidden})[b.dataset.do]()
  if(plantRecords[e.id])$('inside').querySelector('.zoomtools').insertAdjacentHTML('beforeend',nameBox(e,true))
  image.src=plate(e.n);fit(context)
}


function note(){
  const item=saved[saveKey()]||{}
  modal('Review '+title(x)+' and '+fmt(y),`<div class="pad">
  <label>Judgment<select id="decision">${['Keep for review','Plausible','Uncertain','Rule out'].map(k=>option(k,k,item.state)).join('')}</select></label>
  <div style="margin-top:15px"><label>Notes<textarea rows="5" id="comment" placeholder="Which detail matters? What would rule this pair out?">${esc(item.note)}</textarea></label></div>
  <p class="small">Keep for review and Plausible count as saved matches. Uncertain and Rule out keep your notes without counting as matches.</p><div class="row"><button class="text" data-do="close">Cancel</button><button class="btn primary" data-do="saveNote">Save review</button></div></div>`)
}
function captionCheck({drawing,plant}){
  const {place,runs,hits}=atlas.ink[drawing.id],found=hits[plant.id]||[]
  const run=runs.length===1?runs[0]:null
  const readable=run&&run.signs.every(([sig,,,tentative])=>sig!=='?'&&!tentative)
  const checkable=place==='clear'&&readable
  const firm=checkable&&run.strict&&found.some(r=>r.strict)
  const status=place==='none'?'No separate caption indexed':
    place!=='clear'?'Uncertain placement':!readable?'No single clear reading':
    !found.length?'No indexed repeat':firm?'Repeated with firm outer spaces':'Repeated with doubtful spacing'
  return {status,signs:readable?run.signs:null,checkable,repeat:checkable&&found.length>0,firm}
}
function writingSummary(items){
  // Two parts of the same drawing and panel are one test of the same inscription.
  const distinct=new Map()
  for(const pair of items){
    if(isMatch(pair.item))distinct.set(pair.drawing.id+'/'+pair.plant.id,pair)
  }
  if(!distinct.size)return ''
  const checks=Array.from(distinct.values(),captionCheck)
  const n=checks.filter(c=>c.checkable).length,hits=checks.filter(c=>c.repeat).length
  const firm=checks.filter(c=>c.firm).length
  return `<section class="writing-summary"><h2>Writing in your matches</h2>
    <div><span><b>${checks.length}</b> distinct pairs</span><span><b>${n}</b> with a readable caption</span>
    <span><b>${hits}</b> with a repeat</span><span><b>${firm}</b> with firm spacing on both sides</span></div>
    <p class="small">Each drawing and large panel counts once, even if you saved several parts. The index checks for the same signs in the same order. Repetition alone cannot identify a plant.</p></section>`
}
function savedWriting(pair){
  const {drawing,plant,part}=pair
  const {status,signs}=captionCheck(pair)
  const symbols=signs?`<span class="saved-symbols" title="${signs.map(s=>s[1]).join(' ')}">${signs.map(s=>s[0]).join(' ')}</span>`:''
  const link=pairURL(drawing.id,plant.id,'writing',part)
  return `<div class="saved-writing">${symbols}<span>${status}</span><a href="${link}">Check writing</a></div>`
}
function savedView(){
  document.title='Saved comparisons · Visualize Roots'
  const items=savedPairs()
  $('stage').innerHTML=`<div class="top"><div class="tools">${control('browse','grid','Find drawing','','icon phone')}<h1>Saved comparisons <span>${items.length}</span></h1></div>
    ${items.length?`<button data-do="export" class="btn">${icon('download')} Export TSV</button>`:''}</div>
    <div class="match-strip"><strong>${icon('check',16)} ${matchesByDrawing.size} of ${small.length} drawings matched</strong>
      ${matchesByDrawing.size<small.length?`<button class="text" data-do="resume">Review remaining drawings ${icon('next',15)}</button>`:''}</div>
    <p class="small">${persist?'Stored in this browser on this device.':'Session storage only. Export before closing the page.'}</p>
    <div class="bar" id="jsonBackup">${jsonBackup.controls()}</div>
    <p><a href="evidence/index.html"><strong>What the writing tells us about 28 saved comparisons</strong></a> · <a href="evidence/index.html#roots">The hooked root on f102r2</a> · <a href="evidence/index.html#all">Check each drawing</a><br><span class="small">The live count uses the original index. The illustrated review checks the placement again, including <a href="evidence/index.html#captions">two possible repeats at #84 and #175</a>.</span></p>
    <p class="small"><a href="last-pairs/index.html">Close calls · #213 and #222</a> · <a href="across/index.html">First 11 saves</a> · <a href="across/index.html#sunflower">Sunflower</a> · <a href="nightshade/index.html">Nightshade and the two plants on f102r1</a></p>
    ${writingSummary(items)}
    ${items.length?items.map(pair=>{
      const {id,drawing:a,plant:b,part:p,item:n}=pair
      return `<article class="savedrow"><img alt="" src="${tile(a)}"><img alt="" src="${tile(b)}"><div class="info"><h3><a href="#${id}">${title(a)} × ${fmt(b)} · ${partNames[p]}</a></h3>
        <strong class="small">${isMatch(n)?'✓ Saved match · ':''}${esc(n.state)}</strong><p style="overflow-wrap:anywhere">${esc(n.note)}</p>
        ${savedWriting(pair)}</div>${control('remove','close','Remove from saved',id)}</article>`
    }).join(''):'<div class="empty"><h2>No saved pairs yet</h2>Choose “Save pair” while comparing drawings. The pencil lets you add a judgment or record why you ruled a pair out.</div>'}
    <p style="margin-top:16px"><button class="btn" data-do="compare">Compare drawings</button></p>`
}
function exportNotes(){
  const safe=s=>String(s??'').replace(/[\r\t\n]/g,' ').replace(/^[=+@-]/,"'$&")
  const data=Object.entries(saved).map(([k,item])=>{
    const [a,b]=k.split('/').map(i=>entries[i])
    return [a.id,a.folio,a.box,b.id,b.folio,b.box,item.state,item.note,location.href.split('#')[0]+'#'+k].map(safe).join('\t')
  })
  const a=document.createElement('a')
  a.href=URL.createObjectURL(new Blob([['drawing\tfolio\tbox\tplant\tplant_folio\tplant_box\tjudgment\tnote\tlink',...data].join('\n')+'\n'],{type:'text/tab-separated-values'}))
  a.download='root-comparisons.tsv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
function method(){
  modal('How the comparison works',`<div class="pad">
    <h3>Start with the drawings</h3>
    <p>The map covers 172 small drawings on f99r–f102v and 134 large plant views. The atlas skips #228. The blue block at #217 has no clear plant part. Some drawings touch, cross a fold or share a boundary.</p>
    <p><b>Closest first</b> ranks the small drawings by their highest score across all parts. Select a thumbnail to open that part. Equal scores go in drawing number order. A score describes one part, so check the other parts before deciding whether the plants match. Choose <b>Folio order</b> to browse by manuscript page.</p>
    <p><b>To match</b> skips drawings with a saved candidate. <b>Matched</b> shows those drawings with the chosen folio. <b>All</b> shows both. The pencil lets you change a judgment. Only Keep for review and Plausible count as saved matches. A drawing returns to To match when its last such pair is removed or downgraded.</p>
    <p>Thirteen readers described separate batches of the ordinary Yale colour photographs. The botanical notes describe what is drawn. A swollen base by itself cannot tell us whether the artist meant a bulb, tuber or root.</p>
    <h3>Top 5</h3>
    <p>Select Roots, Leaves or Flowers &amp; fruit when several parts are visible. Green circles show the selected part. Red circles show that same kind of structure on the large plants. A second view enlarges each part. Some neighbours cross, and a pale stalk can be hard to distinguish from a root. “Part uncertain” flags a tentative assignment.</p>
    <p>Twenty AI readers shared the work. For each small part, one reader marked the area. Another saw 15 anonymous examples in shuffled order and could add alternatives from the full gallery of that part. A third scored the selected five in a new order without seeing the first scores. Even weak lists contain five choices.</p>
    <p><b>Rank 5 is the least similar of the five. Rank 1 is the closest.</b> Outline and proportions earn up to 4 points. Number, direction and attachment earn up to 3. Details such as teeth, tips or markings earn up to 3. Colour alone earns nothing. Open any score to see both assessments.</p>
    <p>The average of the two scores determines the order. Ties favour higher detail, then arrangement, then the first scorer’s preference. Below 5 means weak resemblance, 5 to 7.5 partial and 8 to 10 close. A close leaf match can come with very different roots. <a href="parts/review.md">Scoring instructions</a> · <a href="top-five.tsv" download>All comparisons</a></p>
    <h3>Proposed plant names</h3>
    <p>Every large plant shows the first three names from the project’s historical atlas. That ranking considers possible historical access and visual resemblance. The ratings above the photographs only compare drawings. Open any list for the reasons, competing suggestions and source records.</p>
    <p>The older notes come from René Zandbergen’s <a href="names/early.html">table</a>. <a href="names/garden.html">The Voynich Garden</a> supplies other attributed proposals. Researchers could share sources, and the same common name can refer to different species. None of these lists gives a reading of the writing.</p>
    <h3>Other ways to find a candidate</h3>
    <p><b>Earlier choices</b> puts the earlier two-way shortlist first, followed by two-way leads, one-way leads and remaining plants. Tags break ties. Reader A or B in a blind comparison identifies a separate reading of a four-picture test. The tests allow no choice.</p>
    <p>Of 16 four-way comparisons, both readers picked the same drawing in 11, made different choices in two and both abstained in one. In two others only one reader chose. These are exploratory judgments on the same images.</p>
    <p><b>Feature matches</b> compares every drawing to all 134 large plants. Less common features carry more weight. A visible base has double the weight of the foliage or upper structures. Colour starts off. Tags differ between readers. For example, #69 and f41r share an angled fringe in the photographs, but the independent lists have no identical shape terms.</p>
    <p>Numbered points on 24 selected pairs mark comparable details in green and differences in rust. Open Features to search individual traits. Select a photograph to pan and zoom. Click a folio in the drawing list for its map.</p>
    <h3>Keep the writing separate</h3>
    <p>The comparison order uses no text. Writing checks a proposed placement against the visual book. Of 77 earlier two-way pairs, 40 have one complete run at a clearly assigned position. Two show a repeated sequence on the proposed page. Requiring firm outer spaces on both sides leaves 36 comparisons and no matches. Names and translations remain open.</p>
    <div class="bar"><button class="text" data-do="example" data-id="105/H095/writing">#105 and f47v</button> · <button class="text" data-do="example" data-id="177/H098/writing">#177 and f49r</button> · <a href="writing.tsv" download>All 77 pairs</a></div>
    <h3>Examples</h3>
    <div class="bar"><button class="text" data-do="example" data-id="69/H080/botany">#69 · One lobe</button> · <button class="text" data-do="example" data-id="94/H134/readers">#94 · Disagreement</button> · <button class="text" data-do="example" data-id="212/H033">#212 · Several shared details</button></div>
    <div class="bar"><a href="botanical-index.tsv" download>Botanical index</a> · <a href="README.md">Study notes</a> · <a href="sources.tsv">Sources</a> · <a href="pairs.tsv" download>All 23,048 comparisons</a> · <a href="../root-to-page/report.md">Earlier study</a></div>
    <div class="bar"><button class="text" data-do="glossary">Botanical glossary</button> · <a href="../parallel/index.html#175">Visual book</a></div>
    </div>`)
}
function setTab(which){
  tab=which
  history.replaceState(null,'',pairURL(x.id,y.id,tab,organ))
  updateDetails()
}
function move(step){
  if(view==='names'){showNamePage(large[(large.indexOf(y)+step+large.length)%large.length].id);return}
  if(!['compare','top'].includes(view)||!filtered.length)return
  // Keep the current position when saving removes the open drawing from the list.
  const order=rankedGallery()?closestFirst:small
  const queue=acceptsStatus(x)?filtered:order.filter(e=>e===x||filtered.includes(e))
  const idx=queue.indexOf(x)
  const e=queue[idx<0?(step>0?0:queue.length-1):(idx+step+queue.length)%queue.length]
  if(view==='top')return openDrawing(e)
  const pair=matchesFor(e)[0]
  if(pair){location.hash='#'+pair.id;return}
  const p=galleryPart(e)
  location.hash=pairURL(e.id,best(e,p),'features',p)
}
function changeFocus(k){
  if(k!=='feature')activeFeature=''
  order();listCandidates();drawPhotos()
}
function goPair(h,t='features'){
  $('modal').close()
  choose(x.id,h,t)
}
function actions(key,id,el){
  switch(key){
  case 'compare':choose(x?.id||'212',y?.id||'H033');break
  case 'top':openTop(x.id,organ);break
  case 'small':openDrawing(entries[id]);break
  case 'organ':openTop(x.id,id);break
  case 'jump':$('rank-'+id).scrollIntoView({block:'start'});break
  case 'score':{
    const breakdown=el.closest('.proposal').querySelector('.score-breakdown')
    breakdown.open=!breakdown.open
    if(breakdown.open)breakdown.scrollIntoView({block:'nearest'})
    break
  }
  case 'rings':toggleRings();break
  case 'candidate':goPair(id,el.dataset.tab||'features');break
  case 'names':showNamePage(id);break
  case 'nameIndex':showNamePage(y.id);break
  case 'plant':if(view==='names')showNamePage(id);else goPair(id,tab);break
  case 'inkhit':goPair(id,'writing');break
  case 'prev':move(-1);break
  case 'next':move(1);break
  case 'map':location.hash='map/'+(id||x?.n||175);break
  case 'mapPrev':case 'mapNext':location.hash='map/'+pages[(pages.indexOf(mapPage)+(key==='mapNext'?1:7))%8];break
  case 'mapZoom':{
    const enlarged=$('map').classList.toggle('enlarged')
    $('map').style.width=enlarged?'max(170%,1000px)':'100%'
    $('map').style.maxWidth=enlarged?'none':Math.round(1150*atlas.pages[mapPage].w/atlas.pages[mapPage].h)+'px'
    el.innerHTML=icon(enlarged?'minus':'plus');layoutLabels()
    break
  }
  case 'showBoxes':$('map').classList.toggle('hiddenboxes');break
  case 'save':location.hash='saved';break
  case 'view':full=id==='full';mark=0;compareView();break
  case 'filters':$('options').hidden=!$('options').hidden;drawGallery();break
  case 'matchFilter':
    matchFilter=id;drawGallery();$('gallery').scrollTop=0;break
  case 'resume':
    matchFilter='todo';drawGallery()
    if(!filtered.length)resetFilter()
    if(filtered.length)openDrawing(filtered[0])
    break
  case 'reset':resetFilter();break
  case 'browse':document.body.classList.toggle('drawer');drawGallery(true);break
  case 'markers':showMarks=!showMarks;drawPhotos();updateDetails();break
  case 'point':mark=+id;showMarks=true;setTab('features');drawPhotos();break
  case 'tab':setTab(id);break
  case 'all':showAll();break
  case 'part':focusPart=id;changeFocus('part');break
  case 'feature':
    activeFeature=id;mode='tags';focusPart=id.split('/')[0]
    if(pigment.has(id.split('/')[1]))colour=true
    $('sort').value=mode;changeFocus('feature');showAll();break
  case 'clearfeature':changeFocus('clear');break
  case 'term':$('meaning').hidden=false;$('meaning').innerHTML=`<strong>${esc(id)}</strong> · ${esc(glossary[id])}`;break
  case 'glossary':modal('Botanical glossary',`<div class="pad">${Object.keys(glossary).sort().map(k=>`<p><b>${k}</b> · ${glossary[k]}</p>`).join('')}</div>`);break
  case 'zoom':case 'context':zoom(entries[id],key==='context');break
  case 'method':method();break
  case 'example':$('modal').close();location.hash=id;break
  case 'close':$('modal').close();break
  case 'export':exportNotes();break
  case 'connectJSON':return jsonBackup.connect()
  case 'disconnectJSON':return jsonBackup.disconnect()
  case 'downloadJSON':return jsonBackup.download()
  case 'note':note();break
  case 'bookmark':case 'saveNote':{
    const k=saveKey()
    if(key==='bookmark'&&saved[k]?.note){note();return}
    if(key==='bookmark'&&saved[k])delete saved[k]
    else saved[k]=key==='bookmark'?{state:'Keep for review',note:''}:{state:$('decision').value,note:$('comment').value}
    $('modal').close()
    storeSaved(isMatch(saved[k])?`Match saved · #${x.id} and ${fmt(y)}`:saved[k]?'Review saved':'Pair removed')
    drawGallery();compareView()
    break
  }
  case 'remove':{
    if(saved[id]?.note&&!confirm('Remove this saved pair and its note?'))return
    delete saved[id];storeSaved('Pair removed');drawGallery();savedView();break
  }
  }
}
indexMatches()
$('folio').innerHTML=option('','All folios','')+folios.map(f=>option(f,f)).join('')
$('query').insertAdjacentHTML('beforebegin',icon('search'))
$('method').innerHTML=icon('info')+' Method'
$('filters').innerHTML=icon('filter')
$('query').oninput=()=>{drawGallery();$('gallery').scrollTop=0}
$('folio').onchange=()=>{drawGallery();$('gallery').scrollTop=0}
$('drawingOrder').onchange=()=>{drawGallery();$('gallery').scrollTop=0}
for(const k of ['baseOnly','pointOnly','testOnly'])$(k).onchange=()=>{drawGallery();$('gallery').scrollTop=0}
document.addEventListener('click',ev=>{
  if(ev.target===$('modal')){$('modal').close();return}
  if(document.body.classList.contains('drawer')&&!ev.target.closest('aside,header,[data-do="browse"]')){document.body.classList.remove('drawer');return}
  const el=ev.target.closest('[data-do]')
  if(el)actions(el.dataset.do,el.dataset.id,el)
})
document.addEventListener('keydown',ev=>{
  if(ev.key==='Escape')document.body.classList.remove('drawer')
  if($('modal').open||ev.target.closest('select,textarea,input')||ev.altKey||ev.ctrlKey||ev.metaKey)return
  if(ev.key==='ArrowRight'||ev.key==='ArrowLeft')move(ev.key==='ArrowRight'?1:-1)
})
$('modal').onclose=()=>{$('inside').replaceChildren()}
window.addEventListener('hashchange',route)
route()
jsonBackup.start()

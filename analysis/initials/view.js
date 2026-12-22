'use strict'
const $ = id => document.getElementById(id)
const {records,stats,highlights} = gallery
const sections = {initial:'Line openings', elsewhere:'Elsewhere', uncertain:'Uncertain marks', review:'More candidates'}
const blurbs = {
  initial:'First indexed sign on a line. Some lines continue a paragraph.',
  elsewhere:'Later signs and examples in labels or diagrams. These are separate from the line-opening count.',
  uncertain:'Check for damage, ink spread or a separate mark from the illustration.',
  review:'Additional leads from the readers and intermediate arms in the book. These include ordinary forms and stray marks.'
}
const names = {dots:'Dots',stripes:'Stripes',arches:'Arches & hooks',tick:'Short stroke',arm:'Long arm',bridge:'Wide span',loops:'Extra loops',outline:'Double outline',sweep:'Long sweep',tall:'Tall stems',other:'Other mark',long:'Extension'}
const buttons = {all:'All',marked:'Dots & strokes',loops:'Loops & outlines',bridge:'Wide spans',arm:'Long arms',tall:'Tall stems',sweep:'Sweeps',first:'First row'}
const tests = {marked:['dots','tick','stripes','arches'],loops:['loops','outline'],arm:['arm','long']}
const escapeText = text => String(text).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const numbers = s => s.split(' ').map(Number)
const shortFolio = r => {
  if (r.scan===180 && r.panels==='3') return 'f102r'
  return r.folio.replace(/ \([^)]*\)/g,'').replace(' and ',' / f').replace(' 86v',' / f86v')
}
const reference = r => r.row ? 'Row '+r.row : 'Segment '+r.segment
const tags = r => r.features.split(',')
const caption = r => tags(r).map(t=>names[t]).join(' · ')
const rank = r => {
  const pos=highlights.indexOf(r.ink)
  if (pos>=0) return pos
  const priority=['tick','dots','stripes','arches','outline','loops','bridge','arm','long','sweep','tall','other']
  return 20+Math.min(...tags(r).map(t=>priority.indexOf(t)))
}
const matches = (r,k) => k==='all' || (k==='first' ? r.row==='1' : tags(r).some(t=>(tests[k]||[k]).includes(t)))
function choices(options,current,count) {
  return Object.entries(options).filter(([id])=>count(id)).map(([id,label])=>
    `<button data-id="${id}" aria-pressed="${id===current}">${label}${options===sections?` <small>${count(id)}</small>`:''}</button>`).join('')
}
let section='initial',filter='all',found=[],index=-1
function render() {
  const inSection=records.filter(r=>r.section===section)
  $('sections').innerHTML=choices(sections,section,k=>stats.sections[k])
  $('filters').innerHTML=choices(buttons,filter,k=>inSection.some(r=>matches(r,k)))
  const q=$('find').value.trim().toLowerCase().replace(/^#/,'')
  function search(r) {
    if (!q) return true
    if (/^g\d+[abumx]?$/.test(q))return [r.code,r.variant].some(t=>t.toLowerCase()===q)
    if (/^f?\d+[rv]$/.test(q))return (shortFolio(r)+' '+r.folio).toLowerCase().match(/\d+[rv]/g)?.includes(q.replace(/^f/,''))
    return [r.folio,r.ink,r.scan,r.companions,r.aliases,r.code,r.variant,r.observation,caption(r)].join(' ').toLowerCase().includes(q)
  }
  found=inSection.filter(r=>matches(r,filter)&&search(r))
  const sort=$('order').value
  if (sort==='feature')found.sort((a,b)=>rank(a)-rank(b)||b.width-a.width)
  if (sort==='width'||sort==='height')found.sort((a,b)=>b[sort]-a[sort])
  $('status').textContent=found.length+' of '+inSection.length+' · '+blurbs[section]
  $('gallery').innerHTML=found.map((r,i)=>
    `<button class="card" data-index="${i}" id="ink${r.ink}">
      <span class="photo"><img src="${r.photo}" loading="${i<10?'eager':'lazy'}" alt="Ink ${r.ink} on ${escapeText(r.folio)}"></span>
      <span class="desc"><span class="meta"><span class="folio">${escapeText(shortFolio(r))}</span><span class="ref">${reference(r)} · #${r.ink}</span></span>
      <span class="eyebrow">${caption(r)}</span>
      <span class="note">${escapeText(r.observation)}</span></span>
    </button>`).join('') || '<p class="empty">No match in this selection. Try another section or reset the filters.</p>'
}
function context(r) {
  const [a,b,c,d]=numbers(r.focus), w=c-a,h=d-b
  const width=Math.max(1020,w+710), height=Math.max(390,h+275)
  const [pw,ph]=gallery.sizes[r.scan]
  const left=Math.max(0,Math.min(pw-width,Math.round(a-(width-w)*.31)))
  const top=Math.max(0,Math.min(ph-height,Math.round((b+d-height)/2)))
  const src='../parallel/plates/'+String(r.scan).padStart(3,'0')+'.jpg'
  return `<div class="context"><div class="meta"><span class="eyebrow">Surrounding writing</span><button class="contextBtn" id="toggle">Hide outline</button></div>
    <div class="spread" style="aspect-ratio:${width}/${height}">
      <img src="${src}" style="width:${100*pw/width}%;left:${-100*left/width}%;top:${-100*top/height}%" alt="Neighbouring lines on scan ${r.scan}">
      <span id="outline" style="width:${100*(w+18)/width}%;height:${100*(h+18)/height}%;left:${100*(a-left-9)/width}%;top:${100*(b-top-9)/height}%"></span>
    </div></div>`
}
function inspect(i) {
  index=i
  const r=found[index]
  $('prev').disabled=!index
  $('next').disabled=index===found.length-1
  $('counter').textContent=(i+1)+' / '+found.length
  const reading=(r.variant||r.code||'Open reading')+({G7x:' · challenged',G7u:' · unclear',G3u:' · unclear',G7m:' · intermediate'}[r.variant]||'')+(r.tentative==='1'?' · tentative':'')+(r.part?' · part '+r.part:'')
  const place=r.row?(r.position===1?'Line opening':'Position '+r.position+' on this line'):'Position '+r.segment_position+' in the segment'
  const ids=[r.ink,...r.companions.split(' ').filter(Boolean)]
  const links=ids.map(n=>`<a href="../parallel/index.html#${r.scan}/0/${n}">#${n}</a>`).join(' · ')
  const text=s=>escapeText(s)
  $('item').innerHTML=`<div class="inspect"><div class="large"><img src="${r.photo}" alt="Yale photograph, ink ${r.ink}"></div>
  <div><div class="eyebrow">${caption(r)}</div><h2 id="heading">${text(shortFolio(r))} · ${reference(r)}</h2>
  <div class="ref">Scan ${r.scan} · ${place} · #${r.ink}</div>
  <p>${text(r.observation)}</p>
  <div>${r.glyph?`<span aria-hidden="true" class="glyph">${r.glyph}</span>`:''}${reading} · ${r.width} × ${r.height} px</div>
  <div class="links"><a href="${r.book}">Visual book ↗</a><a href="${r.local}">Local TIFF</a><a href="${r.yale}">Yale ↗</a><a href="${r.photo}">Detail</a></div></div></div>
  ${context(r)}
  <details><summary>Coordinates and reading notes</summary>
  <p>Scan ${r.scan}, ${text(r.folio)} · segment ${r.segment} · run ${r.word}. Book locations ${links}${r.aliases?' · aliases '+text(r.aliases):''}.</p>
  <p>Original image pixels, left, top, right, bottom. Index box [${r.box}]. Highlight [${r.focus}]. Photograph [${r.crop}].</p>
  ${r.parts?'<p>Split parts · '+text(r.parts)+'</p>':''}
  ${r.book_note?'<p><b>Visual book</b> · '+text(r.book_note)+'</p>':''}
  ${r.reader_note?`<p><a href="readers/${r.batch}.tsv">Independent reader ${r.batch}</a> · ${r.reader_confidence}. ${text(r.reader_note)}</p>`:''}
  <p><a href="sources.tsv">Yale source register</a> · <a href="../dictionary/10-review/visual/reader-guide/index.html">Illustrated key</a></p>
  </details>`
  $('toggle').onclick=()=>{
    const rect=$('outline'),shown=rect.style.display!=='none'
    rect.style.display=shown?'none':''
    $('toggle').textContent=shown?'Show outline':'Hide outline'
  }
  if(!$('detail').open)$('detail').showModal()
  $('detail').querySelector('.scroll').scrollTop=0
  history.replaceState(null,'','#'+r.ink)
}
function reset(s,f='all') {
  section=s
  filter=f
  $('find').value=''
  $('order').value='feature'
  render()
}
function saveSelection() {
  const part=filter==='all'?'':'/'+filter
  history.replaceState(null,'','#'+section+part)
}
function locate() {
  const hash=location.hash.slice(1)
  const [s,f]=hash.split('/')
  if(Object.hasOwn(sections,s)){
    const enabled=Object.hasOwn(buttons,f)&&records.some(r=>r.section===s&&matches(r,f))
    return reset(s,enabled?f:'all')
  }
  if(!hash)return
  const record=records.find(r=>[r.ink,...r.companions.split(' '),...r.aliases.split(' ')].includes(hash))
  if(record) {
    if(!found.includes(record))reset(record.section)
    inspect(found.indexOf(record))
  }
}
$('sections').onclick=e=>{const btn=e.target.closest('button');if(btn){reset(btn.dataset.id);saveSelection()}}
$('filters').onclick=e=>{const btn=e.target.closest('button');if(btn){filter=btn.dataset.id;render();saveSelection()}}
$('find').oninput=render
$('order').onchange=render
$('reset').onclick=()=>{reset(section);saveSelection()}
$('gallery').onclick=e=>{const btn=e.target.closest('button');if(btn)inspect(+btn.dataset.index)}
$('prev').onclick=()=>{if(index>0)inspect(index-1)}
$('next').onclick=()=>{if(index<found.length-1)inspect(index+1)}
$('detail').onkeydown=e=>{
  if(e.key==='ArrowRight')$('next').click()
  if(e.key==='ArrowLeft')$('prev').click()
}
$('detail').onclose=()=>{if(!$('detail').open)saveSelection()}
$('how').onclick=()=>$('method').showModal()
for(const d of document.querySelectorAll('dialog')){
  d.querySelector('.close').onclick=()=>d.close()
  d.onclick=e=>{if(e.target===d)d.close()}
}
$('coverage').textContent='The review covered '+stats.starts.toLocaleString('en-US')+' indexed segment openings on '+stats.scans+' scans, including '+stats.rows.toLocaleString('en-US')+' mapped line starts. A second pass screened '+stats.extra.toLocaleString('en-US')+' positions for long returns or unusually wide or tall forms anywhere in the writing. The two sets overlap.'
window.onhashchange=locate
render()
locate()

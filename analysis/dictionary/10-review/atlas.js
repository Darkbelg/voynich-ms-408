'use strict'

const atlasView = {mode:'words', scan:203, group:'', near:'', heldScan:'', scanGroup:'', offsets:{}}
let atlasIndex

// Angles in the reader files are positive counterclockwise. Keep the photos
// and all guides in the scan's coordinates, even when a tile is turned.
function turnedSize(w,h,degrees){
 const rad=degrees*Math.PI/180, c=Math.abs(Math.cos(rad)), s=Math.abs(Math.sin(rad))
 return [w*c+h*s,w*s+h*c]
}

// Store references to the original rows. Resolve the full editor record only
// when a location comes into view. A save or rescan invalidates the index.
function atlasData(){
 if(atlasIndex?.catalog===catalog && atlasIndex.state===state && atlasIndex.useBook===useBook)return atlasIndex
 const data=catalog.atlas, wordGroups=new Map(), scans=new Map(), groups=new Map(), numbers=new Map(), lines=new Map(), structures=[]
 const wider=new Set(data.structures), combinations=new Map()
 const add=(map,name,row)=>{
  if(!map.has(name))map.set(name,[])
  map.get(name).push(row)
 }
 function index(row){
  const [n,s,,proposal]=row
  if(!catalog.scans[s])return
  add(scans,+s,row)
  numbers.set(n,row)
  if(useBook){
   for(const m of catalog.byInk.get(n)){
    if(m.id!==n || !['form','open'].includes(m.status))continue
    add(groups,bookGroup(m),[...row,m])
   }
   return
  }
  const name=pageGroup(catalog.board[n]||'ink-'+n)||proposal||'Unassigned'
  if(data.features?.[n])return
  if(wider.has(n)&&name!=='Held aside'){structures.push(row);add(combinations,name,row)}
  else add(groups,name,row)
 }
 for(const line of catalog.pages){
  if(!line.visual)continue
  for(const [n,,area,g] of line.forms){
   lines.set(n,line)
   const [a,b]=data.manualRefs?.[n]||[]
   index([n,+line.scan,area,g,a&&pageGroup(catalog.board[a]),b&&pageGroup(catalog.board[b]),a,b])
  }
 }
 for(const k of data.words)add(wordGroups,pageGroup(k),k)
 for(const [name,list] of wordGroups){
  const cover='phrase-'+name.replace(/^Word /,'')
  if(list.includes(cover))list.sort((a,b)=>(b===cover)-(a===cover))
 }
 for(const [name,list] of [...groups,...combinations]){
  const cover=data.covers[name]
  if(cover)list.sort((a,b)=>(b[0]===cover)-(a[0]===cover))
 }
 const heldIds=new Set(), nearNames=new Set()
 for(const [,s,,,first,second] of groups.get('Held aside')||[]){
  heldIds.add(s)
  if(first)nearNames.add(first)
  if(second)nearNames.add(second)
 }
 return atlasIndex={catalog,state,useBook,scans,groups,numbers,lines,structures,heldIds,nearNames,wordGroups,combinations}
}

function atlas(){
 const data=catalog.atlas, v=atlasView
 if(!data){main.innerHTML='<p>The manuscript index is unavailable.</p>';return}
 const {scans,groups,numbers,lines,structures,heldIds,nearNames,wordGroups,combinations}=atlasData()
 const held='Held aside', holds=groups.get(held)||[]
 const scanIds=Object.keys(data.scans).map(Number).filter(n=>catalog.scans[n])
 if(!scanIds.length){main.innerHTML='<p>No indexed Yale scans available.</p>';return}
 if(!scanIds.includes(v.scan))v.scan=scanIds[0]
 const mode=v.mode
 const key=n=>catalog.board[n]
 const scanLabel=n=>String(n).padStart(3,'0')+' · '+catalog.scans[n].folio
 const group=n=>useBook?catalog.byInk.get(n)?.map(bookGroup).join(' / ')||'Outside the page':data.features?.[n]||pageGroup(key(n))||'Unassigned'
 const forms=useBook?catalog.bookForms:{...data.g3Forms,...data.g7Forms}
 const formNames=Object.keys(forms).sort((a,b)=>a.localeCompare(b,'en',{numeric:true}))
 function formFor(n){
  const sign=signDetails(group(n),key(n))
  return sign?.description&&Object.hasOwn(forms,sign.code)?sign.code:''
 }
 const formLabel=code=>code+' · '+forms[code][1]
 function runPart(n,shared){
  if(useBook){
   const marks=catalog.byInk.get(n)
   if(!marks.length)return `<button data-board="${key(n)}" data-number="${n}">${n}<small>Outside the page</small></button>`
   if(marks[0].id!==n)return `<button data-board="${key(n)}" data-number="${n}">${n}<small>With ${marks[0].id}</small></button>`
   return marks.map(m=>`<button data-part="${m.part||''}" data-board="${key(n)}" data-number="${n}" class="${shared?'shared':''}" title="${esc(m.variantDescription||bookGroup(m))}">
    ${n}${m.part?' · '+m.part:''}${glyph(m.symbol)}<small class="${m.tentative?'tentative':''}">${esc(m.variant||m.code||bookGroup(m))}${m.returnVariant?' / '+esc(m.returnVariant):''}${m.tentative?' ?':''}</small></button>`).join('')
  }
  const sign=signDetails(group(n),key(n))
  const name=sign?.description||group(n)
  return `<button data-board="${key(n)}" data-number="${n}" class="${shared?'shared':''}" title="${esc(name)}">
   ${n}${glyph(sign?.symbol)}<small>${esc(sign?.code||name)}</small></button>`
 }
 const names=[...groups.keys()].sort((a,b)=>a.localeCompare(b,'en',{numeric:true}))
 const caseRows=(data.cases||[]).filter(c=>numbers.has(c.number))
 const byName=names=>names.map(name=>[name,groupText(name)])
 const registers=[['leaf','Manuscript leaves'],['inscriptions','Separate inscriptions'],['numbering','Later numbering'],['later','Inside covers'],['edges','Exposed edges']]
 const register=k=>item(k).register||'leaf'
 const scanOptions=ids=>ids.map(n=>[String(n),scanLabel(n)])
 const scanLink=n=>`<button class="at-link" data-at-location="${n}">Locate on ${esc(folio(key(n)))} →</button>`
 const sorted=list=>[...new Set(list.filter(Boolean))].sort((a,b)=>a.localeCompare(b,'en',{numeric:true}))

 function ink(n,guide){
  const id=key(n), e=item(id), turn=e.rotation||0
  const [x,y,a,b]=e.area, source=catalog.scans[e.scan]
  const cx=Math.floor((x+a)/2), cy=Math.floor((y+b)/2)
  const dx=Math.max(e.wide?211:96,a-cx+6), dy=Math.max(e.wide?145:68,b-cy+6)
  const w=Math.min(source.width,cx+dx)-Math.max(0,cx-dx)
  const h=Math.min(source.height,cy+dy)-Math.max(0,cy-dy)
  const [rw,rh]=turnedSize(w,h,turn)
  return `<span class="line"><strong>${n}</strong><small>${esc(folio(id))}${turn?' · '+turn+'°':''}</small></span>
   <span class="at-frame"><span class="picture" style="width:${100*Math.min(w/rw,w/rh*136/192)}%;transform:rotate(${-turn}deg)">
   <img width="${w}" height="${h}" data-id="${esc(id)}" data-wide="detail" ${guide?'data-guide="'+guide.join(',')+'"':''} alt="Ink ${n}"><i hidden></i></span></span>`
 }
 function tile(n,focus=false,guide,mark){
  const id=key(n)
  if(!item(id))return ''
  return `<button class="tile page-tile${focus?' target':''}" data-board="${esc(id)}" data-number="${n}">
   ${ink(n,guide)}<span class="selection">${useBook?(mark?bookLabel(mark):bookReading(n)):(label(id)?'<span aria-label="Saved">✓ </span>':'')+signLabel(group(n),id)}</span></button>`
 }
 // Jump by page number as well as by arrow, even in very large groups.
 function portion(list,size){
  const pages=Math.max(1,Math.ceil(list.length/size))
  const p=v.offsets[mode]=Math.min(v.offsets[mode]||0,pages-1)
  const i=p*size
  const pager=pages===1?`<span class="small">${amount(list.length)} ${list.length===1?'result':'results'}</span>`:
   `<div class="pager"><button data-at-step="-1" aria-label="Previous results" ${p?'':'disabled'}>←</button>
    <form id="atJump"><label>Page <input type="number" min="1" max="${pages}" value="${p+1}" required> of ${amount(pages)}</label></form>
    <button data-at-step="1" aria-label="Next results" ${p+1===pages?'disabled':''}>→</button>
    <small>${amount(i+1)}–${amount(Math.min(i+size,list.length))} of ${amount(list.length)}</small></div>`
  return {pager,rows:list.slice(i,i+size)}
 }
 function selections(){
  if(!caseRows.length)return heldList()
  const {pager,rows}=portion(caseRows,6)
  return `<div class="line at-tools"><h2>Candidate signs</h2>${pager}</div>
   <p class="small">The outline marks a reference. A group collects similar shapes. Whether each is one letter remains open.</p>`+
   rows.map(c=>{
    const guide=catalog.pages.find(line=>line.question?.guides?.[c.number])?.question.guides[c.number]
    return `<section class="at-case"><div><h3>${esc(c.title)}</h3><p>${esc(c.note)}</p>${scanLink(c.number)}</div>
     <div class="page-comparison">${c.compare.map(n=>tile(n,n===c.number,n===c.number&&guide)).join('')}</div></section>`
   }).join('')
 }
 function heldSets(rows){
  return `<p class="small">The first tile is unresolved. The adjacent tiles show forms chosen by eye for comparison. An unresolved box may include several parts.</p>
   <div class="at-held">${rows.map(([n,s,,,,,a,b,mark])=>`<section>
   <div class="line"><h3>${esc(scanLabel(s))}</h3>${scanLink(n)}</div>
   <div class="page-comparison">${tile(n,true)}${a?tile(a):'<small>No comparison indexed yet.</small>'}${b?tile(b):''}</div>
   <small>${esc(mark?.review?.join(' · ')||note(key(n))||item(key(n)).observation)}</small></section>`).join('')}</div>`
 }
 function runCard([ids,count,title,suffix='']){
  const line=lines.get(ids[0])
  if(!line)return ''
  const [l,t,r,d]=line.strip, boxes=ids.map(n=>numbers.get(n)[2])
  const left=Math.min(...boxes.map(b=>b[0])), right=Math.max(...boxes.map(b=>b[2]))
  const top=Math.min(...boxes.map(b=>b[1])), bottom=Math.max(...boxes.map(b=>b[3]))
  const w=Math.max(216,right-left+44), h=Math.max(134,bottom-top+34)
  const angle=item(key(ids[0])).rotation||0
  const cx=(left+right)/2,cy=(top+bottom)/2
  const [rw,rh]=turnedSize(w,h,angle)
  const shared=boxes.slice(0,count)
  const guides=ids.flatMap((id,i)=>{
   const marks=useBook&&catalog.byInk.get(id)
   return marks?.length&&marks[0].id===id?marks:[{id,box:boxes[i]}]
  })
  const stop=Math.max(...shared.map(b=>b[2])), high=Math.min(...shared.map(b=>b[1])), low=Math.max(...shared.map(b=>b[3]))
  return `<article class="run-card"><div class="line"><strong>${esc(folio(key(ids[0])))} · line ${line.line}</strong>
    <button class="at-link" data-at-line="${catalog.pages.indexOf(line)}">Full line →</button></div>
    <svg viewBox="${cx-rw/2} ${cy-rh/2} ${rw} ${rh}" role="img" aria-label="${esc(title)}">
     <g transform="rotate(${-angle} ${cx} ${cy})">
     <image href="/line/${catalog.pages.indexOf(line)}" x="${l}" y="${t}" width="${r-l}" height="${d-t}"/>
     <rect class="run-mark" x="${left-2}" y="${high-2}" width="${stop-left+4}" height="${low-high+4}" rx="3" stroke="#a3451b" fill="none" stroke-width="1"/>
     ${guides.map(({id,part,box:[x,y,a,b]})=>`<rect class="run-box" data-piece="${id}" data-part="${part||''}" x="${x}" y="${y}" width="${a-x}" height="${b-y}" fill="none" stroke="#982f16"/>`).join('')}
     </g>
    </svg>
    ${runForms(ids)}<h3>${esc(title)}</h3>
    <div class="run-parts">${ids.map((n,i)=>runPart(n,i<count)).join('')}</div>
   ${suffix}</article>`
 }
 function sourceWords(g,source){
  const ids=wordGroups.get(g)||[]
  return source?ids.filter(k=>register(k)===source):ids
 }
 function words(){
  const split=data.wordReview
  const examples=['phrase-54','manual-191-W1','manual-204-W1','phrase-55','manual-202-W1','phrase-56',...[...split.sides.flatMap(s=>s.words),12,16,13,4,31,8].map(n=>'phrase-'+n)].filter(id=>item(id))
  const all=data.words
  const grouped=[...all,...references].filter(k=>pageGroup(k))
  const filter=v.wordMode||'compare'
  let list, special
  if(filter.startsWith('phrase-')){
   list=[filter]
   special='Candidate '+item(filter).word
  }else if(filter.startsWith('slants/')){
   const count=Number(filter.slice(7))
   list=all.filter(k=>useBook?bookRun(item(k).members).some(m=>m.slants===count):item(k).members.some(n=>group(n)==='Group 13'&&data.slants[key(n)]===count))
   special='G13 · '+count+' slant'+(count===1?'':'s')
  }else if(filter.startsWith('return/')){
   const tip=filter.slice(7)
   list=all.filter(k=>bookRun(item(k).members).some(m=>m.returnVariant===tip))
   special='G13 · return '+tip
  }else if(filter.startsWith('source/')){
   const [,source,...parts]=filter.split('/'), g=parts.join('/')
   list=sourceWords(g,source)
   special=registers.find(([id])=>id===source)[1]+' · '+g
  }else if(filter==='compare')list=examples
  else if(filter==='all')list=all
  else if(filter.startsWith('register/'))list=all.filter(k=>register(k)===filter.slice(9))
  else if(filter.startsWith('page/'))list=all.filter(k=>item(k).scan===filter.slice(5))
  else if(filter.startsWith('family/'))list=grouped.filter(k=>pageGroup(k)===filter.slice(7))
  else if(useBook)list=all.filter(k=>bookRun(item(k).members).some(m=>bookGroup(m)===filter||m.variant===filter))
  else list=all.filter(k=>item(k).members.some(n=>group(n)===filter||formFor(n)===filter))
  const {pager,rows}=portion(list,6)
  const choices=[['compare','Side by side'],['all','All indexed runs'],...[...scans.keys()].sort((a,b)=>a-b).map(n=>['page/'+n,scanLabel(n)]),...sorted(grouped.map(pageGroup)).map(g=>['family/'+g,'Word group · '+g]),...sorted([...names,...combinations.keys()]).map(n=>[n,'Contains · '+groupText(n)])]
  const resolved=filter==='compare'&&v.offsets.words===1
  choices.splice(2,0,...registers.map(([id,title])=>['register/'+id,title]))
  choices.splice(2,0,...formNames.map(code=>[code,'Contains · '+formLabel(code)]))
  if(special)choices.unshift([filter,special])
  function card(k){
   const e=item(k)
   if(!e)return ''
   if(k.startsWith('manual-'))return `<article class="run-card selected-run">
    <div class="line"><strong>${esc(folio(k))} · ${esc(e.caption)}</strong><button class="at-link" data-at-scan="${e.scan}">See page →</button></div>
    ${picture(k)}<h3>${esc(label(k)?'✓ '+label(k):e.proposal?'Proposed · '+e.proposal:'One bend or two?')}</h3>
    <div class="line"><button data-edit="${k}">${label(k)?'Edit word':'Group word'}</button><button data-selected-page="${e.scan}">See selected sign →</button></div>
    <p class="small">${esc(note(k)||e.reason||e.observation)}</p></article>`
   const g=pageGroup(k)
   const suffix=`<div class="line"><button class="at-link" data-word-group="${esc(g)}">${esc(g)} · ${wordGroups.get(g)?.length||1} indexed</button><a class="small" href="/original/${e.scan}" download>Local TIFF</a></div>
   <div class="line"><small>Before · ${esc(e.gaps[0])} &nbsp; After · ${esc(e.gaps[1])}${e.rotation?' · Turned '+e.rotation+'°':''}</small><button data-edit="${k}">${label(k)?'Edit word':'Group word'}</button></div><p class="small">${esc(note(k)||e.observation)}</p>`
   const variant=split.variants[e.word]
   const detail=resolved?((label(k)?' · ✓ '+label(k):'')+(variant?' · '+variant:'')):g?' · '+(label(k)?'✓ ':'proposed ')+g:''
   const rim=data.rimLinks?.[e.word]
   const join=rim?`<div class="row">${rim.previous?`<button data-edit="phrase-${rim.previous}">← Previous on rim · ${rim.previous}</button>`:''}${rim.next?`<button data-edit="phrase-${rim.next}">Next on rim · ${rim.next} →</button>`:''}</div>`:''
   return runCard([e.members,e.members.length,'Candidate '+e.word+detail,suffix+join+otherView(k)])
  }
  return `<section class="run-study"><div class="line at-tools"><button data-at-mode="links">${references.length} more word examples with selected signs →</button>
   <button data-across>Compare f75r and f80r</button>
   <select id="atWord" aria-label="Word list">${options(choices,filter)}</select>${pager}</div>
   ${resolved?`<p class="small"><strong>f18v · Two endings</strong> &nbsp; ${esc(split.note)}</p>
     <div class="word-split">${split.sides.map(s=>`<section><h2>${esc(s.title)}</h2><div class="side-cards">${s.words.map(n=>card('phrase-'+n)).join('')}</div></section>`).join('')}</div>`:
    `<p class="small">${filter==='compare'&&v.offsets.words===0?'Follow the ink after the tall pair. The first three have two low bends, stacked loops and a falling tail. Compare one bend in 55, a pale stretch on f114v and the shorter ending in 56.':filter==='compare'?'12 and 16 look alike through the last ring. In 13, a falling loop takes the place of both bends and the ring. Below, compare one bend with two.':'Each outline follows a possible whole word. Choose a number to examine the ink within it.'}</p>
    <div class="grid">${rows.map(card).join('')}</div>`}
    </section>`
 }
 function wordShelf(){
  const names=sorted([...wordGroups.keys()])
  const many=names.filter(g=>{
   const count=sourceWords(g,v.shelfSection).length
   return count && (!v.frequency || (g!==held && (count===1)===(v.frequency==='once')))
  })
  const {pager,rows}=portion(many,12)
  return `<div class="line at-tools"><select id="atShelfSection" aria-label="Word group source">${options([['','All sources'],...registers],v.shelfSection||'')}</select>
   <button data-frequency="repeat" aria-pressed="${v.frequency==='repeat'}">${v.frequency==='repeat'?'Show all groups':'Repeated groups only'}</button>
   <button data-frequency="once" aria-pressed="${v.frequency==='once'}">${v.frequency==='once'?'Show all groups':'Seen once only'}</button>${pager}</div>
   <p class="small">Each cover opens the indexed runs in that group. A single example has its own provisional number. Held traces remain separate from word totals.</p>
   <div class="grid">${rows.map(g=>{
    const ids=sourceWords(g,v.shelfSection), k=ids[0]
    return `<article class="run-card"><div class="line"><b>${esc(g)}</b><small>${esc(folio(k))}</small></div>
     ${picture(k)}${runForms(item(k).members)}<button data-word-group="${esc(g)}" data-source="${v.shelfSection||''}">Open ${amount(ids.length)} ${ids.length===1?'example':'examples'} →</button></article>`
   }).join('')}</div>`
 }
 function progress(){
  const records=data.progress||{}
  const drafts=new Set((data.drafts||[]).map(Number))
  const pages=scanIds.filter(n=>records[n]||drafts.has(n)||catalog.pages.some(l=>+l.scan===n))
  const complete=pages.filter(n=>records[n]?.verified)
  const fullLines=complete.reduce((a,n)=>a+new Set(records[n].rows.filter(r=>r!==null)).size,0)
  const wordCounts=new Map(), families=new Map()
  for(const k of data.words){
   const id=+item(k).scan
   wordCounts.set(id,(wordCounts.get(id)||0)+1)
   const family=pageGroup(k)
   if(register(k)==='leaf' && family!==held)families.set(family,(families.get(family)||0)+1)
  }
  const counts=[...families.values()]
  const signCount=names.filter(g=>g!==held && groups.get(g).some(([n])=>(lines.get(n).register||'leaf')==='leaf')).length
  return `<h2>${complete.length} fully indexed · ${pages.length-complete.length} partial · ${scanIds.length-pages.length} surveyed</h2>
   <p>${amount(fullLines)} body lines on completed scans. ${complete.filter(n=>records[n].unwritten).length} checked surfaces have no visible writing. ${drafts.size} drafts await release. Draft locations and words are excluded from the dictionary counts.</p>
   <p><strong>Manuscript leaves</strong> · ${amount(signCount)} proposed sign groups · ${amount(counts.reduce((a,b)=>a+b,0))} word candidates in ${amount(families.size)} groups. ${amount(counts.filter(n=>n===1).length)} groups have one example each. A new comparison can turn two of these into one repeated group.</p>
   <p class="small">Only a whole-page visual check can close a page. A strip may cover just one side of a plant. Margin traces and later numbering stay separate from the body lines.</p>
   <div class="grid">${pages.map(n=>{
    const record=records[n], linked=wordCounts.get(n)||0
    const earlier=catalog.pages.filter(l=>+l.scan===n&&!l.visual).length
    return `<article class="run-card"><div class="line"><strong>${esc(scanLabel(n))}</strong><small>${record?.verified?(record.unwritten?'No visible writing':record.surface==='later'?'Later writing indexed':record.surface==='edges'?'Edge traces checked':'Fully indexed'):'Partial'}</small></div>
     <p>${amount(scans.get(n)?.length||0)} linked locations · ${amount(linked)} runs${earlier?' · '+earlier+' earlier lines awaiting word links':''}</p>
     <p class="small">${esc(record?.note||(drafts.has(n)?'Draft in progress. Only released rows are shown.':'Page check outstanding.'))}</p>
     <div class="row"><button data-at-scan="${n}">Page notes</button>${linked?`<button data-at-words="${n}">Browse words</button>`:''}</div></article>`
   }).join('')}</div>`
 }
 function spacing(){
  const line=lines.get(131111)
  if(!line)return ''
  const [x,y,a,b]=line.strip
  return `<section class="run-study"><h2>Where is the gap?</h2>
   <p>f115r · line 2 · Follow the low strokes from the small ring to the tall pair, then to the next triangle.</p>
   <article class="run-card"><svg viewBox="550 272 410 118" role="img" aria-label="Small and large spaces on the same line">
   <image href="/line/${catalog.pages.indexOf(line)}" x="${x}" y="${y}" width="${a-x}" height="${b-y}"/>
   <g class="run-mark" fill="#227164" fill-opacity="0.22" stroke="#146252" stroke-width="0.7">
    <rect x="663" y="316" width="3" height="25"/><rect x="751" y="316" width="38" height="25"/>
   </g></svg>
   <p>About 3 pixels between the ring and the upright, then about 38 pixels between the last ring and the triangle. I kept the first pair together and placed a possible word boundary at the wider space.</p>
   <p class="small">These widths are estimates in the original image. Compare neighbouring spaces on the same line. Record tips that reach over a gap separately. A tail from the row above has no bearing on the division.</p>
   <button data-at-line="${catalog.pages.indexOf(line)}">See the full line</button></article></section>`
 }
 function runs(){
  return data.sequences.map(c=>`<section class="run-study"><h2>${esc(c.title)}</h2><p class="small">${esc(c.note)}</p>
    <div class="grid">${c.examples.map(runCard).join('')}</div></section>`).join('')+(useBook?'':
    `<section class="run-study"><h2>Wider forms with several parts</h2>
    <p class="small">Group 13 includes a low arch, slants and a return. Group 4 shows a low bar cutting through two stems. These keep their lookup names. These combinations are separate from the candidate sign groups. Open a tile to see the individual parts.</p>
    <div class="folds">${sorted([...combinations.keys()]).map(name=>family(name,combinations)).join('')}</div></section>`)
 }
 function heldList(){
  const near=sorted([...nearNames])
  if(!heldIds.has(+v.heldScan))v.heldScan=''
  if(!near.includes(v.near))v.near=''
  const source=holds
  const list=!v.heldScan&&!v.near?source:source.filter(r=>(!v.heldScan||r[1]===+v.heldScan)&&(!v.near||r[4]===v.near||r[5]===v.near))
  const {rows,pager}=portion(list,8)
  return `<div class="line at-tools"><div class="row">
   <select id="atHeldScan" aria-label="Held on scan">${options([['','All scans'],...scanOptions(scanIds.filter(n=>heldIds.has(n)))],v.heldScan)}</select>
   <select id="atNear" aria-label="Compare with group">${options([['','All comparison groups'],...byName(near)],v.near)}</select></div>${pager}</div>
   ${heldSets(rows)}
   ${list.length?'':'<p class="empty">No held examples match these filters. <button data-at-holds="">Clear filters</button></p>'}`
 }
 function family(name,source=groups){
    const all=source.get(name), n=all[0][0], open=name===v.group
    const familyCode=open && data.signs[name]?.code
    const slants=useBook&&familyCode==='G13'
    let subtypes=familyCode?formNames.filter(code=>useBook?forms[code][2]===name:code.startsWith(familyCode)):[]
    if(slants)subtypes=[...new Set(all.flatMap(row=>{
     const mark=row[8]
     return ['slants/'+mark.slants,...(mark.returnVariant?['return/'+mark.returnVariant]:[])]
    }))].sort()
    const selected=subtypes.includes(v.form)?v.form:''
    function matches(row,code){
     if(!useBook)return formFor(row[0])===code
     const m=row[8]
     return slants?code==='slants/'+m.slants||code==='return/'+m.returnVariant:m.variant===code
    }
    const subtypeLabel=code=>!slants?formLabel(code):code.startsWith('return/')?'Return '+code.slice(7):code.slice(7)+(code==='slants/1'?' slant':' slants')
    const list=selected?all.filter(row=>matches(row,selected)):all
    const link=familyCode==='G3'?'visual/reader-guide/index.html#G3':familyCode==='G7'?'visual/g7/index.html#'+selected:''
    const picker=subtypes.length?`<p><select id="atForm" aria-label="${familyCode} form">${options([['','All '+familyCode+' forms'],...subtypes.map(code=>[code,subtypeLabel(code)+' · '+amount(all.filter(row=>matches(row,code)).length)])],selected)}</select>
      ${link?`<a target="_blank" rel="noopener" href="${link}">${familyCode==='G3'?'Compare left loops on f115r':'Compare both readings, including later additions'} →</a>`:''}</p>`:''
    const {rows,pager}=open?portion(list,name===held?8:24):{}
    const card=data.readerGuide?.[name]
    const definition=card?`<p><a href="visual/reader-guide/index.html#${esc(card.code)}" target="_blank" rel="noopener">${esc(card.code)} ${glyph(card.symbol)} · Examples</a> · ${esc(card.outline)} ${esc(card.check)}</p>`:''
    const near=open&&name!==held?holds.filter(r=>r[4]===name||r[5]===name).length:0
    return `<details class="family" data-at-family="${esc(name)}" ${open?'open':''}><summary><span>${signLabel(name)}</span>
     <small>${amount(all.length)}</small><span class="cover">${ink(n)}</span></summary>
     ${open?`${definition}${picker}<div class="line at-tools">${pager}${name!==held?`<button data-with-group="${esc(selected||name)}">Words containing this ${selected?'form':'group'}</button>${retained.some(id=>pageGroup(id)===name)?`<button data-example-group="${esc(name)}">Other pages in this group →</button>`: ''}`:''}${name===held?'<button data-at-holds="">Filter comparisons</button>':near?`<button data-at-holds="${esc(name)}">Compare ${amount(near)} held aside</button>`:''}</div>
     ${name===held?heldSets(rows):`<div class="tiles">${rows.map(row=>tile(row[0],false,row[8]?.box,row[8])).join('')}</div>`}`:''}</details>`
   }
 function families(){
  const pairs=[['Group 1',held],['Group 3','Group 7'],['Marked','Bare'],['Group 63','Group 30001014'],['Group 75','Group 799'],['Group 87','Group 296']].filter(p=>p.every(g=>groups.has(g)))
  const singles=names.filter(name=>!pairs.flat().includes(name))
  const features=useBook?catalog.book.filter(m=>['separate','folio'].includes(m.status)).map(m=>[m.id,bookGroup(m)]):Object.entries(data.features||{})
  const labels=[...new Set(features.map(([,label])=>label))]
  const extra=labels.map(label=>{
   const ids=features.filter(([,g])=>g===label).map(([id])=>+id)
   return `<details><summary>${esc(label)} · ${ids.length}</summary><div class="tiles">${ids.map(id=>tile(id)).join('')}</div></details>`
  }).join('')
  const section=name=>useBook?'leaf':lines.get(groups.get(name)[0][0]).register||'leaf'
  const unused=Object.keys(data.signs).filter(g=>data.signs[g].symbol&&!groups.has(g))
  const inactive=useBook&&unused.length?`<p class="small">No current positions · ${unused.map(g=>signLabel(g)).join(' · ')}</p>`:''
  const separate=registers.slice(1).map(([id,title])=>{
   const subset=singles.filter(name=>section(name)===id)
   return subset.length?`<h2>${title} · ${subset.length}</h2><div class="folds">${subset.map(n=>family(n)).join('')}</div>`:''
  }).join('')
  return `<button data-at-mode="links">${retained.length} selected signs inside page examples →</button><p class="small">${useBook?'Counts follow the visual book. Joined outlines count once and each split part counts separately.':'A check mark shows a saved group. The other matches are provisional.'}</p>
   <h2>${useBook?'Visual book':'Manuscript leaves'} · ${names.filter(n=>n!==held&&section(n)==='leaf').length}</h2>
   <div class="folds">${pairs.map(p=>`<div class="neighbours">${p.map(n=>family(n)).join('')}</div>`).join('')}${singles.filter(n=>section(n)==='leaf').map(n=>family(n)).join('')}</div>${inactive}${separate}${extra?`<h2>Outside the sign count</h2>${extra}`:''}`
 }
 const coverage=data.coverage||{}
 // Reader order from visual/priority-*.md. Page examples have stable IDs.
 const first=[36,26,24,30,53,65,68,82,104,101,108,124,157,156,141,138,139,151,152,154,203,194,186,187,192,200,16,22,28,35,57,66,71,72,74,77,79,80,90,99,102,106,176,175,177,180,126,135,136,137,140,144,145,149,150,153,170,172,173]
 const readingOrder=[...first,...scanIds.filter(n=>!first.includes(n))]
 const references=readingOrder.flatMap(n=>coverage[n]?.words||[])
 const components=references.flatMap(k=>item(k).members)
 const composite=id=>['Group 4','Group 13'].includes(item(id).proposal)
 const retained=components.filter(id=>!composite(id))
 function pageExample(k){
  const e=item(k)
  const showEntry=id=>`<div class="linked-item"><div class="linked-pair">${figure(id)}
     ${item(id).compare?`<div class="clear-ref"><small>Compare with</small>${tile(item(id).compare)}</div>`:''}</div>
    <p class="small">${esc(note(id)||item(id).observation)}</p>
    ${item(id).alternative?`<p class="small">Possible part of a larger sign</p><div class="picture" style="width:100%"><img data-id="${id}" data-guide="${item(id).alternative.join(',')}" alt="Larger alternative"><i hidden></i></div>`:''}
    ${item(id).reason?`<p class="small">${esc(item(id).reason)}</p>`:''}
    <div class="line"><small>${label(id)?'✓ '+entryForms(id):item(id).proposal?'Proposed · '+entryForms(id):item(id).compare?'Held for comparison':'Open group'}</small>
    <button data-edit="${id}">${composite(id)?'Group parts':item(id).parent?'Group sign':'Group word'}</button></div></div>`
  return `<article class="linked-card"><div class="line"><strong>${esc(scanLabel(+e.scan))}</strong><button class="at-link" data-at-scan="${e.scan}">See page →</button></div>
    ${showEntry(k)}<div class="linked-signs">${e.members.map(showEntry).join('')}</div></article>`
 }
 function links(){
  const pages=scanIds.filter(n=>coverage[n]?.words.length)
  const choices=[['','All retained examples'],...scanOptions(pages)]
  const groups=[['','All groupings'],['open','Held for comparison'],['parts','Several parts'],...sorted(retained.map(pageGroup)).map(g=>['s/'+g,'Sign · '+groupText(g)]),...sorted(references.map(pageGroup)).map(g=>['w/'+g,'Word · '+g])]
  const f=v.sampleGroup
  const source=v.sampleScan?coverage[v.sampleScan].words:references
  const list=!f?source:source.filter(k=>f==='parts'?item(k).members.some(composite):f==='open'?item(k).members.some(id=>item(id).compare&&!pageGroup(id)):f.startsWith('s/')?item(k).members.some(id=>pageGroup(id)===f.slice(2)):pageGroup(k)===f.slice(2))
  const {pager,rows}=portion(list,6)
  return `<div class="line at-tools"><select id="atSample" aria-label="Page examples">${options(choices,v.sampleScan||'')}</select><select id="atSampleGroup" aria-label="Page example group">${options(groups,f||'')}</select>${pager}</div>
    <p class="small">Each reader selected a whole run and one or more signs inside it. These pages have line notes. Only the outlined examples here have individual entries.</p>
    ${!v.sampleScan&&f==='w/Word 135-A'?'<p>Compare the ring, the two shafts, the short arch and the returning tip. The order recurs across two leaves. The tip differs in weight.</p>':''}
    <div class="grid">${rows.map(pageExample).join('')}</div>
    ${!rows.length?'<p>No selected examples in this combination of filters. <button data-all-examples>Reset filters</button></p>':''}`
 }
 function recordView(n){
  const page=coverage[n],info=data.scans[n]
  if(!page)return '<p class="small">Overview available. Line notes pending.</p>'
  const records=page.rows
  const i=Math.min(v.record||0,records.length-1)
  const row=records[i]
  let html=`<section class="reading"><h2>Page notes</h2><p class="small">${esc(page.notes.join(' '))}</p>`
  if(row){
   const [x,y,a,b]=row.area
   const l=Math.max(0,x-125), t=Math.max(0,y-90), w=Math.min(info.width,a+125)-l,h=Math.min(info.height,b+90)-t
   const menu=records.map((r,j)=>[String(j),(j+1)+' · '+(r.kind==='R'?'Row':'Context')+' · y '+(r.y?.[0]??r.area[1])+' · x '+r.area[0]])
   const gapText=([u,m,q,high])=>u+'–'+m+(q?' ?':'')+(high?' ↑':'')
   const stroke=(row.gaps||[]).map(([u,m,q,high])=>{
    const yy=row.y[0]+((u+m)/2-x)/(a-x)*(row.y[1]-row.y[0])
    return `<rect x="${u}" y="${yy-11}" width="${m-u}" height="22" stroke="${q?'#a44010':'#006354'}" stroke-width="1" fill="${q?'#ec9b3b':'#109888'}" fill-opacity="0.23"/>${high?`<path d="M${u} ${yy-19}h${m-u}" stroke="#3c354c" stroke-width="3"/>`:''}`
   }).join('')
   html+=`<div class="row"><button data-record="${i-1}" ${i?'':'disabled'}>←</button><select id="atRecord" aria-label="Row or context">${options(menu,String(i))}</select>
   <button data-record="${i+1}" ${i+1<records.length?'':'disabled'}>→</button><small>of ${records.length}</small></div>
   <a class="reading-detail" target="_blank" rel="noopener" href="/coverage/${n}/${i}" title="Open larger crop">
   <svg viewBox="${l} ${t} ${w} ${h}" role="img" aria-label="Original ink with adjacent lines">
    <image href="/coverage/${n}/${i}" x="${l}" y="${t}" width="${w}" height="${h}" preserveAspectRatio="none"/>
    <g class="run-mark">${stroke}<rect x="${x}" y="${y}" width="${a-x}" height="${b-y}" fill="none" stroke="#985532" stroke-width="1"/></g>
   </svg></a>
   <p class="small">x ${x}–${a} · y ${(row.y||[y,b]).join('–')} · ${row.kind==='R'?'short strokes':'context bounds'} ${row.open?'· unclear division':''}</p>
   ${row.note?`<p>${esc(row.note)}</p>`:''}
   ${row.gaps?.length?`<p>Spaces in original pixels · ${row.gaps.map(gapText).join(' &nbsp; ')}</p><p class="small">? uncertain opening &nbsp; ↑ high stroke reaches into the space. Guides follow the approximate slope. Click the ink for an unmarked crop.</p>`:''}`
  }
  return html+page.words.map(pageExample).join('')+'</section>'
 }
 function scanView(){
  const s=v.scan, i=scanIds.indexOf(s), source=catalog.scans[s], info=data.scans[s]
  const all=scans.get(s)||[], available=sorted(all.map(([n])=>group(n)))
  if(!available.includes(v.scanGroup))v.scanGroup=''
  const list=v.scanGroup?all.filter(([n])=>group(n)===v.scanGroup):all
  const {rows,pager}=portion(list,12)
  const heldHere=all.filter(([n])=>group(n)===held).length
  const focus=coverage[s]?.rows[v.record||0]?.area
  const focusBox=focus?`<span class="focus-box run-mark" style="left:${100*focus[0]/source.width}%;top:${100*focus[1]/source.height}%;width:${100*(focus[2]-focus[0])/source.width}%;height:${100*(focus[3]-focus[1])/source.height}%"></span>`:''
  const boxes=rows.map(([n,,[x,y,a,b]])=>`<button data-board="${esc(key(n))}" data-number="${n}" title="${n} · ${esc(group(n))}"
   style="left:${100*x/source.width}%;top:${100*y/source.height}%;width:${100*(a-x)/source.width}%;height:${100*(b-y)/source.height}%"
   class="at-box${v.located===n?' located':''}" aria-label="Inspect ${n}"></button>`).join('')
  return `<div class="line at-tools">
   <div class="row"><button aria-label="Previous scan" data-at-scan="${scanIds[i-1]}" ${i?'':'disabled'}>←</button>
    <select id="atScan" aria-label="Yale scan">${options(scanOptions(scanIds),String(s))}</select>
    <button aria-label="Next scan" data-at-scan="${scanIds[i+1]}" ${i===scanIds.length-1?'disabled':''}>→</button></div>
   <div class="row"><strong>${esc(info.kind)}</strong><span class="small">${all.length?amount(all.length)+' numbered locations':coverage[s]?.words.length?amount(coverage[s].words.length)+' word examples':''}</span>
   ${heldHere?`<button data-at-here>Compare ${amount(heldHere)} held aside</button>`:''}</div></div>
   <div class="at-scan"><figure><div class="at-map" style="max-width:${Math.round(600*source.width/source.height)}px">
    <img width="${source.width}" height="${source.height}" src="/overview/${s}" alt="${esc(scanLabel(s))}">${focusBox}${boxes}</div>
    <figcaption class="line"><a href="/overview/${s}" target="_blank" rel="noopener">Larger overview</a>
    <a href="/original/${s}" download>Local TIFF</a> <a target="_blank" rel="noopener noreferrer" href="${esc(source.url)}">Yale original · ${source.width} × ${source.height}</a></figcaption>
    <p class="small">${esc(data.progress?.[s]?.note||info.note)}</p>
   </figure><div>${recordView(s)}${all.length?`<div class="line"><select id="atScanGroup" aria-label="Group on scan">${options([['','All groups'],...byName(available)],v.scanGroup)}</select>${pager}</div>
   <p class="small">The map outlines the locations shown below.</p>
   <div class="tiles">${rows.map(([n])=>tile(n,v.located===n)).join('')}</div>`:''}</div></div>`
 }
 const panels={links,words,progress,wordShelf,spacing,runs,sets:selections,held:heldList,groups:families,scans:scanView}
 const done=Object.values(data.progress||{}).filter(r=>r.verified)
 const views={words:'Indexed runs · '+amount(data.words.length),wordShelf:'Word groups · '+amount(wordGroups.size-Number(wordGroups.has(held))),progress:'Progress',groups:'Sign groups · '+names.filter(g=>g!==held).length,runs:'Fragments',sets:'Sign comparisons',spacing:'Gaps',held:'Held aside · '+amount(holds.length),links:'Page examples · '+references.length,scans:'Page notes · '+Object.keys(coverage).length+' / '+scanIds.length}
 const previousY=window.scrollY
 main.innerHTML=`<div class="atlas"><div class="line"><h1>Visual dictionaries</h1> ${readingControl()}
   <form id="atFind" class="row"><select id="atKind" aria-label="Find by">${options([['ink','Ink number'],['word','Word number'],['sign','Sign or G-code']],v.findKind||'ink')}</select>
    <input type="text" aria-label="Number" required><button>Find</button></form></div>
  <p class="at-counts"><b>${done.length} of ${scanIds.length} scans fully indexed</b> · ${amount(numbers.size)} original locations${useBook?' · '+amount(catalog.book.length)+' book positions with G13 kept whole · '+amount(catalog.formCount)+' classified':''} · ${amount(catalog.pages.filter(l=>!l.visual).length)} earlier lines awaiting word links</p>
  <p class="small">Numbers under each word open the original ink. ${useBook?'Sign readings follow the visual book. Run boundaries and word groups come from the working index. Underlining marks tentative readings.':'Sign readings use the original proposals and saved edits.'} Question marks flag unresolved readings. Groups without a glyph keep their G-code. A caret marks an overhanging stroke. A repeated fragment can belong to several words. <a href="visual/reader-guide/index.html" target="_blank" rel="noopener">Illustrated sign guide</a> · <a href="visual/g7/index.html" target="_blank" rel="noopener">G7 forms ${glyph(data.g7Forms.G7a[0])} ${glyph(data.g7Forms.G7b[0])}</a> · <a href="visual/g7/index.html#review" target="_blank" rel="noopener">Review unclear &amp; challenged G7s</a> · <a href="#pages">All hand-indexed lines →</a></p>
  <div class="line at-nav"><div class="switch">${Object.entries(views).map(([m,title])=>`<button data-at-mode="${m}" aria-pressed="${mode===m}">${title}</button>`).join('')}</div>${guides()}</div>
  <div id="atResults">${panels[mode]()}</div></div>`
 window.scrollTo(0,previousY)

 function show(next,offset=0){
  v.mode=next
  v.offsets[next]=offset
  render()
  if($('atResults').getBoundingClientRect().top<65)$('atResults').scrollIntoView()
 }
 function scan(s,n=null){
  v.scan=s;v.record=0;v.scanGroup='';v.located=n
  const i=n?(scans.get(s)||[]).findIndex(r=>r[0]===n):0
  show('scans',Math.max(0,Math.floor(i/12)))
 }
 function move(offset){
  v.located=null
  show(mode,offset)
  if(mode==='groups'||mode==='runs')main.querySelector('.family[open]')?.scrollIntoView()
 }
 const results=$('atResults')
 for(const [id,field] of [['atForm','form'],['atSampleGroup','sampleGroup'],['atSample','sampleScan'],['atWord','wordMode'],['atScanGroup','scanGroup'],['atHeldScan','heldScan'],['atNear','near']]){
  if($(id))$(id).onchange=e=>{v[field]=e.target.value;move(0)}
 }
 if($('atRecord'))$('atRecord').onchange=e=>{v.record=+e.target.value;render()}
 if($('atShelfSection'))$('atShelfSection').onchange=e=>{v.shelfSection=e.target.value;move(0)}
 if($('atScan'))$('atScan').onchange=e=>scan(+e.target.value)
 if($('atJump')){
  const jump=$('atJump'), input=jump.querySelector('input')
  jump.onsubmit=e=>{e.preventDefault();move(+input.value-1)}
  input.onchange=()=>{if(input.checkValidity())move(+input.value-1)}
 }
 const find=$('atFind').querySelector('input')
 find.oninput=()=>find.setCustomValidity('')
 function findMode(){
  const sign=v.findKind==='sign'
  find.inputMode=sign?'text':'numeric'
  find.pattern=sign?'.+':'[0-9]+'
  find.placeholder=sign?'e.g. G3b':''
  find.setAttribute('aria-label',sign?'Sign or G-code':'Number')
  find.setCustomValidity('')
 }
 findMode()
 $('atKind').onchange=e=>{v.findKind=e.target.value;findMode();find.focus()}
 $('atFind').onsubmit=e=>{
  e.preventDefault()
  if(v.findKind==='sign'){
   const query=find.value.trim().toLowerCase()
   // Search shared marks at the broader level (G7). A form code narrows it (G7a).
   const matches=(code,symbol)=>query&&(code.toLowerCase()===query||symbol===query)
   if(slantForms.indexOf(query)>0){
    v.wordMode='slants/'+slantForms.indexOf(query)
    show('words')
    return
   }
   const name=Object.keys(data.signs).find(g=>matches(data.signs[g].code,data.signs[g].symbol))
   const form=formNames.find(code=>matches(code,forms[code][0]))
   if(!name&&!form){find.setCustomValidity('Enter a dictionary sign or G-code.');find.reportValidity();return}
   if(name&&!groups.has(name)&&!combinations.has(name)){find.setCustomValidity('This group has no indexed runs.');find.reportValidity();return}
   v.wordMode=name||form
   show('words')
   return
  }
  const n=+find.value
  if(v.findKind==='word'){
   const id='phrase-'+n
   if(!item(id)){find.setCustomValidity('No indexed word with this number.');find.reportValidity();return}
   v.wordMode=id
   show('words')
   return
  }
  if(numbers.has(n))scan(numbers.get(n)[1],n)
  else if(!catalog.board[n]){find.setCustomValidity('No indexed ink with this number.');find.reportValidity();return}
  inspectBoard(key(n),n)
 }
 main.querySelector('.atlas').onclick=e=>{
  const family=e.target.closest('[data-at-family] > summary')
  if(family){
   e.preventDefault()
   const name=family.parentElement.dataset.atFamily
   v.group=v.group===name?'':name
   show(mode==='runs'?'runs':'groups')
   const fold=[...main.querySelectorAll('.family')].find(f=>f.dataset.atFamily===name)
   fold.scrollIntoView({block:'start'})
   fold.querySelector('summary').focus({preventScroll:true})
   return
  }
  const b=e.target.closest('button')
  if(!b||busy)return
  const d=b.dataset
  if(d.frequency){v.frequency=v.frequency===d.frequency?'':d.frequency;show('wordShelf');return}
  if(d.wordGroup){v.wordMode=(d.source?'source/'+d.source+'/':'family/')+d.wordGroup;show('words');return}
  if(d.atWords){v.wordMode='page/'+d.atWords;show('words');return}
  if(d.selectedPage){v.sampleScan=d.selectedPage;v.sampleGroup='';show('links');return}
  if(d.across!==undefined){v.sampleScan='';v.sampleGroup='w/Word 135-A';show('links');return}
  if(d.allExamples!==undefined){v.sampleScan='';v.sampleGroup='';show('links');return}
  if(d.exampleGroup){v.sampleGroup='s/'+d.exampleGroup;v.sampleScan='';show('links');return}
  if(d.withGroup){v.wordMode=d.withGroup;show('words');return}
  if(d.atMode==='held'){v.heldScan='';v.near='';v.offsets.held=0}
  if(d.atMode==="links"&&mode!=="links"){v.sampleScan="";v.sampleGroup="";v.offsets.links=0}
  if(d.atMode){
   show(d.atMode,v.offsets[d.atMode]||0)
  }
  if(d.record!==undefined){v.record=+d.record;render();return}
  if(d.atStep)move(v.offsets[mode]+Number(d.atStep))
  if(d.atScan)scan(+d.atScan)
  if(d.atLine!==undefined){lineIndex=+d.atLine;location.hash='pages'}
  if(d.atLocation)scan(numbers.get(+d.atLocation)[1],+d.atLocation)
  if(d.atHolds!==undefined||d.atHere!==undefined){
   v.near=d.atHolds||''
   v.heldScan=d.atHere!==undefined?String(v.scan):''
   show('held')
  }
 }
 if(mode==='runs'||mode==='words'){
  const mark=e=>{
   const target=e.target.closest('[data-number]')?.dataset
   results.querySelectorAll('.run-box').forEach(box=>box.classList.toggle('show',box.dataset.piece===target?.number&&box.dataset.part===(target?.part||'')))
  }
  results.onmouseover=results.onfocusin=mark
  results.onmouseleave=results.onfocusout=()=>results.querySelectorAll('.run-box').forEach(box=>box.classList.remove('show'))
 }
 if(mode==='scans'){
  const highlight=e=>{
   const n=e.target.closest('[data-number]')?.dataset.number
   results.querySelectorAll('[data-number]').forEach(el=>el.classList.toggle('at-hover',el.dataset.number===n))
  }
  results.onmouseover=results.onfocusin=highlight
  results.onmouseleave=results.onfocusout=()=>results.querySelectorAll('.at-hover').forEach(el=>el.classList.remove('at-hover'))
 }
}


'use strict'
const $ = id => document.getElementById(id)
const main = $('main')
const popup = $('popup')
const esc = s => String(s ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
const amount = n => n.toLocaleString('en-US')
let catalog, state, tab, pairId, page=0, filter={}, busy=false
const size=12
const slantForms=['◢','⚀','⚁','⚂']
let useBook=true
function readingControl(){
 return `<label class="small">Sign readings <select id="readingSource">${options([['book','Visual book'],['working','Proposals and saved edits']],useBook?'book':'working')}</select></label>`
}
function bookGroup(m){
 if(m.status==='open')return 'Held aside'
 if(m.status==='separate')return 'Set aside'
 if(m.status==='folio')return 'Later numbering'
 return m.group
}
function bookLabel(m){
 const details=[m.part&&'Part '+m.part,m.variant||m.code||bookGroup(m),m.variantDescription,
  m.slants!=null&&m.slants+' slant'+(m.slants===1?'':'s'),m.returnVariant&&'Return '+m.returnVariant,m.faint&&'Faint',
  m.tentative&&'Tentative']
 return `<span class="${m.tentative?'tentative':''}">${glyph(m.symbol)} ${esc(details.filter(Boolean).join(' · '))}</span>`
}
function bookReading(n){
 const marks=catalog.byInk.get(+n)
 if(!marks)return ''
 if(!marks.length)return 'Outside the page'
 return marks.map(bookLabel).join(' / ')+(marks[0].id!==+n?' · with '+marks[0].id:'')
}
function bookRun(ids){
 // Only the primary number owns a joined mark. Keep each split part.
 return ids.flatMap(n=>catalog.byInk.get(n)?.filter(m=>m.id===n)||[])
  .sort((a,b)=>a.bookOrder-b.bookOrder)
}
function connectAtlas(){
 if(!catalog.book)throw Error('Reopen Voynich Dictionary from the desktop to load the visual book.')
 const byInk=catalog.byInk=new Map()
 for(const n of catalog.outside)byInk.set(n,[])
 const forms=catalog.bookForms={}
 catalog.formCount=0
 for(const [index,m] of catalog.book.entries()){
  m.bookOrder=index
  for(const n of [m.id,...m.aliases]){
   if(!byInk.has(n))byInk.set(n,[])
   byInk.get(n).push(m)
  }
  if(m.status==='form'){
   if(catalog.atlas.signs[m.group]?.code!==m.code)throw Error('The sign key and book disagree at '+m.id+'. Rebuild the visual book.')
   catalog.formCount++
  }
  if(m.variant)forms[m.variant]=[m.symbol,m.variantDescription,m.group]
 }
 Object.assign(catalog.scans,catalog.atlas.scans)
 // G13 guides enclose the arch, the individual short slants and the return.
 // Keep one entry per location even when displaying a more specific outline.
 const slants=catalog.atlas.slants={}
 for(const line of catalog.pages){
  if(!line.visual)continue
  for(const [n] of line.forms){
   if(!byInk.has(n))throw Error('Missing book reading at ink '+n+'. Rebuild the visual book.')
  }
  for(const [n,parts] of Object.entries(line.parts||{})){
   const key=catalog.board[n]
   if(item(key)?.proposal==='Group 13')slants[key]=parts.length-2
  }
 }
}
const item=id=>catalog.entries[id]
const label = id => state.decisions[id]?.label || ''
const variant = id => state.decisions[id]?.variant || ''
const note = id => state.decisions[id]?.note || ''
const pairs = () => Object.keys(catalog.pairs)
const examples = () => Object.keys(catalog.entries).filter(k=>item(k).kind==='Example')
const folio = k => catalog.scans[item(k).scan].folio
const title = k => catalog.pairs[k]?.title || (item(k) ? folio(k)+' · '+(item(k).row?'line '+item(k).row+' · ':'')+item(k).area.slice(0,2).join(', ') : k)
const options = (values, active) => values.map(([k,t])=>`<option value="${esc(k)}" ${active===k?'selected':''}>${esc(t)}</option>`).join('')
const intro = (tag,h,p) => `<div class="tag">${tag}</div><h1>${h}</h1><p class="intro">${p}</p>`
const guides = () => `<label class="small"><input type="checkbox" id="guides" ${document.body.classList.contains('clean')?'':'checked'}> Show guides</label>`
function status(message='',error=false){
 $('status').classList.toggle('error',error)
 $('status').textContent=message || (Object.keys(state.decisions).length+' saved · Local project')
 $('undo').disabled=busy||!state?.undo
 $('export').disabled=!state?.revision
}
async function request(path, body){
 const res=await fetch('/'+path,body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{})
 if(res.status===403)throw Error('Reopen Voynich Dictionary from the desktop to reconnect.')
 const data=await res.json()
 if(!res.ok)throw Error(String(data))
 return data
}
function error(err){
 status(err.message,true)
 if(popup.open){
  let p=$('problem')
  if(!p){p=document.createElement('p');p.id='problem';p.className='error';$('body').prepend(p)}
  p.textContent=err.message
 }
}
async function save(changes,source='editor'){
 if(busy)return
 busy=true
 status('Saving to project…')
 try{
  state=await request('save',{revision:state.revision,source,changes})
  popup.close()
  render()
  status(source==='undo'?'Last change undone':'Saved in project · '+Object.keys(state.decisions).length+' records')
 }catch(err){error(err)}finally{busy=false;$('undo').disabled=!state.undo}
}
function dialog(title,content){
 $('popupTitle').textContent=title
 $('body').innerHTML=content
 if(!popup.open)popup.showModal()
 popup.scrollTop=0
}
function picture(k,wide=false){
 const e=item(k)
 const [x,y,a,b]=e.area,s=catalog.scans[e.scan]
 const [l,t,r,d]=wide?[x-500,y-185,a+650,b+200]:(e.crop||[x-65,y-105,a+65,b+65])
 const w=Math.min(r,s.width)-Math.max(l,0),h=Math.min(d,s.height)-Math.max(t,0)
 if(e.rotation && !wide){
  const [rw,rh]=turnedSize(w,h,e.rotation)
  return `<button class="picture" style="aspect-ratio:${rw}/${rh}" data-zoom="${k}" data-wide="false" aria-label="Original orientation · ${esc(title(k))}"><span style="display:block;position:absolute;left:50%;top:50%;width:${100*w/rw}%;transform:translate(-50%,-50%) rotate(${-e.rotation}deg)"><img width="${w}" height="${h}" data-id="${k}" data-wide="false" alt="${esc(title(k))}"><i hidden></i></span></button>`
 }
 return `<button class="picture" style="aspect-ratio:${w}/${h}" data-zoom="${k}" data-wide="${wide}" aria-label="Enlarge ${esc(title(k))}"><img width="${w}" height="${h}" data-id="${k}" data-wide="${wide}" alt="${esc(title(k))}"><i hidden></i></button>`
}
const observer=new IntersectionObserver(entries=>{
 for(const x of entries) if(x.isIntersecting){
  observer.unobserve(x.target)
  loadPicture(x.target)
 }
},{rootMargin:'180px'})
async function loadPicture(img){
 const {id,wide}=img.dataset
 try{
  const res=await fetch('/'+(wide==='true'?'context':wide==='detail'?'detail':wide==='span'?'span':'image')+'/'+id)
  if(!res.ok)throw Error('Image unavailable. Check the scan and rescan the folder.')
  const [x,y,x2,y2]=res.headers.get('X-Box').split(',').map(Number)
  const [a,b,c,d]=img.dataset.guide?img.dataset.guide.split(',').map(Number):item(id).area
  const mark=img.nextElementSibling
  const blob=await res.blob()
  if(!img.isConnected)return
  const url=URL.createObjectURL(blob)
  img.onload=()=>URL.revokeObjectURL(url)
  img.src=url
  Object.assign(mark.style,{left:100*(a-x)/(x2-x)+'%',top:100*(b-y)/(y2-y)+'%',width:100*(c-a)/(x2-x)+'%',height:100*(d-b)/(y2-y)+'%'})
  mark.hidden=false
 }catch(err){if(img.isConnected){img.alt=err.message;img.classList.add('failed')}}
}
function watch(){
 document.querySelectorAll('img[data-id]:not([data-seen])').forEach(img=>{img.dataset.seen='1';observer.observe(img)})
}
function figure(k,wide=false){
 const e=item(k)
 return `<figure class="${wide?'context':''}"><div class="line"><b>${esc(folio(k))} · ${esc(e.caption || (e.row?'Line '+e.row:'Window '+e.window))}</b><span class="source">Scan ${e.scan.padStart(3,'0')}</span></div>${picture(k,wide)}</figure>`
}
// Only queue one example of an open distinction, even across folios.
// Keep every pair available for manual lookup and old imports.
function comparisonQueue(){
 const active=[], pending=[], references=new Map()
 for(const q of catalog.questions||[]){
  const available=q.pairs.filter(k=>Object.hasOwn(catalog.pairs,k))
  // Two board assignments cover this question without inferring a pair vote.
  const answered=q.pairs.find(k=>label(k))||available.find(k=>catalog.pairs[k].images.every(id=>label(id)))
  const primary=q.reference?null:(answered||available[0])
  if(available.includes(primary)){
   active.push(primary)
   if(!answered)pending.push(primary)
  }
  for(const k of available)if(k!==primary)references.set(k,q.reference||'Another example of the same question. '+q.distinction+'.')
 }
 return {active,pending,references}
}
function compare(){
 const ids=pairs()
 if(!ids.length){main.innerHTML='<p>Restore the comparison scans and rescan the folder.</p>';return}
 const {active,pending,references}=comparisonQueue()
 if(!ids.includes(pairId))pairId=pending[0]
 const id=pairId
 const choices=keys=>options(keys.map(k=>[k,`${folio(catalog.pairs[k].images[0])} · ${title(k)}${label(k)?' ✓':''}`]),id)
 const picker=`<select aria-label="Choose comparison" id="pairPick">
 ${!id?'<option value="" selected disabled>Browse comparisons</option>':''}
 <optgroup label="Questions">${choices(active)}</optgroup>
 <optgroup label="Reference only">${choices([...references.keys()])}</optgroup></select>`
 const bindPicker=()=>{$('pairPick').onchange=e=>{pairId=e.target.value;render()}}
 if(!id){
  main.innerHTML=intro('Compare','No open pairs','All pairs have a saved choice. <a href="#board">See dictionary doubts on the board</a> or browse references below.')+picker
  bindPicker()
  return
 }
 const pair=catalog.pairs[id], [a,b]=pair.images, index=active.indexOf(id)
 const next=[...active.slice(index+1),...active.slice(0,Math.max(0,index))].find(k=>pending.includes(k))
 const ref=references.get(id)
 main.innerHTML=intro(ref?'Reference only':'Compare · '+pending.length+' left',esc(pair.title),esc(ref||pair.prompt||'Would you look up the outlined forms together? Check the writing on both sides before deciding.'))+
 `<div class="line spaced"><div class="row" style="max-width:100%"><button id="previousPair" ${index>0?'':'disabled'}>Previous</button>
 ${picker}</div>${guides()}</div>`+
 `<div class="grid two">${figure(a)}${figure(b)}</div>
 <div class="prompt"><div class="line"><h2>Your reading</h2><span class="small">Choices save immediately</span></div>
 <div class="line"><div class="row choices">${['Together','Separate','Unsure'].map(v=>`<button data-choice="${v}" aria-pressed="${label(id)===v}">${v}</button>`).join('')}${label(id)?'<button data-choice="">Clear</button>':''}</div>
 <div class="row"><button id="nextPair" class="primary">${next?'Next question':pending.length?'My dictionary':'Finish'}</button></div></div>
 <form id="pairNote" class="row"><input aria-label="Comparison note" id="note" class="note" type="text" maxlength="1500" placeholder="What caught your eye?" value="${esc(note(id))}"><button>Save note</button></form></div>
 ${pair.reading?`<details><summary>My reading of the ink</summary><p>${esc(pair.reading)}</p></details>`:''}
 <details open><summary>Surrounding lines</summary>${figure(a,true)}${figure(b,true)}</details>
 <p class="small">Together links these two examples for lookup. You can revise a decision at any time. A match here leaves the sign’s meaning open.</p>`
 bindPicker()
 $('previousPair').onclick=()=>{pairId=active[index-1];render()}
 $('nextPair').onclick=()=>{
  if(!next&&pending.length){location.hash='saved';return}
  pairId=next;render();window.scrollTo(0,0)
 }
 $('pairNote').onsubmit=e=>{e.preventDefault();save({[id]:{label:label(id),note:$('note').value}})}
}
function edit(id){
 const e=item(id)
 const defaults=['Bare','Raised','Example'].includes(e.kind)?['Marked','Bare','Unsure']:['Unsure']
 const word=e.kind==='Word'
 const suggested=[...new Set([...defaults,...Object.values(catalog.entries).filter(x=>x.proposal&&(x.kind==='Word')===word).map(x=>x.proposal),...Object.values(state.decisions).filter(d=>d.kind===(word?'word':'assignment')&&d.label).map(d=>d.label),...(word?[]:Object.keys(catalog.atlas.signs))])]
 const current=id.startsWith('ink-')&&bookReading(id.slice(4))
 dialog(title(id),`<form id="editForm">${figure(id,true)}
 ${current?`<p>Visual book · ${current}</p><small>Save a working assignment for this original box. The book stays unchanged.</small>`:''}
 <p class="small">Original Yale box (${e.area.join(', ')}) · ${e.window?'Window '+e.window:'Selected detail'}. ${word?'The outline follows a candidate word. Its boundaries remain provisional.':e.kind==='Sign'?'The guide marks a candidate sign.':['Pair','Detail'].includes(e.kind)?'The guide marks this board example.':e.kind==='Example'?'The guide locates the low bar.':'The guide marks a search area. Check above it for raised strokes.'} <a href="${esc(catalog.scans[e.scan].url)}" target="_blank" rel="noopener noreferrer">Yale scan</a></p>
 <label>${word?"Word group":"Group name"} <span id="formPreview">${e.word?runForms(e.members):''}</span><input type="text" id="groupName" maxlength="60" list="knownGroups" value="${esc(pageGroup(id))}" placeholder="Choose a group or enter a new name"></label>
 <datalist id="knownGroups">${options(suggested.map(g=>[g,word?g:groupText(g)]))}</datalist>
 <div class="row">${suggested.slice(0,7).map(g=>`<button type="button" data-pick="${esc(g)}">${word?esc(g):signLabel(g)}</button>`).join('')}</div>
 <label>Form within the group (optional)<input type="text" id="variant" maxlength="60" value="${esc(variant(id))}"></label>
 ${!word&&catalog.atlas?.g3Forms?`<div id="g3Options" class="row"><a href="visual/reader-guide/index.html#G3" target="_blank" rel="noopener">Compare G3</a>
 ${Object.entries(catalog.atlas.g3Forms).map(([code,[symbol,text]])=>`<button type="button" data-head="${code}">${glyph(symbol)} ${esc(code)} · ${esc(text)}</button>`).join('')}</div>`:''}
 <label>Observation<textarea id="obs" maxlength="1500" placeholder="Record a faint mark, a difference, or an uncertain boundary.">${esc(note(id)||e.observation)}</textarea></label>
 <div class="line"><button class="primary">Save to dictionary</button>${state.decisions[id]?'<button type="button" id="clear">Clear entry</button>':''}</div></form>`)
 if($('g3Options')){
  const heads=$('g3Options')
  function refreshHeads(groupChanged=false){
   heads.hidden=$('groupName').value.trim()!=='Group 3'
   if(groupChanged && heads.hidden && Object.hasOwn(catalog.atlas.g3Forms,$('variant').value))$('variant').value=''
   $('formPreview').innerHTML=signLabel($('groupName').value.trim(),id,$('variant').value.trim())
  }
  $('groupName').oninput=()=>refreshHeads(true)
  $('variant').oninput=()=>refreshHeads()
  heads.onclick=e=>{
   const button=e.target.closest('[data-head]')
   if(button){$('variant').value=button.dataset.head;refreshHeads()}
  }
  refreshHeads()
 }
 $('editForm').onsubmit=e=>{e.preventDefault();save({[id]:{label:$('groupName').value,variant:$('variant').value,note:$('obs').value}})}
 if($('clear'))$('clear').onclick=()=>save({[id]:{label:'',note:''}})
 watch()
}
function card(k){
 if(catalog.pairs[k])return `<article><h3>${esc(title(k))}</h3><div class="grid two">${catalog.pairs[k].images.map(id=>picture(id)).join('')}</div><div class="row"><button data-pair="${k}">Review pair</button><span class="selection">${esc(label(k))}</span></div><p class="savednote">${esc(note(k))}</p></article>`
 const e=item(k)
 if(!e)return `<article>${esc(k)} · scan unavailable<p>${esc(label(k))} ${esc(note(k))}</p></article>`
 const linked=e.examples
 return `<article>${figure(k)}
 <div class="source">${esc(variant(k)||e.shape||e.kind)} · x ${e.area[0]} · y ${e.area[1]}${e.second&&e.first!==e.second?' · Readers differ':''}</div>
 <div class="row">${linked?linked.map((id,i)=>`<button data-edit="${id}">Detail ${i+1} · ${signLabel(label(id)||'Review',id)}</button>`).join(''):`<button data-edit="${k}">${state.decisions[k]?'Edit':'Assign group'}</button><span class="selection">${entryForms(k)}</span>`}</div>
 ${note(k)?`<p class="savednote">${esc(note(k))}</p>`:''}</article>`
}
function lookup(){
 const scans=tab==='scans',saved=tab==='saved',entries=catalog.entries
 const ids=scans?Object.keys(entries).filter(k=>k.startsWith('w')):saved?Object.keys(state.decisions).reverse():examples()
 const groups=[...new Set(Object.values(state.decisions).map(d=>d.label).filter(Boolean))]
 const kinds=[...new Set(ids.map(k=>item(k)?.shape||item(k)?.kind||(catalog.pairs[k]?'Comparison':'Unavailable')))].sort()
 const visible=ids.filter(k=>{
  const e=item(k)||item(catalog.pairs[k]?.images[0])
  const related=entries[k]?.examples||[k]
  const decision=filter.decision
  return (!filter.folio||e?.scan===filter.folio)&&
    (!filter.kind||filter.kind===(item(k)?.shape||item(k)?.kind||(catalog.pairs[k]?'Comparison':'Unavailable')))&&
    (!decision||(decision==='unread'?related.some(id=>!state.decisions[id]):decision==='read'?related.some(id=>state.decisions[id]):related.some(id=>'group:'+label(id)===decision)))&&
    (!filter.disagree||(e?.second&&e.first!==e.second))
 })
 const count=Math.max(1,Math.ceil(visible.length/size))
 page=Math.min(page,count-1)
 const sourceCount=ids.filter(k=>item(k)?.kind==='Raised').length
 const heading=scans?intro('Earlier dictionary · '+Object.keys(catalog.scans).length+' scans available','Browse the ink',amount(ids.length)+' of '+amount(catalog.total)+' windows are available, including '+sourceCount+' of '+amount(catalog.flagged)+' flagged for raised marks. The guides follow the original search areas and may include several forms.') :
 saved?intro('Saved in the project','My dictionary','Your group assignments and comparisons. Use the filters to find forms you’ve linked or reopen a decision.') :
 intro('Selected examples · '+ids.length+' locations','Bars and raised marks','Group these examples by the ink you see. Open a detail for the surrounding lines, or preview the proposed split for this set.')
 main.innerHTML=heading+`<div class="filters">
 <select aria-label="Folio" id="folio">${options([['','All folios'],...Object.entries(catalog.scans).filter(([n])=>ids.some(k=>(item(k)||item(catalog.pairs[k]?.images[0]))?.scan===n)).map(([n,s])=>[n,s.folio])],filter.folio)}</select>
 <select aria-label="Observed shape" id="kind">${options([['','All forms'],...kinds.map(t=>[t,t])],filter.kind)}</select>
 <select aria-label="Your group" id="decision">${options([['','All decisions'],...saved?[]:[['unread','Unreviewed'],['read','Reviewed']],...groups.map(g=>['group:'+g,groupText(g)])],filter.decision)}</select>
 ${scans?`<label class="small"><input type="checkbox" id="disagree" ${filter.disagree?'checked':''}> Readers differ</label><button id="refresh">Rescan folder</button>`:saved?'':'<button id="proposal">Preview 2 groups</button>'}
 </div>${scans&&catalog.pending.length?'<p class="error">Incomplete or changed scans skipped · '+catalog.pending.join(', ')+'</p>':''}
 <div class="line spaced">${guides()}<div class="pager"><button data-step="-1" ${page===0?'disabled':''}>Previous</button><span class="small">${visible.length?page*size+1:0}–${Math.min(visible.length,(page+1)*size)} of ${amount(visible.length)}</span><button data-step="1" ${page+1>=count?'disabled':''}>Next</button></div></div>
 <div class="grid">${visible.slice(page*size,(page+1)*size).map(card).join('')}</div>${visible.length?'':'<div class="empty">'+(saved&&!ids.length?'Your first decision will appear here. <a href="#pairs">Open the comparisons</a>':'No examples match these filters. <button id="reset">Reset filters</button>')+'</div>'}`
 for(const id of ['folio','kind','decision','disagree'])if($(id))$(id).onchange=e=>{filter[id]=id==='disagree'?e.target.checked:e.target.value;page=0;render()}
 if($('reset'))$('reset').onclick=()=>{filter={};page=0;render()}
 if($('refresh'))$('refresh').onclick=async()=>{try{status('Checking the local images…');catalog=await request('rescan',{});connectAtlas();state=await request('state');filter={};page=0;render();status()}catch(err){error(err)}}
 if($('proposal'))$('proposal').onclick=()=>{
  const changes={}
  for(const id of examples())if(!state.decisions[id])changes[id]={label:item(id).shape==='bare'?'Bare':'Marked',note:''}
  preview(changes,'proposal','Proposed split for folios 7–8','Only unreviewed examples in this set will change. This includes faint marks in Marked. No rule will be applied to other scans.')
 }
}
function preview(changes,source,name,description){
 const ids=Object.keys(changes)
 dialog(name,`<p>${description}</p><p><b>${ids.length} new decisions</b></p><div class="preview">${ids.map(k=>`<p>${esc(title(k))} · ${esc(item(k)?.shape||'')} <b>${signLabel(changes[k].label,k,changes[k].variant||'')}</b></p>`).join('')}</div>${ids.length?'<button id="confirm" class="primary">Save these decisions</button>':''}`)
 if(ids.length)$('confirm').onclick=()=>save(changes,source)
}
async function importFile(file){
 if(!file)return
 try{
  if(file.size>10000000)throw Error('Choose a smaller JSON export.')
  const raw=JSON.parse(await file.text()),changes={}
  let skipped=0
  function add(k,v,n='',variant=''){
   if(!k||(!catalog.pairs[k]&&!item(k))||state.decisions[k]||changes[k]||item(k)?.examples||(item(k)?.kind==='Pair'&&!Object.values(catalog.board).includes(k))||typeof v!=='string'||typeof n!=='string'||(!v&&!n)){skipped++;return}
   changes[k]={label:v,note:n,variant}
  }
  if(Array.isArray(raw)){
   for(const r of raw){
    const k=pairs().find(id=>catalog.pairs[id].images.every((name,i)=>name+'.png'===r.images?.[i]?.file))
    if(r.decision)add(k,r.decision)
   }
  }else if(Array.isArray(raw.choices)&&raw.reference?.key==='15-891-381'){
   for(const r of raw.choices){
    if(['Group','Separate','Unsure'].includes(r.decision)&&item(r.key)?.kind==='Example')add(r.key,r.decision==='Group'?'With f7r hook':r.decision==='Separate'?'Apart from f7r hook':'Unsure')
    else skipped++
   }
  }else if(raw.version===1&&raw.decisions){
   for(const [k,v] of Object.entries(raw.decisions))add(k,v.label,v.note,v.variant)
  }else throw Error('Choose an export from the private viewer or this editor.')
  preview(changes,'import','Check imported decisions','Existing entries are preserved. '+skipped+' saved, duplicate or unmatched records skipped. An earlier Separate choice means apart from the reference hook. It does not imply a bare bar.')
 }catch(err){error(err)}
}
function openingReferences(rows){
 const refs=(catalog.openings||[]).map((r,i)=>{
  if(rows.some(([,k])=>item(k).scan===r.scan&&item(k).area.join()===r.area.join()))return ''
  return `<button class="opening" data-opening="${i}"><strong>${esc(r.folio)}</strong>
   <img alt="${esc(r.caption)}" src="/opening/${i}"><small>${esc(r.caption)}</small></button>`
 }).join('')
 return `<h3>Earlier opening forms</h3><p class="small">The right loop turns back across one upright. These are lookup references from the earlier study. Select a detail for the surrounding writing.</p><div class="tiles">${refs}</div>`
}
function inspectOpening(i){
 const r=catalog.openings[i]
 const [x,y,a,b]=r.area
 dialog(r.folio+' · '+r.caption,`<div class="opening-context"><img src="/passage/${i}" alt="Earlier opening study, detail ${esc(r.detail)}"></div>
  <p class="small">Guide in Yale pixels (${r.area.join(', ')}) · Detail ${esc(r.detail)} · <a href="${esc(r.url)}" target="_blank" rel="noopener noreferrer">Full scan</a></p>`)
 const img=$('body').querySelector('img')
 img.onload=()=>{
  const mark=document.createElement('i')
  Object.assign(mark.style,{left:100*(x-r.x)/img.naturalWidth+'%',top:100*(y-r.y)/img.naturalHeight+'%',width:100*(a-x)/img.naturalWidth+'%',height:100*(b-y)/img.naturalHeight+'%'})
  img.after(mark)
 }
}
let lineIndex
const pageGroup=k=>label(k)||(k?.startsWith('ink-') && catalog.atlas?.features?.[k.slice(4)])||item(k)?.proposal||''
// Keep names, search keys and saved variants independent of the display font.
// Only use a reviewed tip or arm if the entry still belongs to that family.
function signDetails(name,k='',saved=variant(k)){
 const d=catalog.atlas, base=d.signs[name]
 const family=name==='Group 3'?'g3':name==='Group 7'?'g7':''
 if(name==='Group 13' && Object.hasOwn(d.slants,k)){
  const n=d.slants[k]
  return {...base,symbol:slantForms[n]||base.symbol,description:n+' slant'+(n===1?'':'s')}
 }
 if(family){
  const forms=d[family+'Forms']
  const code=Object.hasOwn(forms,saved)?saved:k.startsWith('ink-')&&d[family][k.slice(4)]
  if(code)return {code,symbol:forms[code][0],description:forms[code][1]}
 }
 return base
}
const glyph=symbol=>symbol?`<span class="ms-sign" aria-hidden="true">${esc(symbol)}</span>`:''
function groupText(name){
 const sign=catalog.atlas.signs[name]
 // System menus can ignore web fonts. Keep their labels in searchable text.
 return sign?.code?sign.code+' · '+name:name
}
function signLabel(name,k='',saved=variant(k)){
 const sign=signDetails(name,k,saved)
 const description=sign?.description||(sign?.code===name.replace(/^Group /,'G')?'':name)
 const text=[sign?.code,description,saved!==sign?.code&&saved].filter(Boolean)
 return (sign?.symbol?glyph(sign.symbol)+' ':'')+esc(text.join(' · '))
}
function runForms(ids){
 // Only complete indexed runs have an ordered list of ink numbers. Partial
 // page examples list selected details, which may omit intervening forms.
 const signs=useBook?bookRun(ids).filter(m=>m.status!=='separate'):ids.filter(n=>!catalog.atlas.features[n]).map(n=>{
  const k=catalog.board[n]
  return signDetails(pageGroup(k),k)
 })
 if(!signs.length)return ''
 const codes=signs.map(s=>(s?.variant||s?.code||s?.symbol||'?')+(s?.tentative?' (tentative)':'')).join(' ')
 const marks=signs.map(s=>{
  const mark=s?.symbol?glyph(s.symbol):`<span class="ms-code">${esc(s?.code||'?')}</span>`
  return s?.tentative?`<span class="tentative">${mark}</span>`:mark
 }).join('')
 return `<span class="ms-run" role="img" aria-label="${esc(codes)}" title="${esc(codes)}">${marks}</span>`
}
function entryForms(k){
 const e=item(k)
 if(e.kind==='Word')return (e.word?runForms(e.members):'')+esc(pageGroup(k))
 return signLabel(pageGroup(k),k)
}
function pageReview(){
 const lines=catalog.pages
 const key=n=>catalog.board[n]
 const pending=line=>line.question?.targets.some(n=>!label(key(n)))
 if(!lines.length){main.innerHTML='<p>Restore the indexed Yale scan and rescan the folder.</p>';return}
 if(!lines[lineIndex]){
  const i=lines.findIndex(pending)
  lineIndex=i<0?0:i
 }
 const line=lines[lineIndex],q=line.question
 const review=line.comparison
 const working=n=>n===review?.focus&&!label(key(n))
 const [l,t,r,b]=line.strip
 const tile=(n,compare=false)=>{
  const k=key(n),e=item(k)
  if(!e)return ''
  const target=q?.targets.includes(n)&&!label(k)
  const caption=useBook&&bookReading(n)||signLabel(pageGroup(k)||'Unassigned',k)
  const guide=compare&&target&&q.guides?.[n]
  const role=compare?`<span class="tile-role">${target?'New question':working(n)?'Working match':'Reference'}</span>`:''
  const wide=e.wide
  return `<button class="tile page-tile${target?' target':working(n)?' working':''}" data-board="${k}" data-number="${n}">
   ${role}<span class="line"><strong>${n}</strong><small>${esc(folio(k))}</small></span>
   <span class="picture" style="aspect-ratio:${wide?'422/290':'192/136'}"><img width="${wide?422:192}" height="${wide?290:136}" data-id="${k}" data-wide="detail" ${guide?`data-guide="${guide.join(',')}"`:''} alt="Ink ${n}"><i hidden></i></span>
   <span class="selection">${caption}</span></button>`
 }
 const positions=line.forms.map(([n,,[x,y,a,d]])=>`<button class="position${q?.targets.includes(n)&&!label(key(n))?' target':working(n)?' working':''}" style="left:${100*(x-l)/(r-l)}%;top:${100*(y-t)/(b-t)}%;width:${100*(a-x)/(r-l)}%;height:${100*(d-y)/(b-t)}%" data-board="${key(n)}" data-number="${n}" title="${n} · ${esc(useBook&&catalog.byInk.get(n)?.map(m=>m.variant||m.code||bookGroup(m)).join(' / ')||pageGroup(key(n))||'Doubt')}"><span>${n}</span></button>`).join('')
 const lineTitle=line=>catalog.scans[line.scan].folio+' · Line '+line.line
 const samePage=lines.filter(v=>v.scan===line.scan)
 const allForms=samePage.flatMap(v=>v.forms)
 const held=useBook?bookRun(allForms.map(([n])=>n)).filter(m=>m.status==='open').length:allForms.filter(([n])=>pageGroup(key(n))==='Held aside').length
 const nextOpen=lines.findIndex(pending)
 const remaining=q?.targets.filter(n=>!label(key(n)))||[]
 const comparison=review&&working(review.focus)?`<section class="page-question">
  <h2>${esc(review.title)}</h2><p>${esc(review.note)}</p>
  <div class="page-comparison">${review.compare.map(n=>tile(n,true)).join('')}</div>
  <small>Filed for lookup. Select any image to inspect the surrounding lines or change its group.</small></section>`:''
 const question=pending(line)?`<section class="page-question">
  <h2>${esc(q.title)}</h2><p>${esc(q.prompt)}</p>
  <div class="page-comparison">${q.compare.map(n=>tile(n,true)).join('')}</div>
  <div class="row">${q.choices.map(([choice],j)=>`<button data-resolution="${j}">${esc(choice)}</button>`).join('')}</div>
  <small>Save for ${remaining.join(', ')} only. Select an image for a closer look or to edit one assignment.</small></section>`:comparison
 main.innerHTML=`<div class="line"><h1>${lineTitle(line)}</h1><div class="row"><button id="prevLine" ${lineIndex===0?'disabled':''}>← Previous</button><select id="indexedLine" aria-label="Indexed line">${options(lines.map((v,i)=>[String(i),lineTitle(v)+(pending(v)?' · Open':'')]),String(lineIndex))}</select><button id="nextLine" ${lineIndex===lines.length-1?'disabled':''}>Next →</button>${guides()}</div></div>
  <div class="line page-stats"><span>${samePage.length} lines · ${allForms.length} locations · ${held} held aside · <a href="#atlas">Visual dictionary</a></span> ${readingControl()}
  ${nextOpen>=0&&nextOpen!==lineIndex?`<button id="toOpen">Open question · ${lineTitle(lines[nextOpen])}</button>`:''}</div>
  <div class="strip-scroll"><div class="strip"><img width="${r-l}" height="${b-t}" src="/line/${lineIndex}" alt="Continuous writing with the next row">${positions}</div></div>
  <p class="small">${esc(line.observation||"")}</p>
  ${question}
  <details class="line-index" ${question?'':'open'}><summary>Line index · ${line.forms.length} locations · ${line.forms[0][0]}–${line.forms.at(-1)[0]}</summary><p>Numbers mark original locations. ${useBook?'A book reading can split a box or join several numbers.':'Saved decisions take precedence over proposals.'}</p>
  <div class="tiles">${line.forms.map(([n])=>tile(n)).join('')}</div>
  <p>Separate marks and margin details</p>${line.other.map(([rect,text])=>`<div class="small">${esc(text)} · ${rect.join(', ')}</div>`).join('')}</details>`
 const move=i=>{lineIndex=i;render()}
 $('indexedLine').onchange=e=>move(Number(e.target.value))
 $('prevLine').onclick=()=>move(lineIndex-1)
 $('nextLine').onclick=()=>move(lineIndex+1)
 if($('toOpen'))$('toOpen').onclick=()=>move(nextOpen)
 main.querySelectorAll('[data-resolution]').forEach(btn=>btn.onclick=()=>{
  const changes={}
  q.targets.forEach((n,j)=>{
   const k=key(n)
   const [,groups,variants]=q.choices[btn.dataset.resolution]
   if(!label(k))changes[k]={label:groups[j],variant:variants?.[j]||'',note:item(k).observation}
  })
  save(changes)
 })
}
function board(){
 const windows=Object.keys(catalog.entries).filter(k=>k.startsWith('w'))
 const selected=Object.entries(catalog.board||{})
 const all=tab==='windows'
 const grouped=!all&&tab!=='numbers'
 const groups=new Map(), loose=[], unresolved=[]
 const byNumber=new Map(selected)
 const topics=catalog.doubts||[]
 const candidates=t=>t.items.filter(([n])=>!t.references?.includes(n))
 const detailKeys=new Set(topics.flatMap(t=>candidates(t).map(([n])=>byNumber.get(String(n)))))
 const {pending}=comparisonQueue()
 const open=new Set(pending.flatMap(k=>catalog.pairs[k].images))
 for(const row of selected){
  const key=row[1], name=pageGroup(key)
  if(name){
   if(!groups.has(name))groups.set(name,[])
   groups.get(name).push(row)
  }else if(!detailKeys.has(key)&&!item(key).observation){
   if(open.has(key))unresolved.push(row)
   else loose.push(row)
  }
 }
 const ink=([number,key],span=false)=>{
  const e=item(key)
  const [x,y,a,b]=e.area
  const large=span||e.wide
  const w=all?a-x+130:large?422:192, h=all?b-y+170:large?290:136
  return `<span class="line"><strong>${number}</strong><small>${esc(folio(key))}</small></span>
   <span class="picture" style="aspect-ratio:${w}/${h}"><img width="${w}" height="${h}" data-id="${key}" data-wide="${all?'false':span?'span':'detail'}" alt="Ink ${number}"><i hidden></i></span>`
 }
 const tile=([number,key])=>{
  return `<button class="tile" data-board="${key}" data-number="${number}" aria-label="Inspect ${number}, ${folio(key)}">
   ${ink([number,key])}${variant(key)||(!grouped&&pageGroup(key))?`<span class="selection">${signLabel(pageGroup(key),key)}</span>`:''}</button>`
 }
 const section=(name,rows)=>rows.length?`<section class="sheet"><h2>${name}</h2><div class="tiles">${rows.map(tile).join('')}</div></section>`:''
 const heldRows=rows=>{
  const sections=[['',[2,9,10,17,53,56]],['66 looks closer to 67. The line at the left remains uncertain.',[66,67,68]],['70 and 71 may each join two forms like 18.',[70,71]]]
  const known=new Set(sections.flatMap(([,ids])=>ids))
  return sections.map(([title,ids],i)=>{
   const subset=rows.filter(([n])=>ids.includes(+n)||(!i&&!known.has(+n)))
   if(!subset.length)return ''
   const ref=i===2&&byNumber.has('18')?`<button class="held-reference" data-number="18" data-board="${byNumber.get('18')}">${ink(['18',byNumber.get('18')],true)}<small>Reference</small></button>`:''
   return `${title?`<p class="small">${title}</p>`:''}<div class="tiles${i?' related':''}">${subset.map(tile).join('')}${ref}</div>`
  }).join('')
 }
 const fold=(name,rows,hint='')=>{
  if(!rows.length)return ''
  return `<details class="family" data-family="${esc(name)}">
   <summary><span>${signLabel(name)}</span><small>${rows.length}</small>
    <span class="cover">${ink(rows[0])}</span>
   </summary>
   ${hint?`<p class="small">${esc(hint)}</p>`:''}
   ${name==='Held aside'?heldRows(rows):`<div class="tiles">${rows.map(tile).join('')}</div>`}
   ${name==='Group 7'?openingReferences(rows):''}
  </details>`
 }
 // Render each linked pair as a unit so wrapping and expansion keep both in view.
 const neighbours=[['Group 1','Held aside'],['Group 3','Group 4'],['Group 7','Crossed return'],['Marked','Bare'],['Group 63','Group 64']]
 const placed=new Set()
 const family=name=>fold(name,groups.get(name),name==='Held aside'?'These examples have unresolved readings. Open an image to see its note.':'')
 for(const rows of groups.values()){
  const cover=catalog.atlas.covers[pageGroup(rows[0][1])]
  if(cover)rows.sort((a,b)=>(+b[0]===cover)-(+a[0]===cover))
 }
 const shelf=[...groups.keys()].map(name=>{
  if(placed.has(name))return ''
  const pair=neighbours.find(names=>names.includes(name)&&names.every(n=>groups.has(n)))
  if(!pair)return family(name)
  pair.forEach(n=>placed.add(n))
  return `<div class="neighbours">${pair.map(family).join('')}</div>`
 }).join('')+fold('Other references',loose)
 const questions=topics.map(t=>{
  const rows=candidates(t).map(([n])=>[String(n),byNumber.get(String(n))]).filter(([,k])=>k&&!label(k))
  if(!rows.length)return ''
  const example=groups.get(t.compareGroup)?.[0]
  const ref=example?`<button class="tile comparison" data-family-link="${esc(t.compareGroup)}" aria-label="Expand ${esc(t.compareGroup)}">
   ${ink(example,t.wide)}<span class="selection">${signLabel(t.compareGroup)} · Expand</span></button>`:''
  return `<section class="doubt${t.wide?' spans':''}"><div><h2>${esc(t.title)}</h2><p>${esc(t.prompt)}</p></div><div class="tiles">${rows.map(tile).join('')}${ref}</div></section>`

 }).join('')
 const settled=shelf?`<section class="library"><h2>Proposals and saved assignments</h2><p class="small">These include combinations and undivided passages. Open the <a href="#atlas">visual dictionary</a> for current book readings. Click to expand, then choose an image for context.</p><div class="folds">${shelf}</div></section>`:''
 const folios=Object.entries(catalog.scans).map(([k,v])=>[k,v.folio])
 const visible=all?windows.filter(k=>!filter.folio||item(k).scan===filter.folio).map(k=>[k.toUpperCase(),k]):[]
 const text=all?'Each W number identifies a region on a scan. Some include several forms or fragments. Open a region to see the surrounding lines.':'Tell me the numbers that belong together, or match a number to a saved group. Open an image to see the lines around it.'
 main.innerHTML=`<div class="line"><h1>${all?'Scan windows':grouped?'Reference board':'The ink board'}</h1>
 <div class="switch"><a href="#board" ${grouped?'aria-current="page"':''}>Board</a><a href="#numbers" ${tab==='numbers'?'aria-current="page"':''}>${selected.length} in order</a><a href="#windows" ${all?'aria-current="page"':''}>${amount(windows.length)} windows</a></div></div>
 <div class="line"><p class="intro">${text}</p>${guides()}</div>`+
 (all?`<select id="boardFolio" aria-label="Filter scan windows">${options([['','All folios'],...folios],filter.folio||'')}</select>`+section(amount(visible.length)+' windows',visible):
 !grouped?section('All examples by number',selected):
 ((catalog.pages||[]).some(l=>l.question?.targets.some(n=>!label(catalog.board[n])))?'<p><a href="#pages" id="openComparison">Review the next page comparison</a></p>':'')+
 (questions||unresolved.length?questions+section('Open questions',unresolved):'<p>Open a group below to see its forms. Page matches are provisional until reviewed.</p>')+settled)
 if($('openComparison'))$('openComparison').onclick=()=>{lineIndex=undefined}
 if(all)$('boardFolio').onchange=e=>{filter.folio=e.target.value;render()}
}
function partView(number){
 const i=catalog.pages.findIndex(l=>l.visual&&l.parts?.[number])
 if(i<0)return ''
 const line=catalog.pages[i],parts=line.parts[number], [l,t,r,d]=line.strip
 const [x,y,a,b]=item(catalog.board[number]).area
 return `<section class="pieces"><b>Possible parts · ${parts.length} guides</b>
 <svg role="img" aria-label="Possible visible parts within ${number}" viewBox="${x-13} ${y-10} ${a-x+26} ${b-y+20}">
 <image href="/line/${i}" x="${l}" y="${t}" width="${r-l}" height="${d-t}"/>
 ${parts.map(([u,v,w,h])=>`<rect x="${u}" y="${v}" width="${w-u}" height="${h-v}"/>`).join('')}
 </svg><small>These guides record strokes within this location. They leave the sign boundaries open.</small></section>`
}
function otherView(key){
 const o=item(key)?.otherView
 if(!o)return ''
 const s=catalog.atlas.scans[o.scan]
 return `<details class="other-view"><summary>Same ink on ${esc(s.folio)} · scan ${o.scan}</summary>
 <p>${esc(o.description)}</p><img loading="lazy" src="/other-view/${key}" alt="${esc(s.folio)} · another view of this area" style="max-width:100%">
 <p class="small">Yale pixels (${o.area.join(', ')}) · <a href="/original/${o.scan}" download>Local TIFF</a> · <a href="${esc(s.url)}" target="_blank" rel="noopener noreferrer">Yale original</a></p></details>`
}
function inspectBoard(key,number){
 const e=item(key), source=catalog.scans[e.scan]
 const head=catalog.atlas.g3?.[number]
 const arm=catalog.atlas.g7?.[number]
 const related=(n,text)=>`<button data-board="${catalog.board[n]}" data-number="${n}">${text} · ${n}</button>`
 const marks=catalog.byInk.get(+number)
 const book=marks?.length?`<section><b>Visual book</b>${marks.map(m=>`<p>${bookLabel(m)} <small>Yale pixels (${m.box.join(', ')}) ${esc(m.contact)} ${esc(m.review?.join(' '))} ${esc(m.separate?.join(' '))} ${esc(m.note)}</small></p>`).join('')}
  ${[marks[0].id,...marks[0].aliases].filter(n=>n!==+number).map(n=>related(n,'Same reading')).join('')}</section>`:marks?'<p>Outside the page in the visual book.</p>':''
 const parts=e.within?related(e.within,'See entire form'):(e.earlierParts||[]).map(n=>related(n,'Earlier detail')).join('')
 const pair=pairs().find(k=>catalog.pairs[k].images.includes(key))
 const decision=[label(key)&&('Saved · '+label(key))||e.proposal&&('Working · '+e.proposal),variant(key),pair&&label(pair)&&'Pair · '+label(pair)].filter(Boolean).join(' / ')
 const detail=pair?`<button data-pair="${pair}">See comparison</button>`:''
 dialog(number+' · '+folio(key),`<div class="board-detail">${picture(key)}</div>${book}${partView(number)}${figure(key,true)}
 ${head?`<p>Left tip review · <b>${signLabel('Group 3',key,head)}</b> · <a href="visual/reader-guide/index.html#G3" target="_blank" rel="noopener">Compare both G3 forms</a></p>`:''}
 ${arm?`<p>Original review · <b>${signLabel('Group 7',key,arm)}</b> · <a href="visual/g7/index.html#${number}" target="_blank" rel="noopener">Compare both visual readings</a></p>`:''}
 ${otherView(e.wordKey||key)}
 ${parts}
 ${note(key)||e.observation?`<p class="savednote">${esc(note(key)||e.observation)}</p>`:''}
 <div class="line"><span class="small">Yale pixels (${e.area.join(', ')}) · <a href="${esc(source.url)}" target="_blank" rel="noopener noreferrer">Full scan</a></span>
 ${e.dictionary?`<small>Dictionary · ${esc(e.dictionary)}</small>`:''}<a href="/original/${e.scan}" download>Local TIFF</a>${e.wordKey?`<button data-parent-word="${esc(e.wordKey)}">See whole run · ${esc(pageGroup(e.wordKey))}</button>`:''}${decision?`<b>${glyph(signDetails(pageGroup(key),key)?.symbol)} ${esc(decision)}</b>`:''}${detail}${!e.examples?`<button data-edit="${key}">${label(key)?'Edit group':'Assign group'}</button>`:''}</div>`)
 watch()
}
function render(){
 observer.disconnect()
 const isBoard=['board','windows','numbers'].includes(tab)
 main.classList.toggle('board',isBoard)
 document.querySelectorAll('nav a').forEach(a=>a.hash==='#'+(isBoard?'board':tab)?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'))
 if(tab==='atlas')atlas();else if(tab==='pages')pageReview();else if(isBoard)board();else if(tab==='pairs')compare();else lookup()
 watch()
}
function route(){
 tab=['atlas','pages','scans','saved','examples','pairs','windows','numbers'].includes(location.hash.slice(1))?location.hash.slice(1):!location.hash&&catalog.atlas?'atlas':!location.hash&&catalog.pages?.length?'pages':'board'
 filter=tab==='scans'?{kind:'Raised'}:{};page=0;render();window.scrollTo(0,0)
 if(location.hash==='#group-7'){
  const group=main.querySelector('[data-family="Group 7"]')
  if(group){group.open=true;group.scrollIntoView({block:'center'})}
 }
}
document.addEventListener('click',e=>{
 const b=e.target.closest('button')
 if(!b||busy)return
 const d=b.dataset
 if(d.choice!==undefined)save({[pairId]:{label:d.choice,note:$('note').value}})
 if(d.familyLink){
  const fold=[...document.querySelectorAll('details.family')].find(el=>el.dataset.family===d.familyLink)
  if(fold){fold.open=true;fold.scrollIntoView({block:'center'})}
 }
 if(d.opening!==undefined)inspectOpening(d.opening)
 if(d.parentWord){
  popup.close()
  const e=item(d.parentWord)
  atlasView.wordMode='page/'+e.scan
  atlasView.mode='words'
  atlasView.offsets.words=Math.floor(catalog.atlas.words.filter(k=>item(k).scan===e.scan).indexOf(d.parentWord)/6)
  if(tab==='atlas')render();else location.hash='atlas'
 }
 if(d.board)inspectBoard(d.board,d.number)
 if(d.pair){popup.close();pairId=d.pair;location.hash='pairs'}
 if(d.step){page+=+d.step;render();window.scrollTo(0,0)}
 if(d.edit)edit(d.edit)
 if(d.pick){$('groupName').value=d.pick;$('groupName').oninput?.()}
 if(d.zoom){
  const k=d.zoom
  const url='/'+(d.wide==='true'?'context':'image')+'/'+k
  if(popup.open){window.open(url,'_blank','noopener');return}
  dialog(title(k),`<div class="zoom"><img id="large" src="${url}" alt="Detail" style="width:100%"></div><div class="row spaced"><button id="minus">Zoom out</button><button id="plus">Zoom in</button><button id="wide">Surrounding lines</button></div><p>Guide box (${item(k).area.join(', ')}) in original Yale pixels. <a href="${esc(catalog.scans[item(k).scan].url)}" target="_blank" rel="noopener noreferrer">Full scan</a></p>`)
  let level=1
  function zoom(x){level=Math.min(5,Math.max(1,x));$('large').style.width=100*level+'%'}
  $('plus').onclick=()=>zoom(level+1);$('minus').onclick=()=>zoom(level-1)
  $('wide').onclick=()=>{$('large').src='/context/'+k;zoom(1)}
 }
})
document.addEventListener('change',e=>{
 if(e.target.id==='guides')document.body.classList.toggle('clean',!e.target.checked)
 if(e.target.id==='readingSource'){
  useBook=e.target.value==='book'
  Object.assign(atlasView,{offsets:{},wordMode:'',group:'',scanGroup:'',form:''})
  render()
 }
})
$('close').onclick=()=>popup.close()
$('undo').onclick=()=>save({},'undo')
$('export').onclick=()=>{
 const link=document.createElement('a')
 link.href=URL.createObjectURL(new Blob([JSON.stringify({version:1,decisions:state.decisions},null,2)],{type:'application/json'}))
 link.download='voynich-dictionary.json';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000)
}
$('load').onclick=()=>$('upload').click()
$('upload').onchange=e=>{importFile(e.target.files[0]);e.target.value=''}
async function start(){
 try{
  const face=await document.fonts.load('36px "MS 408 Forms"','■').catch(()=>[])
  if(!face.length)throw Error('MS 408 Forms is unavailable. Reopen Voynich Dictionary from the desktop.')
  ;[catalog,state]=await Promise.all([request('catalog'),request('state')])
  connectAtlas()
  window.addEventListener('hashchange',route)
  route();status()
  // Adopt chat decisions on return without overwriting an open form or its notes.
  async function refreshDecisions(){
   if(document.hidden||busy||popup.open||tab!=='atlas'||document.activeElement?.matches('input,select,textarea'))return
   try{
    const next=await request('state')
    if(!busy&&!popup.open&&next.revision>state.revision&&tab==='atlas'){
     state=next
     render()
     status()
    }
   }catch(err){status(err.message,true)}
  }
  window.addEventListener('focus',refreshDecisions)
  document.addEventListener('visibilitychange',refreshDecisions)
 }catch(err){error(err)}
}
start()

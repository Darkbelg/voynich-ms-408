'use strict'

// A review layer over the published readings. Scan + ink + part is unique
// even when several signs share an ink ID or an outline has aliases.
const edits=(()=>{
 const prefix='ms408.reading.v1.'
 const records=new Map(), history=[]
 let target=null,range=null,problem='',file=null,pending=Promise.resolve()
 // Keep v1 sign addresses intact. A boundary belongs AFTER the same part
 // and can be changed or restored independently of its reading.
 const address=(m,kind)=>[m.p.scan,m.ink,m.part].join('/')+(kind==='boundary'?'/boundary':'')
 const boundaryLabel={space:'Space',stop:'Sentence end',none:'No break'}
 const tag=m=>m.variant||m.code
 const label=c=>c==='!'?'Error':c==='?'?'Unreadable':c
 const original=m=>m.original||m
 const locate=r=>pages[r.scan-1]?.all.find(m=>m.ink===r.ink&&m.part===r.part)
 const allowed=c=>typeof c==='string'&&(isFlag(c)||Object.hasOwn(key,c)||Object.hasOwn(variants,c))
 function record(m,to,kind){
  return {scan:m.p.scan,folio:m.p.label,ink:m.ink,part:m.part,aliases:m.aliases,box:m.box,
   run:m.run.id,line:m.row.n,from:tag(original(m)),tentative:!!original(m).tentative,
   ...(kind==='boundary'?{kind,proposal:m.proposal,edition:21}:{}),
   to,updated:new Date().toISOString()}
 }
 function validate(r){
  const m=r && Number.isInteger(r.scan) && locate(r)
  const twentieth=m?.p.edition20?.[m.i]
  const nineteenth=m?.p.edition19?.[m.i]??twentieth
  const eighteenth=m?.p.edition18?.[m.i]??nineteenth
  const seventeenth=m?.p.edition17?.[m.i]??eighteenth
  const sixteenth=m?.p.edition16?.[m.i]??seventeenth
  const fifteenth=m?.p.edition15?.[m.i]??sixteenth
  const fourteenth=m?.p.edition14?.[m.i]??fifteenth
  const thirteenth=m?.p.edition13?.[m.i]??fourteenth
  const twelfth=m?.p.edition12?.[m.i]??thirteenth
  const eleventh=m?.p.edition11?.[m.i]??twelfth
  const tenth=m?.p.edition10?.[m.i]??eleventh
  const ninth=m?.p.edition9?.[m.i]??tenth
  const eighth=m?.p.edition8?.[m.i]??ninth
  const seventh=m?.p.edition7?.[m.i]??eighth
  const sixth=m?.p.edition6?.[m.i]??seventh
  const fifth=m?.p.edition5?.[m.i]??sixth
  const fourth=m?.p.edition4?.[m.i]??fifth
  const prior=m?.p.priorTrial?.[m.i]
  const earlier=prior ? (['clear','possible'].includes(prior[2])?'space':
   ['','wide','join'].includes(prior[2])?'none':'stop') : m?.earlierProposal
  const valid=m && (r.kind==='boundary'
   ? (r.edition===21?r.proposal===m.proposal:
      r.edition===20?r.proposal===(twentieth?.[0]??m.proposal):
      r.edition===19?r.proposal===(nineteenth?.[0]??m.proposal):
      r.edition===18?r.proposal===(eighteenth?.[0]??m.proposal):
      r.edition===17?r.proposal===(seventeenth?.[0]??m.proposal):
      r.edition===16?r.proposal===(sixteenth?.[0]??m.proposal):
      r.edition===15?r.proposal===(fifteenth?.[0]??m.proposal):
      r.edition===14?r.proposal===(fourteenth?.[0]??m.proposal):
      r.edition===13?r.proposal===(thirteenth?.[0]??m.proposal):
      r.edition===12?r.proposal===(twelfth?.[0]??m.proposal):
      r.edition===11?r.proposal===(eleventh?.[0]??m.proposal):
      r.edition===10?r.proposal===(tenth?.[0]??m.proposal):
      r.edition===9?r.proposal===(ninth?.[0]??m.proposal):
      r.edition===8?r.proposal===(eighth?.[0]??m.proposal):
      r.edition===7?r.proposal===(seventh?.[0]??m.proposal):
      r.edition===6?r.proposal===(sixth?.[0]??m.proposal):
      r.edition===5?r.proposal===(fifth?.[0]??m.proposal):
      r.edition===4?r.proposal===(fourth?.[0]??m.proposal):
      r.edition===3?r.proposal===(prior?.[0]??m.proposal):
      r.edition===2?r.proposal===earlier:
      r.edition===undefined && r.proposal===(m.previousProposal??earlier)) &&
     typeof r.to==='string' && Object.hasOwn(boundaryGlyph,r.to) &&
     (r.to!==r.proposal || (r.to==='none' && (r.edition===21 && m.grade==='open' ||
       r.edition===20 && (twentieth?.[1]??m.grade)==='open' ||
       r.edition===19 && (nineteenth?.[1]??m.grade)==='open' ||
       r.edition===18 && (eighteenth?.[1]??m.grade)==='open' ||
       r.edition===17 && (seventeenth?.[1]??m.grade)==='open' ||
       r.edition===16 && (sixteenth?.[1]??m.grade)==='open' ||
       r.edition===15 && (fifteenth?.[1]??m.grade)==='open' ||
       r.edition===14 && (fourteenth?.[1]??m.grade)==='open' ||
       r.edition===13 && (thirteenth?.[1]??m.grade)==='open' ||
       r.edition===12 && (twelfth?.[1]??m.grade)==='open' ||
       r.edition===11 && (eleventh?.[1]??m.grade)==='open' ||
       r.edition===10 && (tenth?.[1]??m.grade)==='open' ||
       r.edition===9 && (ninth?.[1]??m.grade)==='open' ||
       r.edition===8 && (eighth?.[1]??m.grade)==='open' ||
       r.edition===7 && (seventh?.[1]??m.grade)==='open' ||
       r.edition===6 && (sixth?.[1]??m.grade)==='open' ||
       r.edition===5 && (fifth?.[1]??m.grade)==='open' ||
       r.edition===4 && (fourth?.[1]??m.grade)==='open' ||
       r.edition===3 && (prior?.[1]??m.grade)==='open')))
   : r.kind===undefined && allowed(r.to))
  if(!valid || r.from!==tag(original(m)) || !!original(m).tentative!==r.tentative ||
     JSON.stringify(r.box)!==JSON.stringify(m.box) || JSON.stringify(r.aliases)!==JSON.stringify(m.aliases) ||
     !Number.isFinite(Date.parse(r.updated)))throw Error('Unknown or changed ink record. Check the original before importing.')
  return m
 }
 function apply(m,r,kind=r?.kind){
  const id=address(m,kind)
  if(r)records.set(id,r)
  else records.delete(id)
  if(kind==='boundary'){
   m.boundary=r?.to??m.proposal
   m.boundaryEdited=!!r
   return
  }
  if(!m.original)m.original={code:m.code,variant:m.variant,glyph:m.glyph,tentative:m.tentative}
  if(r){
   Object.assign(m,{code:base(r.to),variant:Object.hasOwn(variants,r.to)?r.to:'',
    glyph:shape(r.to),tentative:false,edited:true})
  }else{
   Object.assign(m,m.original,{edited:false})
  }
 }
 function updateStatus(){
  $('editCount').textContent=num(records.size)
  $('undoEdit').disabled=!history.length
  $('saveState').textContent=problem||(file?'Browser + file':records.size?'Saved in this browser':'Autosave in browser')
  $('saveState').classList.toggle('warn',!!problem)
  $('linkEdits').textContent=file?'Stop file autosave':'Autosave to file'
 }
 function select(next){
  range=next
  target=range?.p.all[range.start]||null
  $('palette').hidden=true
  $('chooseSign').setAttribute('aria-expanded','false')
  render()
 }
 function render(){
  $('editMenu').hidden=!target
  $('editHint').hidden=!!target
  updateStatus()
  if(!target)return
  const m=target
  $('editGlyph').textContent=m.glyph
  $('originalCode').textContent='Published '+tag(original(m))+(original(m).tentative?' · tentative':'')
  $('restoreSign').disabled=!m.edited
  const multi=range.end-range.start>1
  const current=m.code==='?'&&!m.edited?'Open':label(tag(m))
  $('editPosition').textContent=multi?'Sign '+(m.i-range.start+1)+' of '+(range.end-range.start)+' · '+current:current+' · Ink '+m.ink+(m.part?' / '+m.part:'')
  $('beforeSign').disabled=m.i===(multi?range.start:0)
  $('afterSign').disabled=m.i+1===(multi?range.end:page.all.length)
  for(const btn of $('editMenu').querySelectorAll('[data-change]')){
   btn.setAttribute('aria-pressed',String(btn.dataset.change===tag(m)&&(!isFlag(m.code)||!!m.edited)))
  }
  renderBoundary()
 }
 function showMargin(m){
  const star=marginStars[m.ink]
  const note=$('marginNote')
  note.hidden=!star || star[0]!==m.part
  if(note.hidden){note.open=false;return}
  const [,x,y,next,short,other]=star
  const head=m.p.all[m.i+1]
  const rival=other && m.p.all.find(a=>a.ink===other)
  note.querySelector('summary').textContent=other?'Star near two possible openings':'Star near this turn'
  const crop=[Math.max(0,Math.min(x,head.box[0])-75),Math.max(0,Math.min(y-77,head.box[1]-25)),
              Math.min(m.p.width,Math.max(x+85,head.box[2]+115)),Math.min(m.p.height,Math.max(y+77,head.box[3]+25))]
  if(rival){
   crop[1]=Math.max(0,Math.min(crop[1],rival.box[1]-20))
   crop[3]=Math.min(m.p.height,Math.max(crop[3],rival.box[3]+20))
  }
  $('marginCrop').style.cssText=cropStyle(crop)
  $('marginCrop').setAttribute('aria-label','Star and beginning of the line at ink '+next)
  $('marginCaption').textContent='Star at ('+x+', '+y+'). '+
   (other?'Compare ink '+next+' with '+other+'. The nearest line changes with the strokes measured. ':'The nearest opening is ink '+next+'. ')+
   (short?'The preceding line ends early. ':'The preceding line uses over 85% of the writing width. ')+
   'The star suggests a new entry. A sentence could also end inside an entry.'
 }
 function renderBoundary(){
  const m=target
  if(!m)return
  $('boundaryGrade').textContent='Trial · '+proposalLabel(m)
  $('boundaryGrade').dataset.grade=m.grade
  $('boundaryDetail').textContent=m.detail
  showMargin(m)
  $('linkSite').href=siteURL(m.p.scan+'/'+m.ink+'/'+m.part)
  $('boundaryEarlier').hidden=!earlierTrial() && m.proposal===m.earlierProposal
  $('boundaryEarlier').textContent='Earlier trial · '+(m.earlierProposal==='none'?'Unmarked':boundaryLabel[m.earlierProposal])+
   (m.reason?' · '+reasons[m.reason]:'')
  $('boundaryEdit').hidden=!m.boundaryEdited
  $('boundaryEdit').textContent='Your edit · '+boundaryLabel[m.boundary]
  const open=page.all.filter(unresolved)
  $('openNav').hidden=!open.length || $('spacing').value!=='trial'
  $('openPosition').textContent=unresolved(m)?'Open site '+num(open.indexOf(m)+1)+' of '+num(open.length):num(open.length)+' open on page'
  for(const btn of $('editMenu').querySelectorAll('[data-boundary]')){
   if(btn.dataset.boundary==='reset'){
    btn.disabled=!m.boundaryEdited
    btn.title='Restore proposal · '+proposalLabel(m)
   }else btn.setAttribute('aria-pressed',String(!unresolved(m) && btn.dataset.boundary===m.boundary))
  }
 }
 function step(delta){
  const m=page.all[target.i+delta]
  if(range.end-range.start===1)selectRange(m.i,m.i+1)
  else{target=pinned=m;inspect(m);render()}
  reveal({start:m.i})
 }
 function refresh(changes){
  const affected=new Set()
  for(const [m,r,kind=r?.kind] of changes){
   apply(m,r,kind)
   if(kind==='boundary'){
    if(m.p===page)refreshBoundary(m)
    continue
   }
   affected.add(m.p)
   if(m.p!==page)continue
   const run=m.el.closest('.run')
   m.el.outerHTML=signHTML(m)
   m.el=pageArea.querySelector('[data-i="'+m.i+'"]')
   run.setAttribute('aria-label',run.title+' · '+codes(m.run.marks).join(' '))
  }
  for(const p of affected)p.text=basis(p.all)
  if(inspected){
   const current=target||inspected
   inspected.el.classList.remove('linked')
   inspected=null;inspect(current)
  }
  if(range)query=codes(page.all.slice(range.start,range.end))
  if(query.length)search(range||focus)
  else{repeats();highlight()}
  fit();render()
  if($('editsDialog').open)list()
 }
 function save(m,r,kind,remember=true){
  const id=address(m,kind),prior=records.get(id)||null
  try{
   const saved=localStorage.getItem(prefix+id)
   if(saved!==(prior?JSON.stringify(prior):null))throw Error('Another tab changed this sign. Reload first.')
   if(r)localStorage.setItem(prefix+id,JSON.stringify(r))
   else localStorage.removeItem(prefix+id)
  }catch(e){
   problem=e.message.startsWith('Another tab')?e.message:'Save failed. Check browser storage.'
   updateStatus();say(problem);return false
  }
  if(remember)history.push({m,prior,kind})
  problem=''
  refresh([[m,r,kind]])
  backup()
  return true
 }
 function change(c){
  if(!target || !allowed(c))return
  const m=target
  $('palette').hidden=true
  $('chooseSign').setAttribute('aria-expanded','false')
  if(c===tag(m)&&!m.tentative&&(m.edited||!isFlag(c)))return
  const reset=c===tag(original(m))&&!original(m).tentative&&!isFlag(c)
  save(m,reset?null:record(m,c))
 }
 function changeBoundary(choice){
  if(!target)return
  const m=target,to=choice==='reset'?m.proposal:choice
  if(!Object.hasOwn(boundaryGlyph,to))return
  showBoundaries()
  // Explicitly choosing Neither on an open site settles it until reset.
  const settle=m.grade==='open' && choice==='none'
  if(to!==m.boundary || (settle && !m.boundaryEdited) || (choice==='reset' && m.boundaryEdited))
   save(m,to===m.proposal && !settle?null:record(m,to,'boundary'),'boundary')
  reveal({start:m.i})
 }
 function visit(m,kind){
  if(m.p!==page)navigate(m.p,false)
  if(kind==='boundary')showBoundaries()
  reveal({start:m.i})
  selectRange(m.i,m.i+1)
 }
 function undo(){
  if(!history.length)return
  const {m,prior,kind}=history.pop()
  if(!save(m,prior,kind,false)){history.push({m,prior,kind});updateStatus();return}
  visit(m,kind)
 }
 function list(){
  const filter=$('editFilter').value
  const items=[...records.values()].filter(r=>filter==='all'||filter===(r.kind||(isFlag(r.to)?r.to:'symbol')))
   .sort((a,b)=>b.updated.localeCompare(a.updated))
  $('editsTotal').textContent=num(items.length)+' of '+num(records.size)
  $('editsList').innerHTML=items.map(r=>{
   const m=locate(r),boundary=r.kind==='boundary'
   const from=boundary?boundaryGlyph[r.proposal]||(r.edition===3 && m.grade==='open'?'Open':'—'):shape(r.from)
   const to=boundary?boundaryGlyph[r.to]||'—':shape(r.to)
   return '<button data-edit="'+address(m,r.kind)+'"><span>'+esc(folio(m.p))+' · '+where(m.row)+
    '<small>'+(boundary?'After ink ':'Ink ')+r.ink+(r.part?' · part '+r.part:'')+'</small></span><span class="'+(boundary?'editMark':'forms')+'">'+esc(from)+
    '</span> → <span class="'+(boundary?'editMark':'forms')+'">'+esc(to)+'</span><span>'+(boundary?boundaryLabel[r.to]:label(r.to))+'</span></button>'
  }).join('')||'<p class="meta">No edits in this view.</p>'
 }
 const snapshot=()=>JSON.stringify({format:'MS408-reading-edits-v1',edits:[...records.values()]},null,2)+'\n'
 function download(){
  const link=document.createElement('a')
  link.download='ms408-reading-edits.json'
  link.href=URL.createObjectURL(new Blob([snapshot()],{type:'application/json'}))
  link.click()
  setTimeout(()=>URL.revokeObjectURL(link.href),30000)
 }
 function parse(text){
  const data=JSON.parse(text)
  if(data?.format!=='MS408-reading-edits-v1'||!Array.isArray(data.edits))throw Error('Choose a reading book export.')
  const seen=new Set()
  return data.edits.map(r=>{
   const m=validate(r),id=address(m,r.kind)
   if(seen.has(id))throw Error('Duplicate sign or boundary change in this file.')
   seen.add(id)
   const entry={...record(m,r.to,r.kind),updated:r.updated}
   if(r.kind==='boundary'){
    if(r.edition===undefined)delete entry.edition
    else entry.edition=r.edition
    entry.proposal=r.proposal
   }
   return [m,entry]
  })
 }
 async function loadFile(){
  const chosen=$('importFile').files[0]
  if(!chosen)return
  try{
   const incoming=parse(await chosen.text())
   let skipped=0
   const changes=incoming.filter(([m,r])=>{
    const old=records.get(address(m,r.kind))
    if(old&&old.to!==r.to)skipped++
    return !old
   })
   const saved=[]
   try{
    for(const [m,r] of changes){
     const k=prefix+address(m,r.kind)
     if(localStorage.getItem(k)!==null)throw Error('Reload before importing.')
     localStorage.setItem(k,JSON.stringify(r));saved.push(k)
    }
   }catch(e){
    for(const k of saved)localStorage.removeItem(k)
    throw Error('Could not save import. Check storage and reload.')
   }
   refresh(changes);backup()
   if(changes.some(([,r])=>r.kind==='boundary'))showBoundaries()
   $('fileStatus').textContent='Imported '+num(changes.length)+' edits. Kept '+num(skipped)+' conflicting local readings.'
  }catch(e){$('fileStatus').textContent=e.message}
  $('importFile').value=''
 }
 // Optional file backup uses a handle explicitly selected by the reader.
 // Queue writes so an earlier edit cannot finish after a later correction.
 function backup(){
  if(!file)return
  const destination=file
  pending=pending.then(async()=>{
   if(file!==destination)return
   const current=await destination.handle.getFile()
   if(await current.text()!==destination.last)throw Error('File changed outside this book.')
   const data=snapshot()
   const writer=await destination.handle.createWritable()
   try{await writer.write(data);await writer.close()}catch(e){await writer.abort().catch(()=>{});throw e}
   destination.last=data
   $('fileStatus').textContent='Saved to '+destination.handle.name+' · Linked for this session.'
  }).catch(e=>{
   if(file!==destination)return
   file=null;problem='Browser only · file save failed'
   $('fileStatus').textContent=e.message+' Browser edits are preserved.'
   updateStatus()
  })
 }
 async function linkFile(){
  if(file){await pending;file=null;updateStatus();$('fileStatus').textContent='File autosave stopped.';return}
  try{
   const handle=await window.showSaveFilePicker({suggestedName:'ms408-reading-edits.json',
    types:[{description:'Reading book edits',accept:{'application/json':['.json']}}]})
   const last=await (await handle.getFile()).text()
   if(last && parse(last).some(([m,r])=>records.get(address(m,r.kind))?.to!==r.to))
    throw Error('This file has other readings. Import it first or choose a new file.')
   file={handle,last};problem='';updateStatus();backup()
  }catch(e){if(e.name!=='AbortError')$('fileStatus').textContent=e.message}
 }
 function init(){
  const loaded=new Set()
  try{
   for(let i=0;i<localStorage.length;i++){
    const name=localStorage.key(i)
    if(!name?.startsWith(prefix))continue
    try{
     const r=JSON.parse(localStorage.getItem(name)),m=validate(r)
     if(prefix+address(m,r.kind)!==name)throw Error('Wrong address')
     apply(m,r);loaded.add(m.p)
    }catch{problem='Some edits need review after a source change.'}
   }
  }catch{problem='Browser storage unavailable'}
  for(const pg of loaded)pg.text=basis(pg.all)
  window.addEventListener('storage',e=>{
   if(!e.key?.startsWith(prefix))return
   try{
    const r=JSON.parse(e.newValue),source=r||JSON.parse(e.oldValue),m=validate(source)
    if(prefix+address(m,source.kind)!==e.key)throw Error('Wrong address')
    for(let i=history.length-1;i>=0;i--)if(history[i].m===m&&history[i].kind===source.kind)history.splice(i,1)
    refresh([[m,r,source.kind]]);backup()
   }catch{problem='Reload to check changed readings.';updateStatus()}
  })
  const choices=[...Object.keys(key),...Object.keys(variants)].sort((a,b)=>a.localeCompare(b,'en',{numeric:true}))
  $('palette').innerHTML=choices.map(c=>'<button data-change="'+c+'" title="'+esc(variants[c]?.description||c)+
   '" aria-label="Assign '+c+'"><span class="forms">'+esc(shape(c))+'</span><small>'+c+'</small></button>').join('')
  $('finder').onpointerenter=()=>{if(target)inspect(target)}
  $('chooseSign').onclick=()=>{
   const pane=$('palette')
   pane.hidden=!pane.hidden
   $('chooseSign').setAttribute('aria-expanded',String(!pane.hidden))
   if(!pane.hidden)pane.scrollTop=0
  }
  $('editMenu').onclick=e=>{
   const btn=e.target.closest('[data-change]')
   if(btn)change(btn.dataset.change)
   const boundary=e.target.closest('[data-boundary]')
   if(boundary)changeBoundary(boundary.dataset.boundary)
  }
  $('beforeSign').onclick=()=>step(-1)
  $('afterSign').onclick=()=>step(1)
  $('restoreSign').onclick=()=>{if(target?.edited)save(target,null)}
  $('undoEdit').onclick=undo
  $('reviewEdits').onclick=()=>{list();$('editsDialog').showModal()}
  $('editFilter').onchange=list
  $('closeEdits').onclick=()=>$('editsDialog').close()
  $('editsList').onclick=e=>{
   const id=e.target.closest('[data-edit]')?.dataset.edit
   if(!id)return
   $('editsDialog').close()
   const r=records.get(id)
   visit(locate(r),r.kind)
  }
  $('exportEdits').onclick=download
  $('importEdits').onclick=()=>$('importFile').click()
  $('importFile').onchange=loadFile
  $('linkEdits').hidden=!window.showSaveFilePicker
  $('linkEdits').onclick=linkFile
 }
 return {init,select,renderBoundary}
})()

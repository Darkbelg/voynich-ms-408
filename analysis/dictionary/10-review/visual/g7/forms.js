'use strict'
const {forms,items,guide}=g7Review
const $=id=>document.getElementById(id)
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
// Keep tip modifiers attached. Review marks use the surrounding text size.
const sign=s=>esc(s).replace(/^[^~?×]+/,'<span class="sign" aria-hidden="true">$&</span>')
const fmt=n=>n.toLocaleString('en-US')
const byId=new Map(items.map(r=>[r.ink,r]))
const local=location.protocol==='file:'
const votes={C:'Compact',E:'Extended',M:'Intermediate',U:'Unclear',X:'Identification challenged'}
const names={'':'All',G7a:'Compact',G7b:'Extended',G7m:'Intermediate',G7u:'Unclear',G7x:'Challenged'}
const examples=['200010051','200010001','200007001']
let selected='',offset=0,shown=[],browsing=[],index=0
const questions=items.filter(r=>r.code==='G7u'||r.code==='G7x')
const reviewing=()=>['review','G7u','G7x'].includes(selected)
const picks=new Set()
let saved={},revision=null,undo=null,busy=false
for(const [id,folio] of new Map(items.map(r=>[r.scan,r.folio]))) $('scan').add(new Option(id+' · f'+folio,id))
function photo(r){
  if(r.ink==='576')return '<span class="photo"><img alt="Ink 576, including the full right arm" style="width:100%" src="packets/arm576.png"></span>'
  const i=+r.tile-1, x=344*(i%4), y=249*Math.floor(i/4)+31
  return '<span class="photo"><img alt="Ink '+r.ink+'" style="left:'+(-x*100/340)+'%;top:'+(-y*100/214)+'%" src="packets/'+r.packet+'-'+r.sheet+'.png"></span>'
}
function card(r,canPick=false){
  if(canPick===true){
    const mine=saved[r.ink]
    return '<article class="card selectable" data-ink="'+r.ink+'">'+
      '<label><input type="checkbox" value="'+r.ink+'" aria-label="Select ink '+r.ink+'" '+(picks.has(r.ink)?'checked':'')+'>'+photo(r)+
      '<span class="caption"><b>'+sign(r.symbol)+' '+r.code+' · '+names[r.code]+'</b> f'+esc(r.folio)+' · '+r.segment+'</span></label>'+
      '<div class="meta">Ink '+r.ink+'<button data-id="'+r.ink+'">Inspect</button></div>'+
      (mine?'<div class="mine">Your reading · '+esc(mine)+'</div>':'')+'</article>'
  }
  return '<button class="card" data-id="'+r.ink+'">'+photo(r)+
    '<span class="caption"><b>'+sign(r.symbol)+' '+r.code+'</b> '+names[r.code]+'</span>'+
    '<span class="meta">f'+esc(r.folio)+' · '+r.segment+'<span>Ink '+r.ink+'</span></span></button>'
}
function draw(){
  const multi=reviewing()
  $('intro').hidden=$('guide').hidden=multi
  $('reviewGuide').hidden=$('bulk').hidden=!multi
  $('heading').textContent=multi?'Unclear and challenged signs':'Compare the ink'
  $('reviewMode').textContent=multi?'Back to catalogue':'Review unclear & challenged · '+questions.length
  document.body.classList.toggle('review',multi)
  const q=$('query').value.trim().toLowerCase(),s=$('scan').value,filter=$('source').value
  const base=items.filter(r=>(!s||s===r.scan)&&(!q||r.ink.includes(q)||r.word.includes(q)||('f'+r.folio).toLowerCase().includes(q))&&
    (!filter||(filter==='added'?r.dictionary==='0':filter==='only'?r.book==='0':filter==='dispute'?r.a!==r.b:filter==='review'?r.review:r[filter]==='1')))
  const tabs=multi?{review:'Both',G7u:names.G7u,G7x:names.G7x}:names
  const matches=(r,code)=>code==='review'?questions.includes(r):!code||r.code===code
  $('tabs').innerHTML=Object.entries(tabs).map(([code,name])=>'<button data-form="'+code+'" aria-pressed="'+(code===selected)+'">'+
    (forms[code]?sign(forms[code][0])+' ':'')+name+' · '+fmt(base.filter(r=>matches(r,code)).length)+'</button>').join('')
  shown=base.filter(r=>matches(r,selected))
  const rows=multi?shown:shown.slice(offset,offset+12)
  $('count').textContent=rows.length?fmt(offset+1)+'–'+fmt(offset+rows.length)+' of '+fmt(shown.length):'No matches'
  $('cards').innerHTML=rows.map(r=>card(r,multi)).join('')
  $('back').hidden=$('next').hidden=multi
  $('back').disabled=offset===0
  $('next').disabled=offset+12>=shown.length
  if(multi)syncSelection()
}
function openDetail(r,group){
  browsing=group
  index=group.indexOf(r)
  $('earlier').disabled=index<=0
  $('later').disabled=index>=group.length-1
  $('pickDetail').hidden=!reviewing()
  if(reviewing())syncSelection()
  const file=local?'../../../../../'+r.source:'/original/'+r.scan
  const yale='https://collections.library.yale.edu/download/tiff/'+r.source.split('_').at(-1).split('.')[0]
  const link=local && r.book==='1'?'<a href="../../../../parallel/index.html#'+r.scan+'/0/'+r.ink+(r.ink==='202011025'?'/2':'')+'">Visual book</a> · ':''
  const plate=(local?'../../../../parallel/plates/':'plate/')+r.scan.padStart(3,'0')+'.jpg'
  const note=(label,v,text)=>'<p><b>'+label+' · '+votes[v]+'</b><br>'+esc(text)+'</p>'
  $('record').innerHTML='<h2>'+r.code+' '+sign(r.symbol)+' · '+r.description+'</h2>'+photo(r)+
    '<div class="meta">f'+esc(r.folio)+' · Segment '+r.segment+' · Run '+r.word+'<b>Ink '+r.ink+'</b></div>'+
    (saved[r.ink]?'<p class="mine">Your reading · '+esc(saved[r.ink])+'</p>':'')+
    note('Reader A',r.a,r.a_note)+note('Reader B',r.b,r.b_note)+
    (r.review?'<p><b>Further review</b><br>'+esc(r.review)+'</p>':'')+
    '<small>Scan '+r.scan+' · x '+r.left+'–'+r.right+' · y '+r.top+'–'+r.bottom+(+r.turn?' · Turned '+r.turn+'°':'')+'<br>Original index · '+esc(r.prior)+' · '+(r.book==='1'?'Visual book'+(r.tentative==='1'?' (tentative)':''):r.ink==='158123001'?'Joined with 158123003':'Outside the page outline')+'</small>'+
    '<p><button id="wider">Surrounding lines</button> '+link+'<a href="'+file+'">Local TIFF</a> · <a href="'+yale+'">Yale scan</a></p>'
  $('wider').onclick=()=>{
    const img=new Image()
    img.onload=()=>{
      const x=(+r.left + +r.right)/2, y=(+r.top + +r.bottom)/2
      const w=Math.max(840,r.right-r.left+420),h=Math.max(420,r.bottom-r.top+210)
      const c=document.createElement('canvas')
      c.width=w
      c.height=h
      c.style.width='100%'
      const ctx=c.getContext('2d')
      ctx.drawImage(img,w/2-x,h/2-y)
      ctx.strokeStyle='#aa481b'
      ctx.lineWidth=3
      ctx.strokeRect(r.left+w/2-x-3,r.top+h/2-y-3,r.right-r.left+6,r.bottom-r.top+6)
      if(byId.get(location.hash.slice(1))===r && $('detail').open)$('record').querySelector('.photo')?.replaceWith(c)
    }
    img.src=plate
    $('wider').disabled=true
  }
  if(!$('detail').open){
    $('detail').showModal()
    if(reviewing())moveGuide($('detail'))
  }
  $('inspection').scrollTop=0
  history.replaceState(null,'','#'+r.ink)
}
function updateHash(){history.replaceState(null,'',location.href.split('#')[0]+(selected?'#'+selected:''))}
function reset(code=''){
  selected=code; offset=0
  for(const id of ['query','scan','source'])$(id).value=''
  draw()
}
$('examples').innerHTML=examples.map(id=>card(byId.get(id))).join('')
for(const id of ['cards','examples'])$(id).onclick=e=>{
  const btn=e.target.closest('button')
  if(btn)openDetail(byId.get(btn.dataset.id),id==='examples'?examples.map(n=>byId.get(n)):shown)
}
$('earlier').onclick=()=>openDetail(browsing[index-1],browsing)
$('later').onclick=()=>openDetail(browsing[index+1],browsing)
$('detail').onkeydown=e=>{
  if($('dictionary').contains(e.target))return
  if(e.key==='ArrowRight')$('later').click()
  if(e.key==='ArrowLeft')$('earlier').click()
}
$('close').onclick=()=>$('detail').close()
$('detail').addEventListener('beforetoggle',e=>{
  if(e.newState==='closed')moveGuide($('workspace'))
})
$('detail').onclose=()=>{
  if($('detail').open)return
  moveGuide($('workspace'))
  updateHash()
}
$('tabs').onclick=e=>{
  const btn=e.target.closest('button')
  if(btn){selected=btn.dataset.form;offset=0;draw();updateHash()}
}
$('reviewMode').onclick=()=>{reset(reviewing()?'':'review');updateHash();window.scrollTo(0,0)}
$('reset').onclick=()=>{reset(reviewing()?'review':'');updateHash()}
for(const id of ['query','scan','source'])$(id).oninput=()=>{offset=0;draw()}
$('next').onclick=()=>{offset+=12;draw()}
$('back').onclick=()=>{offset-=12;draw()}
function start(){
  const id=location.hash.slice(1)
  if(Object.hasOwn(forms,id)||id==='review')selected=id
  if(questions.includes(byId.get(id)))selected='review'
  draw()
  if(byId.has(id))openDetail(byId.get(id),shown)
}

// Selections are separate from the published readings. Only an explicit save
// changes a personal decision, and all selected entries share one undo step.
const browserKey='ms408.g7.choices.v1'
const groups=Object.fromEntries(guide.definitions.map(d=>[d.code,d.group]))
const symbols=new Map(guide.definitions.map(d=>[d.code,d.symbol]))
for(const [code,[symbol]] of Object.entries({...guide.g3,...forms}))symbols.set(code,symbol)
const codes=new Map(Object.entries(groups).map(([k,v])=>[v,k]))
const questionIds=new Set(questions.map(r=>r.ink))
const hint=local?'Saved readings stay in this browser. Copy them to share in chat.':'Saving updates your personal dictionary. The two original readings stay visible.'
let decisions={}
const narrow=matchMedia('(max-width: 879px)')
function sizeGuide(){
  $('dictionary').popover=narrow.matches?'auto':null
}
function moveGuide(parent){
  const panel=$('dictionary')
  if(panel.parentNode===parent)return
  const top=$('guideList').scrollTop
  parent.append(panel)
  $('guideList').scrollTop=top
}
function buildGuide(){
  const cues={
    G7a:'Compact · The right arm turns close to the shaft.',
    G7b:'Extended · The right arm reaches out before turning back.',
    G7m:'Intermediate · The span falls between compact and extended.',
    G7u:'Unclear · Too little of the arm is visible to judge its span.',
    G7x:'Challenged · The strokes cast doubt on the G7 identification.',
    G1:'Triangular head with a long drop',G2:'Two cups under a shared bar',
    G3a:'Without left loop · Two shafts, free tip at upper left.',
    G3b:'With left loop · Two shafts, a loop at upper left.',
    G3u:'Left loop unclear · A spur, overlap or faint ink hides the return.',
    G4:'Two shafts crossed by a low bar',
    G5:'Raised mark over two joined cups',G6:'One shaft crossed by a low bar',
    G7:'One shaft with a returning right arm',G8:'Single short slant',
    G9:'Scoop with a returning rim',G10:'Straight cap over splayed legs',
    G13:'Low arch, slants and a bowl',G54:'Upright loop with a tail down left',
    G57:'Low arch with a short right leg',G63:'Hook rising from an angled foot',
    G64:'Two offset loops',G75:'Low curl with a long right descent',
    G87:'Single closed oval',G296:'Cup open to the right',G799:'Small upper eye and a long descent'
  }
  const byCode=new Map(guide.definitions.map(d=>[d.code,d]))
  const plates={},heads={}
  for(const sample of guide.examples){
    const {plate,code,ink}=sample
    const i=plates[plate]??0
    plates[plate]=i+1
    // The guide uses four 208 × 217 panels per row, with 6 px gutters.
    // Keep the orange width marker and omit the original text header.
    const label=code+' · Ink '+ink
    const width=plate==='g3'?422:850
    const html='<span class="sample" title="'+label+'"><img alt="'+label+'" src="../reader-guide/'+plate+'.png" style="width:'+(width/208*100)+'%;left:'+(-214*(i%4)/208*100)+'%;top:'+(-(223*Math.floor(i/4)+28)/189*100)+'%"></span>'
    if(plate==='g3'){heads[code]=html;continue}
    const d=byCode.get(code.replace(/[\[\]ab]/g,''))
    d.photos??=[]
    d.photos.push(html)
  }
  const featured=['G7a','G7b','G7m','G3a','G3b','G6','G4','G7','G7u','G7x','G3u']
  const order=[...new Set([...featured,...byCode.keys()])].filter(code=>code!=='G3')
  const entries=[]
  const more=document.createElement('optgroup')
  more.label='More dictionary groups'
  for(const code of order){
    const head=guide.g3[code]
    const d=byCode.get(code)||byCode.get(head?'G3':'G7')
    const symbol=symbols.get(code)
    const title=symbol+' '+code
    const cue=cues[code]||d.outline
    if(!Array.from($('reading').options).some(o=>o.value===code))more.append(new Option(code+' · '+cue,code))
    const ref=examples.map(id=>byId.get(id)).find(r=>r.code===code)
    const image=head?(heads[code]||''):ref?photo(ref):forms[code]?'':d.photos[0]
    const heading=code==='G7a'?'Right arm of G7':code==='G3a'?'Compare the shafts':code==='G7u'?'Review labels':code==='G1'?'Other signs':''
    const card=document.createElement('article')
    card.innerHTML=(heading?'<h3>'+heading+'</h3>':'')+
      '<button class="useSign" data-code="'+code+'" aria-label="Choose '+code+' · '+esc(cue)+'">'+image+
      '<span><b>'+sign(symbol)+' '+code+'</b>'+esc(cue)+'</span></button>'+
      (image?'<details><summary>How to tell</summary><p>'+esc(d.outline)+'</p><p>'+esc(d.check)+'</p>'+
      (ref?'<small>f'+esc(ref.folio)+' · Ink '+ref.ink+'</small>':head?'<a target="_blank" rel="noopener" href="../reader-guide/index.html#G3">Compare both forms on f115r ↗</a>':'<div class="morePhotos">'+d.photos.join('')+'</div>')+'</details>':'')
    $('guideList').append(card)
    entries.push({card,terms:[title,cue,...(head?[]:[d.outline,d.check])].join(' ').toLowerCase()})
  }
  $('reading').insertBefore(more,$('reading').querySelector('[value="other"]'))
  $('guideSearch').oninput=()=>{
    const q=$('guideSearch').value.toLowerCase().trim()
    for(const {card,terms} of entries)card.hidden=!terms.includes(q)
    $('guideList').classList.toggle('searching',!!q)
    $('guideList').scrollTop=0
    $('guideEmpty').hidden=entries.some(e=>!e.card.hidden)
  }
  $('guideList').onclick=e=>{
    const btn=e.target.closest('.useSign')
    if(!btn||busy)return
    $('reading').value=btn.dataset.code
    $('reading').onchange()
    if(narrow.matches)$('dictionary').hidePopover()
  }
  sizeGuide()
  narrow.addEventListener('change',sizeGuide)
}
function message(text){
  $('feedback').textContent=text
  $('copyFallback').hidden=true
}
function choice(){
  const v=$('reading').value
  if(v==='other')return $('custom').value.trim().replace(/^g(\d+)([a-z]?)$/i,(_,n,s)=>'G'+n+s.toLowerCase())
  return v==='held'?'Held aside':v
}
function syncSelection(){
  const n=picks.size, outside=n-shown.filter(r=>picks.has(r.ink)).length
  $('picked').textContent=n+' selected'+(outside?' · '+outside+' hidden':'')
  $('selectAll').disabled=busy||shown.every(r=>picks.has(r.ink))
  $('clearPicks').disabled=busy||!n
  $('copyPicks').disabled=busy||!n
  $('saveBatch').textContent=(local?'Save in browser':'Save to dictionary')+(n?' · '+n:'')
  $('saveBatch').disabled=busy||!n||!choice()||revision===null
  $('copyChoices').disabled=!Object.keys(saved).length
  $('copyChoices').textContent='Copy saved readings · '+Object.keys(saved).length
  $('undoBatch').disabled=busy||!undo
  $('reading').disabled=$('custom').disabled=busy
  const reading=choice()
  // Native option menus can ignore web fonts. Show the sign beside the menu.
  $('chosen').hidden=!symbols.has(reading)
  $('chosen').innerHTML=symbols.has(reading)?sign(symbols.get(reading)):''
  for(const btn of $('guideList').querySelectorAll('.useSign')){
    btn.setAttribute('aria-pressed',String(btn.dataset.code===reading))
    btn.disabled=busy
  }
  $('guideHint').textContent=reading?'Chosen · '+reading+' · '+n+' selected':'Click an example to choose a reading.'
  const current=browsing[index]
  $('pickDetail').disabled=busy||!current||!questionIds.has(current.ink)
  $('pickDetail').textContent=picks.has(current?.ink)?'Deselect':'Select'
  $('pickDetail').setAttribute('aria-pressed',String(picks.has(current?.ink)))
  for(const box of $('cards').querySelectorAll('input')){
    box.checked=picks.has(box.value)
    box.disabled=busy
    box.closest('article').classList.toggle('picked',box.checked)
  }
}
function toggle(id){
  if(busy||!questionIds.has(id))return
  if(picks.has(id))picks.delete(id)
  else picks.add(id)
  syncSelection()
}
$('cards').onchange=e=>toggle(e.target.value)
$('pickDetail').onclick=()=>toggle(browsing[index].ink)
$('selectAll').onclick=()=>{for(const r of shown)picks.add(r.ink);syncSelection()}
$('clearPicks').onclick=()=>{picks.clear();syncSelection()}
$('reading').onchange=()=>{
  $('custom').hidden=$('reading').value!=='other'
  if(!$('custom').hidden)$('custom').focus()
  syncSelection()
}
$('custom').oninput=syncSelection
function summary(assignments){
  const groups=new Map()
  for(const {ink} of questions){
    if(!Object.hasOwn(assignments,ink))continue
    const name=assignments[ink]||'Selected'
    if(!groups.has(name))groups.set(name,[])
    groups.get(name).push(ink)
  }
  return [...groups].map(([name,ids])=>name+' — ink '+ids.join(', ')).join('\n')
}
async function copy(assignments){
  const text=summary(assignments)
  if(!text)return
  try{
    await navigator.clipboard.writeText(text)
    message('Copied '+Object.keys(assignments).length+' ink numbers. Paste into chat.')
  }catch{
    message('Select and copy the text below.')
    const box=$('copyFallback')
    box.value=text
    box.hidden=false
    box.focus()
    box.select()
  }
}
$('copyPicks').onclick=()=>copy(Object.fromEntries([...picks].map(n=>[n,choice()])))
$('copyChoices').onclick=()=>copy(saved)
function readBrowser(){
  return JSON.parse(localStorage.getItem(browserKey)||'{"revision":0,"saved":{}}')
}
async function dictionary(body){
  const response=await fetch(body?'/save':'/state',body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{cache:'no-store'})
  if(!response.ok)throw Error(response.status===409?'Another tab saved changes. Reload this page before saving.':'Reopen Voynich Dictionary to reconnect.')
  return response.json()
}
function restore(state){
  revision=state.revision
  decisions=state.decisions||{}
  saved={}
  for(const {ink} of questions){
    const d=decisions['ink-'+ink]
    const value=local?state.saved[ink]:d?.variant||codes.get(d?.label)||d?.label
    if(value)saved[ink]=value
  }
  draw()
}
async function commit(revert){
  const value=choice()
  if(busy||revision===null||(!revert&&(!value||!picks.size))||(revert&&!undo))return
  const ids=revert?undo.ids:[...picks]
  if(!revert){
    const replacing=ids.filter(n=>saved[n]&&saved[n]!==value)
    const hidden=ids.filter(n=>!shown.some(r=>r.ink===n))
    if((replacing.length||hidden.length)&&!confirm('Save '+value+' for '+ids.length+' entries? '+hidden.length+' are outside this filter. '+replacing.length+' earlier choices will change.'))return
  }
  const before=saved
  busy=true
  syncSelection()
  try{
    let next
    if(local){
      if(readBrowser().revision!==revision)throw Error('Another tab changed these readings. Reload before saving.')
      next={revision:revision+1,saved:revert?undo.before:{...saved,...Object.fromEntries(ids.map(n=>[n,value]))}}
      localStorage.setItem(browserKey,JSON.stringify(next))
    }else{
      const changes={}
      if(!revert)for(const id of ids){
        const key='ink-'+id
        const family=Object.hasOwn(guide.g3,value)?'Group 3':Object.hasOwn(forms,value)?'Group 7':''
        const variant=family?value:''
        const label=family||(Object.hasOwn(groups,value)?groups[value]:value)
        changes[key]={label,variant,note:decisions[key]?.note||''}
      }
      next=await dictionary({revision,source:revert?'undo':'editor',changes})
    }
    undo=revert?null:{ids,before}
    picks.clear()
    if(revert)for(const id of ids)picks.add(id)
    restore(next)
    message(revert?'Undid the last batch. The entries are selected again.':'Saved '+value+' for '+ids.length+(local?' in this browser.':' in your dictionary.'))
  }catch(err){
    message(err.message)
  }finally{
    busy=false
    syncSelection()
  }
}
$('saveBatch').onclick=()=>commit(false)
$('undoBatch').onclick=()=>commit(true)
async function loadChoices(){
  try{
    const state=local?readBrowser():await dictionary()
    if(revision!==null&&state.revision===revision)return
    undo=null
    restore(state)
    message(hint)
  }catch{
    revision=null
    undo=null
    syncSelection()
    message('Saving is unavailable. Use Copy for chat to keep your selections.')
  }
}
buildGuide()
start()
const ready=loadChoices()
window.addEventListener('focus',()=>{if(!busy&&revision!==null)loadChoices()})

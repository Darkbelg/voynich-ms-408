'use strict'
const {cases, guide, scans} = reviewData
const $ = id => document.getElementById(id)
const storageKey = 'ms408.singleGaps.'
const compareNumbers = (a,b) => a.localeCompare(b,'en',{numeric:true})
const guideCodes = Object.keys(guide).sort(compareNumbers)
const saved = new Map(), drafts = new Map(), cache = new Map()
let index, item, photo, closeup, flipped, examplesReady, revision=0, storageOK=true

for (const c of cases) {
  try {
    const data=JSON.parse(localStorage.getItem(storageKey+c.ink))
    if (data?.decision && data.ink===c.ink) saved.set(c.ink,data)
  } catch { storageOK=false }
}
function label(c) {
  const page=scans[c.scan].label.replaceAll(' (part)','').replace(' (part of 85-86 foldout)','')
  return c.batch.startsWith('ring-') ? '85v–86r · Ring '+c.batch.slice(5) : page
}
function bookLink(c) {
  const panel=c.batch?.startsWith('ring-') ? c.batch.slice(5) : '0'
  return '../index.html#'+c.scan+'/'+panel+'/'+c.ink
}
function updateProgress() {
  $('progress').max=cases.length
  $('progress').value=saved.size
  $('tally').textContent=saved.size+' / '+cases.length+' reviewed'
  $('unseen').disabled=saved.size===cases.length
  $('export').disabled=!saved.size
  $('jump').replaceChildren(...cases.map((c,i)=>{
    const text=(saved.has(c.ink)?'✓ ':'')+(i+1)+' / '+cases.length+' · '+label(c)+' · '+c.ink
    return new Option(text,String(i))
  }))
  $('jump').value=index
}
function imageFor(scan) {
  if(!cache.has(scan)) {
    const load=new Promise((resolve,reject)=>{
      const img=new Image(), path=String(scan).padStart(3,'0')+'.jpg'
      img.onload=()=>resolve(img)
      img.onerror=()=>{
        img.onerror=reject
        img.src='../../dictionary/10-review/corpus/overview/'+path
      }
      img.src='../plates/'+path
    })
    cache.set(scan,load)
    if(cache.size>5) cache.delete(cache.keys().next().value)
  }
  return cache.get(scan)
}

function detailFor(c) {
  return new Promise(resolve=>{
    const img=new Image()
    img.onload=()=>resolve(img.naturalWidth===440 && img.naturalHeight===300 ? img : null)
    img.onerror=()=>resolve(null)
    img.src='details/'+c.ink+'.png'
  })
}

// Draw a lossless close-up at its actual position over the plate. Boxes
// and rotations refer to original pixels even on the overview fallback.
function draw(canvas,img,c,mode) {
  const [l,t,r,b]=c.box, x=(l+r)/2, y=(t+b)/2, page=scans[c.scan]
  const ctx=canvas.getContext('2d')
  const ratio=Math.min(2,window.devicePixelRatio || 1)
  const w=canvas.clientWidth,h=canvas.clientHeight
  if(!w || !h) return
  canvas.width=Math.round(w*ratio)
  canvas.height=Math.round(h*ratio)
  ctx.scale(ratio,ratio)
  const map=mode==='map', strip=mode==='line', thumb=mode==='key', example=mode==='example' || thumb
  const angle=strip ? (-c.angle+(flipped?180:0))*Math.PI/180 : 0
  const depth=Math.abs(Math.sin(angle))*(r-l)+Math.abs(Math.cos(angle))*(b-t)
  const scale=map ? Math.min(w/page.width,h/page.height) :
    strip ? Math.min(h/135,w/345,(h-18)/depth) :
    thumb ? Math.min((w-6)/(r-l),(h-6)/(b-t)) :
    example ? Math.min((w-14)/(r-l+12),(h-10)/(b-t+10)) :
    Math.min(7,(w-26)/(r-l+26),(h-24)/(b-t+22))
  ctx.translate(w/2,h/2)
  ctx.save()
  if(thumb) {
    // Keep adjoining letters from looking like part of the guide sign.
    const dx=(r-l)*scale/2+3, dy=(b-t)*scale/2+3
    ctx.beginPath()
    ctx.rect(-dx,-dy,dx*2,dy*2)
    ctx.clip()
  }
  ctx.rotate(angle)
  ctx.scale(scale,scale)
  ctx.translate(map?-page.width/2:-x,map?-page.height/2:-y)
  ctx.imageSmoothingQuality='high'
  if(mode==='detail' && closeup) {
    ctx.drawImage(img,0,0,page.width,page.height)
    ctx.drawImage(closeup,...c.offset)
  } else if(example && img.naturalWidth===440) {
    ctx.drawImage(img,...c.offset)
  } else ctx.drawImage(img,0,0,page.width,page.height)
  ctx.restore()
  if(map){
    ctx.beginPath()
    ctx.arc((x-page.width/2)*scale,(y-page.height/2)*scale,7,0,2*Math.PI)
    ctx.lineWidth=5
    ctx.strokeStyle='#fffcf5'
    ctx.stroke()
    ctx.lineWidth=2.7
    ctx.strokeStyle='#ad370d'
    ctx.stroke()
  } else if(strip){
    drawSigns(c,x,y,angle,scale,w,h)
    for(const d of [1,-1]){
      ctx.beginPath()
      ctx.moveTo(-7,d*h/2)
      ctx.lineTo(0,d*(h/2-11))
      ctx.lineTo(7,d*h/2)
      ctx.fillStyle='#aa380e'
      ctx.fill()
      ctx.strokeStyle='#fff9ea'
      ctx.lineWidth=1.5
      ctx.stroke()
    }
  } else if(!thumb && (example || $('bounds').checked)) {
    const dx=(r-l)*scale/2+3,dy=(b-t)*scale/2+3
    const length=example ? 5 : 12
    ctx.beginPath()
    for(const i of [1,-1]) for(const j of [1,-1]){
      ctx.moveTo(i*(dx-length),j*dy)
      ctx.lineTo(i*dx,j*dy)
      ctx.lineTo(i*dx,j*(dy-length))
    }
    ctx.lineWidth=example ? 2.5 : 4
    ctx.strokeStyle='#fff7e8'
    ctx.stroke()
    ctx.lineWidth=example ? 1.25 : 2
    ctx.strokeStyle='#993512'
    ctx.stroke()
  }
}
// Use the very same projection as the photograph. Leave the book's ? in
// place even when a draft is selected. Stagger tightly packed neighbours.
function drawSigns(c,x,y,angle,scale,w,h) {
  const cos=Math.cos(angle), sin=Math.sin(angle)
  const marks=[]
  for(const m of c.line) {
    const dx=m.x-x, dy=m.y-y
    const left=w/2+scale*(dx*cos-dy*sin)
    if(left<15 || left>w-15 || Math.abs(scale*(dx*sin+dy*cos))>h/2) continue
    marks.push({m,left})
  }
  const strip=$('signs'), edges=[], rowHeight=45
  strip.replaceChildren()
  for(const {m,left} of marks.sort((a,b)=>a.left-b.left)) {
    const target=m.ink===c.ink
    const a=document.createElement('a'), label=document.createElement('small')
    a.href=bookLink({...m,scan:c.scan,batch:c.batch})
    a.target='_blank'
    a.rel='noopener'
    const code=m.formCode || m.code
    a.title='Ink '+m.ink+' · '+(code || 'Open')+' · View in book'
    a.append(m.formSymbol || m.symbol,label)
    label.textContent=target?'Gap':code
    a.className=target?'gap':m.symbol==='?' || m.tentative?'unknown':''
    const half=target ? 12 : m.formSymbol ? 15 : code.length>=4 ? 13 : code.length===3 ? 10 : 9
    // Reserve the spot just below the pointer, even on a crowded line.
    let row=!target && Math.abs(left-w/2)<half+13 ? 1 : 0
    while(edges[row]!==undefined && left-half<edges[row]+1) row++
    edges[row]=left+half
    a.style.left=left+'px'
    a.style.top=row*rowHeight+'px'
    strip.append(a)
  }
  strip.style.height=edges.length*rowHeight+'px'
}
function redraw() {
  if(!photo) return
  for(const id of ['detail','map','line']) draw($(id),photo,item,id)
  const turn=((-item.angle+(flipped?180:0)+540)%360)-180
  $('angle').textContent=turn ? Math.abs(turn)+'° '+(turn>0?'clockwise':'anticlockwise') : 'Original angle'
  $('rotate').setAttribute('aria-pressed',String(flipped))
}
function paintSample(canvas,sample,whenMissing,mode='example') {
  return detailFor(sample).then(img=>img || imageFor(sample.scan)).then(img=>{
    if(!canvas.isConnected) return
    canvas.redraw=()=>draw(canvas,img,sample,mode)
    canvas.redraw()
  }).catch(whenMissing)
}
function readingParts() {
  return $('reading').value.split('+').map(part=>part.trim().replace(/^g?\s*(\d+)([ab]?)$/i,(_,n,s)=>'G'+n+s.toLowerCase()))
}
function form(code) {
  const span=document.createElement('span')
  span.className='form'
  span.textContent=guide[code].symbol
  return span
}
function hint(code) {
  const g=guide[code]
  if(!g) {
    $('hint').textContent='Use Add parts to combine signs in order. Only Save and next records a choice.'
    return
  }
  const name=document.createElement('strong')
  const tip={G9a:' · Open tip', G9b:' · Apparently closed tip'}[code] || ''
  name.append(form(code),' '+code+tip+'  ')
  $('hint').replaceChildren(name,g.outline)
}
function syncKey() {
  const parts=readingParts()
  for(const b of $('key').children) b.setAttribute('aria-pressed',String(parts.includes(b.dataset.code)))
  hint(parts.at(-1))
  // Echo the draft in order, even when it repeats the same sign.
  $('picked').replaceChildren()
  $('picked').hidden=!parts.every(code=>Object.hasOwn(guide,code))
  if($('picked').hidden) return
  for(const [i,code] of parts.entries()) {
    const btn=document.createElement('button'), canvas=document.createElement('canvas')
    btn.type='button'
    btn.title='Remove '+code+' from your reading'
    btn.setAttribute('aria-label',btn.title)
    btn.append(canvas,form(code),' '+code+' ×')
    btn.onclick=()=>{
      parts.splice(i,1)
      $('reading').value=parts.join('+')
      if(!parts.length) $('decision').value=''
      syncKey()
      feedback()
    }
    $('picked').append(btn)
    paintSample(canvas,guide[code].photos[0],()=>canvas.remove())
  }
}
function choose(code,append=false) {
  const prior=$('reading').value.trim()
  $('reading').value=append && prior ? prior+'+'+code : code
  $('decision').value='Group'
  syncKey()
  feedback('Selected '+$('reading').value+'. Save to record your choice.')
}
function makeKey() {
  return Promise.all(guideCodes.map(code=>{
    const g=guide[code], sample=g.photos[0], btn=document.createElement('button')
    const canvas=document.createElement('canvas')
    btn.type='button'
    btn.dataset.code=code
    btn.title='Ink '+sample.ink+' · '+g.outline+' '+g.check
    btn.append(canvas,form(code),sample.label)
    btn.onmouseenter=btn.onfocus=()=>hint(code)
    btn.onmouseleave=btn.onblur=()=>hint(readingParts().at(-1))
    btn.onclick=e=>choose(code,e.shiftKey || $('append').checked)
    $('key').append(btn)
    return paintSample(canvas,sample,()=>canvas.replaceWith('No photo'),'key')
  }))
}
function referenceButtons(extra) {
  const refs=item.refs.slice(0,3)
  // Supply an ordinary comparison where neither reader named a rival.
  if(refs.length===1) refs.push(refs[0]==='G1'?'G3':'G2')
  if(extra && !refs.includes(extra)) refs.splice(2,1,extra)
  $('examples').replaceChildren()
  const pending=[]
  for(const code of refs) {
    const g=guide[code], sample=g.photos[0], btn=document.createElement('button')
    const canvas=document.createElement('canvas'), link=document.createElement('small')
    canvas.setAttribute('aria-label','Guide photo for '+code)
    link.textContent='Ink '+sample.ink
    btn.dataset.code=code
    btn.append(canvas,form(code),' '+sample.label,link)
    btn.onclick=()=>describe(code)
    $('examples').append(btn)
    pending.push(paintSample(canvas,sample,()=>{link.textContent='Photo unavailable'}))
  }
  examplesReady=Promise.all(pending)
  describe(extra || refs[0])
}
function describe(code) {
  for(const b of $('examples').children) b.setAttribute('aria-pressed',String(b.dataset.code===code))
  const g=guide[code], link=document.createElement('a')
  link.href=bookLink(g.photos[0])
  link.target='_blank'
  link.rel='noopener'
  link.textContent='View '+code+' ↗'
  $('definition').replaceChildren(g.outline+' ',link)
  $('test').querySelector('p').textContent=g.check
  $('more').value=code
}
function reveal(show) {
  $('reveal').textContent=show?'Hide readings':'Show readings'
  $('reveal').setAttribute('aria-expanded',String(show))
  $('comparison').hidden=$('accept').hidden=!show
  $('intro').hidden=show
  if(!show) return
  $('proposal').textContent=item.proposal.replaceAll('+',' + ')
  const count=item.readers.filter(a=>a.reading.includes('[')).length
  $('confidence').textContent=['Both firm','One tentative','Both tentative'][count]
  $('reason').textContent=item.reason
  $('accept').textContent='Use '+item.proposal
  $('reports').open=$('test').open=false
  $('notes').replaceChildren()
  item.readers.forEach((a,i)=>{
    const title=document.createElement('h3'), raw=document.createElement('p'), note=document.createElement('p')
    title.textContent='Reader '+(i+1)+' · '+a.reading
    raw.textContent=a.observation
    note.textContent=a.note
    $('notes').append(title,raw,note)
  })
  referenceButtons()
}
function answer() {
  return {ink:item.ink,decision:$('decision').value,reading:$('reading').value.trim(),note:$('note').value.trim()}
}
function feedback(msg='') {
  $('feedback').textContent=msg+(!storageOK?' Browser storage unavailable. Export before closing.':'')
}
async function go(i) {
  if(!cases[i]) return
  if(item) drafts.set(item.ink,answer())
  const seq=++revision
  index=i
  item=cases[i]
  photo=null
  closeup=null
  flipped=false
  const c=item, page=scans[c.scan], [l,t,r,b]=c.box
  document.title='Ink '+c.ink+' · Folio '+label(c)+' · Voynich'
  history.replaceState(null,'','#'+c.ink)
  $('folio').textContent='Folio '+label(c)
  $('coord').textContent='x '+l+'–'+r+'   ·   y '+t+'–'+b
  $('run').textContent='Run '+c.run
  $('copy').textContent='Ink '+c.ink+' ⧉'
  $('open').href=bookLink(c)
  $('original').href='../../../'+page.source
  $('yale').href=page.yale
  $('prev').disabled=i===0
  $('next').disabled=i===cases.length-1
  $('save').textContent=i===cases.length-1?'Save choice':'Save and next →'
  const prior=drafts.get(c.ink) || saved.get(c.ink)
  for(const id of ['reading','decision','note']) $(id).value=prior?.[id] || ''
  $('append').checked=false
  syncKey()
  feedback(saved.has(c.ink)?'A choice is saved for this ink.':'')
  updateProgress()
  reveal(false)
  $('photos').style.visibility='hidden'
  $('photoState').textContent='Loading photograph…'
  $('save').disabled=true
  window.scrollTo(0,0)
  try {
    const [img,crop]=await Promise.all([imageFor(c.scan),detailFor(c)])
    if(seq!==revision) return
    photo=img
    closeup=crop
    redraw()
    $('photos').style.visibility=''
    $('photoState').textContent=!crop ? 'Lossless detail unavailable. Check the original TIFF for fine lines.' :
      img.naturalWidth!==page.width ? 'The context uses a lower-resolution overview.' : ''
    $('save').disabled=false
  } catch {
    if(seq===revision) $('photoState').textContent='Photograph unavailable. Check the local files.'
  }
}
function nextOpen() {
  for(let n=1;n<=cases.length;n++) {
    const i=(index+n)%cases.length
    if(!saved.has(cases[i].ink)) return go(i)
  }
  feedback('All choices saved. Export a copy for your records.')
}
$('form').onsubmit=e=>{
  e.preventDefault()
  const record=answer()
  if(!record.decision || (record.decision==='Group' && !record.reading)) {
    feedback('Enter a group or choose a decision before saving.')
    return
  }
  if(record.decision==='Group') {
    const parts=readingParts()
    if(parts.some(code=>!/^G[1-9]\d*[ab]?$/.test(code))) {
      feedback('Use a code such as G63 or G3 + G5. Put alternatives in the note.')
      return
    }
    record.reading=$('reading').value=parts.join('+')
  } else if(record.reading) {
    feedback('Move the alternative to the note or choose Assign group.')
    return
  }
  try {localStorage.setItem(storageKey+item.ink,JSON.stringify(record))} catch { storageOK=false }
  saved.set(item.ink,record)
  updateProgress()
  if(saved.size===cases.length || index===cases.length-1) nextOpen()
  else go(index+1)
}
$('reading').oninput=()=>{
  if($('reading').value.trim()) $('decision').value='Group'
  syncKey()
  feedback()
}
$('accept').onclick=()=>choose(item.proposal)
$('prev').onclick=()=>go(index-1)
$('next').onclick=()=>go(index+1)
$('skip').onclick=()=>go((index+1)%cases.length)
$('unseen').onclick=nextOpen
$('jump').onchange=()=>go(Number($('jump').value))
$('reveal').onclick=()=>reveal($('comparison').hidden)
$('rotate').onclick=()=>{flipped=!flipped;redraw()}
$('bounds').onchange=redraw
$('more').replaceChildren(...guideCodes.map(code=>new Option(code,code)))
$('more').onchange=()=>referenceButtons($('more').value)
$('copy').onclick=async()=>{
  const cur=item
  try {
    await navigator.clipboard.writeText(cur.ink)
    if(item===cur) $('copy').textContent='Copied '+cur.ink
  } catch {window.prompt('Copy ink number',cur.ink)}
}
function exportChoices() {
  return cases.filter(c=>saved.has(c.ink)).map(c=>({
    scan:c.scan, folio:label(c), run:c.run, ...saved.get(c.ink),
    proposal:c.proposal, readers:c.readers.map(a=>a.reading), box:c.box
  }))
}
$('export').onclick=()=>{
  const a=document.createElement('a')
  const file=new Blob([JSON.stringify(exportChoices(),null,2)+'\n'],{type:'application/json'})
  a.download='ms408-review-'+saved.size+'.json'
  a.href=URL.createObjectURL(file)
  a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),30000)
}
window.addEventListener('keydown',e=>{
  if(e.ctrlKey||e.altKey||e.metaKey||e.target.matches('input,textarea,select')) return
  if(e.key==='ArrowRight') go(index+1)
  if(e.key==='ArrowLeft') go(index-1)
  if(e.key.toLowerCase()==='r') $('reveal').click()
})
window.addEventListener('resize',()=>{
  redraw()
  for(const canvas of document.querySelectorAll('#key canvas,#picked canvas')) canvas.redraw?.()
  if(!$('comparison').hidden) for(const canvas of $('examples').querySelectorAll('canvas')) canvas.redraw?.()
})
function fromURL(){
  const target=cases.findIndex(c=>c.ink===location.hash.slice(1))
  const unreviewed=cases.findIndex(c=>!saved.has(c.ink))
  go(target>=0 ? target : Math.max(0,unreviewed))
}
window.addEventListener('hashchange',fromURL)
const keyReady=makeKey()
fromURL()

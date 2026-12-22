'use strict'
const get=id=>document.getElementById(id)
const node=(tag,text,cls)=>{
  const el=document.createElement(tag)
  if(text!=null) el.textContent=text
  if(cls) el.className=cls
  return el
}
const book=(n,id,part=1)=>'../parallel/index.html?lines#'+n+(id?'/0/'+id+'/'+part:'')
function link(label,url) {
  const a=node('a',label)
  a.href=url
  return a
}
async function plate(n) {
  const img=new Image()
  await new Promise((resolve,reject)=>{
    img.onload=resolve
    img.onerror=reject
    img.src='../parallel/plates/'+String(n).padStart(3,'0')+'.jpg'
  })
  return img
}
function crop(img,[x,y,w,h],cls) {
  const el=node('canvas',null,cls)
  el.width=w
  el.height=h
  el.getContext('2d').drawImage(img,-x,-y)
  return el
}
function card(entry,img,showAll) {
  const {folio,row,scan,marks,box,src,yale,note}=entry
  const section=node('article')
  const title=node('div',null,'links')
  const ref=node('div')
  ref.append(link('Local scan','../../'+src),' · ',link('Yale ↗',yale))
  title.append(node('h2','f'+folio+' · line '+row),ref)
  const overview=crop(img,box)
  overview.setAttribute('aria-label','f'+folio+', line '+row+' with neighbouring lines')
  const ctx=overview.getContext('2d')
  for(const [x,y,dir] of [[entry.x-8,entry.y,1],[entry.end+8,(marks.at(-1)[5][1]+marks.at(-1)[5][3])/2,-1]]) {
    const tx=x-box[0],ty=y-box[1]
    ctx.beginPath()
    ctx.moveTo(tx,ty)
    ctx.lineTo(tx-dir*48,ty-27)
    ctx.lineTo(tx-dir*48,ty+27)
    ctx.closePath()
    ctx.lineWidth=5
    ctx.strokeStyle='#fffbec'
    ctx.stroke()
    ctx.fillStyle='#ca450d'
    ctx.fill()
  }
  const start=showAll?0:Math.max(entry.focus-4,0)
  const picked=showAll?marks:marks.slice(start,start+8)
  const mainMark=marks[entry.focus-1]
  const left=Math.min(...picked.map(m=>m[5][0]))-13
  const right=Math.max(...picked.map(m=>m[5][2]))+13
  const top=Math.min(...picked.map(m=>m[5][1]))-12
  const bottom=Math.max(...picked.map(m=>m[5][3]))+16
  const width=right-left,height=bottom-top
  const detail=crop(img,[left,top,width,height],'detail')
  detail.setAttribute('aria-label','Enlargement of '+(showAll?'the complete row':'signs '+(start+1)+'–'+(start+picked.length)))
  const strip=node('div',null,'scroll')
  const inner=node('div',null,'inner')
  if(showAll) inner.style.minWidth=Math.max(width*1.35,picked.length*39)+'px'
  const symbols=node('div',null,'symbols')
  const highlight=node('div',null,'highlight')
  highlight.hidden=true
  const ink=node('div',null,'ink')
  ink.append(detail,highlight)
  for(const mark of picked) {
    const [id,code,variant,sign,doubt,rect,part]=mark
    const a=link(sign||'?',book(scan,id,part))
    if(doubt||code==='?') a.classList.add('unclear')
    if(mark===mainMark) a.classList.add('chosen')
    a.append(node('small',code))
    a.title='Ink '+id+' · '+code+(variant?' · '+variant:'')+' · x'+rect[0]+' y'+rect[1]
    function focus() {
      const [l,t,r,b]=rect
      Object.assign(highlight.style,{left:100*(l-left)/width+'%',width:100*(r-l)/width+'%',
        top:100*(t-top)/height+'%',height:100*(b-t)/height+'%'})
      highlight.hidden=false
    }
    if(mark===mainMark && entry.focus>1) {
      symbols.restore=focus
      focus()
    }
    a.onfocus=a.onpointerenter=focus
    a.onblur=a.onpointerleave=()=>{if(symbols.restore) symbols.restore(); else highlight.hidden=true}
    symbols.append(a)
  }
  inner.append(ink,symbols)
  strip.append(inner)
  const caption=node('div',null,'links')
  const x=mainMark[5][0],y=entry.focus===1?entry.y:(mainMark[5][1]+mainMark[5][3])/2
  caption.append(link('Ink '+mainMark[0],book(scan,mainMark[0],mainMark[6])),
    node('span','x'+x+' · y'+Math.round(y)+' · '+(showAll?'All '+marks.length+' signs':'Signs '+(start+1)+'–'+(start+picked.length))))
  section.append(title,overview,strip,caption,node('p',note))
  return section
}
let pos=0,complete=false,visible=false,generation=0
async function renderStars(ticket) {
  const box=get('strips')
  box.replaceChildren()
  box.classList.toggle('labels',visible)
  for(const s of stars.filter(s=>s.held===(get('phase').value==='held'))) {
    const img=await plate(s.n)
    if(ticket!==generation) return
    const row=node('div',null,'strip'),tiles=node('div',null,'tiles')
    const heading=node('b')
    heading.append(link('f'+s.folio,book(s.n)))
    for(const [x,y,fill,line,id] of s.items) {
      const a=link('',book(s.n,id))
      const label='f'+s.folio+' · x'+x+' y'+y+(line?' · near line '+line:' · unassigned')
      a.title=label
      a.setAttribute('aria-label',label)
      a.append(crop(img,[Math.round(x)-53,Math.round(y)-53,106,106]),node('small',fill))
      tiles.append(a)
    }
    row.append(heading,tiles)
    box.append(row)
  }
}
async function render() {
  const ticket=++generation
  document.body.dataset.ready='loading'
  const [route,n]=location.hash.slice(1).split('/')
  const active=['history','stars'].includes(route)?route:'pair'
  for(const page of document.querySelectorAll('main>section')) page.hidden=page.id!==active
  for(const a of document.querySelectorAll('nav a')) {
    if(a.hash.split('/')[0]==='#'+active) a.setAttribute('aria-current','page')
    else a.removeAttribute('aria-current')
  }
  if(active==='stars') await renderStars(ticket)
  if(active==='pair') {
    pos=pairs[Number(n)-1]?Number(n)-1:0
    get('choose').selectedIndex=pos
    const pair=pairs[pos]
    const cards=await Promise.all(pair.cards.map(async c=>card(c,await plate(c.scan),complete)))
    if(ticket!==generation) return
    get('lead').textContent=pair.description
    get('cards').replaceChildren(...cards)
    get('all').textContent=complete?'Show openings only':'Show complete rows'
  }
  if(ticket===generation) document.body.dataset.ready='true'
}
function refresh() {
  render().catch(error=>{
    document.body.dataset.ready='error'
    const target=document.querySelector('main>section:not([hidden])')
    target.append(node('p','Image unavailable. Check the local visual book plates.'))
    console.error(error)
  })
}
for(const [i,pair] of pairs.entries()) get('choose').add(new Option((i+1)+' · '+pair.title,i+1))
function move(delta){location.hash='pair/'+(1+(pos+delta+pairs.length)%pairs.length)}
get('choose').onchange=e=>location.hash='pair/'+e.target.value
get('back').onclick=()=>move(-1)
get('next').onclick=()=>move(1)
get('all').onclick=()=>{complete=!complete; refresh()}
get('phase').onchange=refresh
get('colour').onclick=()=>{
  visible=!visible
  get('strips').classList.toggle('labels',visible)
  get('colour').textContent=visible?'Hide classifications':'Reveal classifications'
}
window.addEventListener('hashchange',()=>{refresh(); window.scrollTo(0,0)})
refresh()

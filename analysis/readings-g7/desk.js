'use strict'
const get=id=>document.getElementById(id)
function node(tag,text,cls){
  const el=document.createElement(tag)
  if(text!=null)el.textContent=text
  if(cls)el.className=cls
  return el
}
function link(text,href){
  const el=node('a',text)
  el.href=href
  return el
}
const source=new Map()
function load(url){
  if(!source.has(url))source.set(url,new Promise((resolve,reject)=>{
    const image=new Image()
    image.onload=()=>resolve(image)
    image.onerror=reject
    image.src=url
  }))
  return source.get(url)
}
function jump(n,id,part=1){return '../parallel/index.html?lines#'+n+'/0/'+id+'/'+part}
async function card(id,note){
  const data=comparisons[id]
  const section=node('article')
  const head=node('div',null,'links'),ref=node('span')
  ref.append(link('Local',data.local),' · ',link('Yale ↗',data.yale))
  head.append(node('h2',data.where),ref)
  const scroll=node('div',null,'scroll'),inner=node('div',null,'inner'),ink=node('div',null,'ink')
  const canvas=node('canvas'),box=node('div',null,'highlight'),symbols=node('div',null,'symbols')
  const [x,y,w,h]=data.box
  const img=await load(data.src)
  canvas.width=w;canvas.height=h
  canvas.setAttribute('aria-label','Ink at '+data.where)
  canvas.getContext('2d').drawImage(img,data.origin[0]-x,data.origin[1]-y)
  box.hidden=true
  ink.append(canvas,box)
  for(const [j,[num,part,code,sign,l,t,r,b]] of data.marks.entries()){
    const a=link(sign,jump(data.scan,num,part))
    a.append(node('small',code))
    a.title='Ink '+num+(data.marks.filter(m=>m[0]===num).length>1?' · Part '+part:'')+' · x'+l+' y'+t
    if(code==='G7'||(id>=9 && id<=11 && j===0))a.className='chosen'
    if(data.scan===195 && code==='G3')a.className='other'
    if((id===2 && j===3)||(id===3 && j===4))a.className='conflict'
    if((id===3&&j===5)||(id===5&&j===0))a.className='muted'
    a.onfocus=a.onpointerenter=()=>{
      box.hidden=false
      Object.assign(box.style,{left:100*(l-x)/w+'%',top:100*(t-y)/h+'%',width:100*(r-l)/w+'%',height:100*(b-t)/h+'%'})
    }
    a.onblur=a.onpointerleave=()=>box.hidden=true
    symbols.append(a)
  }
  if(data.scan===195 && data.marks.length>10){
    const span=2180,ends=[]
    inner.style.width=span+'px'
    for(const [j,a] of [...symbols.children].entries()){
      const m=data.marks[j]
      const left=Math.max(0,Math.min(span-34,((m[4]+m[6])/2-x)/w*span-17))
      let lane=ends.findIndex(edge=>edge<=left)
      if(lane===-1)lane=ends.length
      ends[lane]=left+35
      a.style.left=left+'px'
      a.style.top=lane*54+'px'
    }
    symbols.style.height=ends.length*54+'px'
  }
  inner.append(ink,symbols)
  scroll.append(inner)
  const foot=node('div',null,'links')
  const start=data.marks[0]
  foot.append(link('Ink '+start[0],jump(data.scan,start[0])),node('span','x'+start[4]+' · y'+start[5]))
  section.append(head,scroll,foot)
  if(note)section.append(node('p',note))
  return section
}
const gallery=[
  ['The five signs below the green points of the plant also follow △ on f113r. Check the gap between the small oval and the double loop.',
   'The writing sits between two roots. We cannot tell which plant or part of a plant it describes.',
   'The shaft ends about 6 pixels before the first low pair. The gap after the oval is about 11 pixels in both examples. This could be two smaller units.',
   ['162','The two labels sit next to each other on this spread.'],['199','The red-centred star is beside the selected row.']],
  ['The neighbouring inscription gives a possible match if we exchange G63 and G64. Look at the dark orange signs.',
   'A faint high hook follows the descending stroke. This is the inscription immediately left of the first comparison.',
   'Two loops follow the descending stroke. Both readers doubted a full match. An old tentative gap also falls just before G64.',
   ['162','Compare the form beneath the green leaf with the one to its right.'],['201b','The row beside the red centre continues beyond the proposed match.']],
  ['On f103v, the same five signs follow two different initials four lines apart. This page belonged to the earlier group used to choose patterns.',
   'The red-centred star is beside this line. The high arm extends over several smaller forms.',
   'The first outline descends instead. The following five guides are identical in the book.',
   ['184','The two openings on the same page.'],['199','The later occurrence on f113r.']],
  ['Follow the upper tips. On line 37 the last two almost meet. All three are recorded as individual cups.',
   '△ ◆ ● ★ ✚ occurs three times in the indexed line. This one begins with ink 195036011.',
   'Two long uprights precede ● ● ● here. A faint bar between the last two remains possible. On line 38 four turns give ● ◆ ● before the double loop.',
   ['195','The three lines beside and below the red star.'],['195','The change of upright recurs elsewhere. The order varies from block to block.']]
]
function context([key,note]){
  const el=node('div'),image=node('img'),url='details/'+key+'.png',a=link('',url)
  image.src=url
  image.alt=note
  a.append(image)
  el.append(a,node('p',note))
  return el
}
function scores(mode){
  get('values').replaceChildren()
  for(const [name,...counts] of measures[mode]){
    const tr=node('tr')
    tr.append(node('td',name),...counts.map(pair=>node('td',pair.join(' / '))))
    get('values').append(tr)
  }
  for(const b of document.querySelectorAll('[data-mode]'))b.setAttribute('aria-pressed',String(b.dataset.mode===mode))
  const texts={
    exact:['All guides must agree.','One exact pharmaceutical match','The five signs after △ also appear in a label on scan 162. Other initials give two matches, and shifting the comparison one sign later also gives two.'],
    visual:['Allow one swap from G2/G5, G3/G7, G4/G6, G63/G64 or G54/G75, one unknown or one repeated slant gained or lost.',
      'Two matches on one illustrated spread','The second possible match changes G63 to G64. The photographs give little support for that swap. The same allowance increases matches after other initials.'],
    loose:['Allow any one substitution, including an unknown, or one repeated slant gained or lost.',
      'Many more chances to match','With 87 different pharmaceutical strings to choose from, one unrestricted change admits many unrelated hits. Fifteen of the 72 other openings match too.']
  }
  const [a,b,c]=texts[mode]
  get('explain').textContent=a
  get('summary').textContent=b
  get('decision').textContent=c
}
let generation=0
async function render(){
  const ticket=++generation
  document.body.dataset.ready='loading'
  const [tab,k]=location.hash.slice(1).split('/')
  const active=['test','line','readers'].includes(tab)?tab:'label'
  for(const s of document.querySelectorAll('main>section'))s.hidden=s.id!=='tab-'+active
  for(const a of document.querySelectorAll('nav a')){
    if(a.hash==='#'+active)a.setAttribute('aria-current','page')
    else a.removeAttribute('aria-current')
  }
  async function put(id,requests){
    const cards=await Promise.all(requests.map(([i,text])=>card(i,text)))
    if(ticket===generation)get(id).replaceChildren(...cards)
  }
  if(active==='label'){
    const i=gallery[Number(k)-1]?Number(k)-1:0
    get('pair').selectedIndex=i
    get('recount').hidden=i!==3
    document.querySelector('#tab-label h1').textContent=i===3?'One shaft or two?':'Does △ introduce an ingredient?'
    const [lead,a,b,c,d]=gallery[i]
    get('lead').textContent=lead
    if(i===3){
      const ctx=context(c)
      ctx.style.gridColumn='1/-1'
      ctx.querySelector('img').style.height='auto'
      ctx.append(link('Inspect all three rows →','#line'))
      get('context').replaceChildren(ctx)
    }else get('context').replaceChildren(context(c),context(d))
    const firstIndex=i===3?12:2*i
    await put('comparison',[[firstIndex,a],[firstIndex+1,b]])
  }
  if(active==='line')await put('lines',[[6],[7],[8]])
  if(active==='readers')await put('review',[
    [9,'Book G6 · Both readers chose G7. I favour G7 because I see the low return crossing the shaft, but no separate pair of cups crossing it at body level. The stroke above touches it.'],
    [10,'Book ? · Both chose G6. The high arm is pale. A G7 beside a separate hook still fits. I would keep this unresolved.'],
    [11,'Book ? · Both chose G63. The arch is visible, but its projecting foot is hard to separate from the next outline. I would keep both possibilities.']])
  if(ticket===generation)document.body.dataset.ready='true'
}
function refresh(){
  render().catch(error=>{
    document.body.dataset.ready='error'
    document.querySelector('main>section:not([hidden])').append(node('p','Image unavailable. Check the local plates and detail files.'))
    console.error(error)
  })
}
get('pair').onchange=()=>location.hash='label/'+(get('pair').selectedIndex+1)
for(const b of document.querySelectorAll('[data-mode]'))b.onclick=()=>scores(b.dataset.mode)
window.onhashchange=()=>{refresh();window.scrollTo(0,0)}
scores('exact')
refresh()

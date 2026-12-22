'use strict'
const get=id=>document.getElementById(id)
function el(tag,text,cls){
  const n=document.createElement(tag)
  if(text)n.textContent=text
  if(cls)n.className=cls
  return n
}
function link(text,url){
  const a=el('a',text)
  a.href=url
  return a
}
const labels={revised:'Revised',open:'Open',retained:'Retained',agree:'Readers agree'}
const jump=(scan,id,part=1)=>'../../parallel/index.html?lines#'+scan+'/0/'+id+'/'+part
function card(c){
  const {scan,ids,line,marks,action,note,box,panel,tile,readers}=c
  const [folio,local,yale]=sources[scan], [x,y,w,h]=box
  const article=el('article'), title=el('div','','links')
  article.dataset.ink=ids[0]
  title.append(el('h2','f'+folio+(line?' · Line '+line:'')),el('span',labels[action],'status '+action))
  const ink=el('div','','ink'),img=el('img','','sheet'),rect=el('div','','highlight')
  img.alt='Yale colour scan of f'+folio+' near ink '+ids[0]
  let sheet=panel,position=tile
  if(c.follow){
    const row=(tile-1)%12
    sheet=panel+'-'+(tile>12?2:1)
    position=row+1
    img.src='recheck/sheets/'+sheet+'.png'
    img.style.left=-(row%3*286+8)/w*100+'%'
    img.style.top=-(Math.floor(row/3)*160+6)/h*100+'%'
    img.style.width=856/w*100+'%'
    ink.style.aspectRatio=w+'/'+h
  }else{
    img.src='plates/panel'+panel+'.png'
    img.style.left=-(tile-1)%4*238/w*100+'%'
    img.style.top=-Math.floor((tile-1)/4)*134/h*100+'%'
    img.style.width=(w*4+30)/w*100+'%'
  }
  rect.hidden=true
  ink.append(img,rect)
  const signs=el('div','','symbols')
  for(const [id,part,code,sign,l,t,r,b,selected] of marks){
    const a=link(sign,jump(scan,id,part))
    a.append(el('small',code))
    a.title='Ink '+id+' · Part '+part+' · x'+l+' y'+t
    if(selected)a.className='chosen'
    a.onfocus=a.onpointerenter=()=>{
      rect.hidden=false
      Object.assign(rect.style,{left:(l-x)/w*100+'%',top:(t-y)/h*100+'%',width:(r-l)/w*100+'%',height:(b-t)/h*100+'%'})
    }
    a.onblur=a.onpointerleave=()=>{rect.hidden=true}
    signs.append(a)
  }
  article.append(title,ink,signs)
  if(action==='revised'){
    const before=el('div','','before')
    before.append('Earlier  ',el('b',c.old),'   →   Current  ',el('b',marks.filter(m=>m[8]).map(m=>m[3]).join(' ')))
    article.append(before)
  }
  if(note)article.append(el('p',note))
  const foot=el('div','','links foot'),numbers=el('div','Ink ','number')
  ids.forEach((id,j)=>numbers.append(j?' · ':'',link(id,jump(scan,id))))
  foot.append(numbers,link('Yale ↗',yale))
  const details=el('details')
  details.append(el('summary','Compare reader observations'))
  if(c.follow){
    for(const [i,[reading,confidence,other,obs]] of c.follow.observations.entries()){
      const p=el('p')
      const tag=reading==='NONE'?'Part of neighbour':reading
      p.append(el('b','With dictionary '+(i+1)+' · '+tag+' · '+confidence),el('br'),obs)
      if(other!=='-' && other!=='?')p.append(el('br'),el('small','Alternative · '+other))
      details.append(p)
    }
    if(readers.length)details.append(el('b','Earlier count without the key'))
  }
  readers.forEach(([count,links,certainty,obs],i)=>{
    const p=el('p')
    const bar=links==='-'?'no bar':links==='?'?'bar unclear':'bar after cup '+links
    p.append(el('b','Reader '+(i+1)+' · '+count+' low · '+bar+' · '+certainty),el('br'),obs)
    details.append(p)
  })
  if(['195037042','195037053','195038037','195038041'].includes(ids[0])){
    details.append(link('Third reading','readers/right-a.md'),' · ',link('Fourth reading','readers/right-b.md'))
  }
  const sourcesLine=el('p')
  sourcesLine.append(link('Local TIFF',local),' · x'+x+' y'+y+' · '+w+' × '+h+' · ',link('Sheet '+sheet+', tile '+position,img.src))
  details.append(sourcesLine)
  article.append(foot,details)
  return article
}
const groups={latest:c=>c.follow && c.action==='revised',recheck:c=>c.follow?.kind==='recheck',
  pending:c=>c.follow?.kind==='recheck' && c.action==='open',raised:c=>c.follow?.previous==='next_G5',
  controls:c=>c.follow?.kind==='comparison',revised:c=>c.action==='revised',passage:c=>c.section==='passage',open:c=>c.action==='open',agree:c=>c.action==='agree',
  retained:c=>c.action==='retained',page:c=>c.scan==='195',comparison:c=>c.scan!=='195',all:()=>true}
const main=['195036019','195037019','195038015']
const rank=c=>main.includes(c.ids[0])?main.indexOf(c.ids[0]):c.action==='revised'?3:4
function render(){
  const [key,number]=location.hash.slice(1).split('/')
  const query=get('search').value.trim(),tab=query?'all':Object.hasOwn(groups,key)?key:'revised'
  const items=cupCases.filter(c=>groups[tab](c) && (!query||c.ids.some(id=>id.includes(query))))
  if(tab==='pending'||tab==='recheck')items.sort((a,b)=>rank(a)-rank(b))
  if(tab==='passage')items.sort((a,b)=>rank(a)-rank(b))
  const last=Math.max(1,Math.ceil(items.length/6))
  const n=Math.max(1,Math.min(last,parseInt(number,10)||1))
  const start=(n-1)*6
  for(const a of document.querySelectorAll('nav a')){
    if(a.hash==='#'+tab)a.setAttribute('aria-current','page')
    else a.removeAttribute('aria-current')
  }
  get('summary').textContent=items.length?(start+1)+'–'+Math.min(start+6,items.length)+' of '+items.length+' locations':'No matching ink number'
  get('gallery').replaceChildren(...items.slice(start,start+6).map(card))
  get('prev').disabled=n===1
  get('next').disabled=n===last
  for(const [id,d] of [['prev',-1],['next',1]])get(id).onclick=()=>{location.hash=tab+'/'+(n+d)}
}
for(const a of document.querySelectorAll('nav a'))a.onclick=()=>{get('search').value='';render()}
get('search').oninput=()=>{if(location.hash!=='#all')location.hash='all';render()}
get('top').onclick=e=>{e.preventDefault();get('controls').scrollIntoView()}
window.addEventListener('hashchange',()=>{render();window.scrollTo(0,0)})
render()

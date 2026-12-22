'use strict'
const get=id=>document.getElementById(id)
function element(tag,txt='',cls=''){
  const el=document.createElement(tag)
  el.textContent=txt
  if(cls)el.className=cls
  return el
}
function link(text,href){
  const a=element('a',text)
  a.href=href
  return a
}
const jump=(n,id,part=1)=>'../parallel/index.html?lines#'+n+'/0/'+id+'/'+part
function diagram(n,first,doubt){
  const svg=document.createElementNS('http://www.w3.org/2000/svg','svg')
  svg.setAttribute('viewBox','0 0 124 43')
  svg.setAttribute('aria-hidden','true')
  function path(d,col,dashed=false){
    const p=document.createElementNS(svg.namespaceURI,'path')
    for(const [a,b] of Object.entries({d,fill:'none',stroke:col,'stroke-width':3.7,'stroke-linecap':'round'}))p.setAttribute(a,b)
    if(dashed)p.setAttribute('stroke-dasharray','4 5')
    svg.append(p)
  }
  const start=n===4?8:21
  for(let i=0;i<n;i++)path('M'+(start+16+29*i)+' 13c-22 0 -21 27 0 19','#1d4d40')
  if(first)path('M'+(start+13+29*(first-1))+' 13h28','#b4571e',doubt)
  return svg
}
function card(id,observation){
  const {scan,folio,row,local,yale,png,box,marks,reads}=photos[id]
  const [x,y,w,h]=box
  const article=element('article'),top=element('div','','links'),refs=element('div')
  refs.append(link('Local',local),' · ',link('Yale ↗',yale))
  top.append(element('h2','f'+folio+' · Line '+row),refs)
  const ink=element('div','','ink'),img=element('img'),rect=element('div','','highlight')
  img.alt='Ink '+id+' on f'+folio+', line '+row
  img.width=w
  img.style.height='auto'
  img.style.aspectRatio=w+'/'+h
  img.src=png
  rect.hidden=true
  ink.append(img,rect)
  const labels=element('div','','symbols')
  for(const [number,part,code,sign,l,t,r,b] of marks){
    const a=link(sign,jump(scan,number,part))
    a.append(element('small',code))
    a.title='Ink '+number+(marks.filter(m=>m[0]===number).length>1?' · Part '+part:'')+' · x'+l+' y'+t
    if(number==id)a.className=code==='G7'?'chosen':'double'
    else if(['G2','G296','G5'].includes(code))a.className='low'
    else if(code.endsWith('?'))a.className='unclear'
    a.onfocus=a.onpointerenter=()=>{
      rect.hidden=false
      Object.assign(rect.style,{left:(l-x)/w*100+'%',top:(t-y)/h*100+'%',width:(r-l)/w*100+'%',height:(b-t)/h*100+'%'})
    }
    a.onblur=a.onpointerleave=()=>{rect.hidden=true}
    labels.append(a)
  }
  article.append(top,ink,labels)
  if(observation){
    const desc=element('div','','note')
    desc.append(diagram(...observation.slice(1)),element('span',observation[0]))
    article.append(desc)
  }
  const foot=element('div','','links number')
  foot.append(link('Ink '+id,jump(scan,id,marks.find(m=>m[0]==id)[1])),link('x'+x+' · y'+y+' ↗',png))
  article.append(foot)
  if(reads){
    const detail=element('details')
    detail.append(element('summary','Both reader accounts'))
    for(const [i,[text,shaft,count,bar]] of reads.entries()){
      const p=element('p')
      p.append(element('b','Reader '+(i+1)+' · '+shaft+' shaft'+(shaft==='1'?'':'s')+' · '+count+' low · Bar '+bar),element('br'),text)
      detail.append(p)
    }
    article.append(detail)
  }
  return article
}
const first=['Three turns. A heavy bar joins the first two.',3,1,false]
get('first').append(card(195036018,first),card(195037018,['Three separate cups. The last two tips almost meet.',3,0,false]),card(195038014,['Four turns. A bar joins the middle two.',4,2,false]))
get('neighbors').append(card(195037012),card(195037025),card(195037030))
get('extra').append(card(195036011,['Three turns. The first pair has a thin rising link.',3,1,false]),card(195036048,['Three likely turns. The middle one is short and thick.',3,1,false]))
get('known').append(card(203019050,['Two shafts. The bar spans the first two of three low turns.',3,1,false]),card(203019057,['One shaft. Again the first two of three turns share a bar.',3,1,false]))
get('examples').append(card(199016001),card(199016025),card(199016051))
const specific={
  7:'This is a plausible reversal. Both readers saw a bar after ■. After △ one saw separate curves, and the other saw a pale trace that might join their tops.',
  9:'The right shaft of ■ bends to the right. Both readers counted one scoop after it. Counting the bend itself would give two.',
  20:'Both readers saw a small third turn between the joined pair and ★ after △. The book now shows it as ●. This comparison no longer holds the count fixed.',
  25:'The preceding oval and the following ★ ✚ match in the guide. On the left the arm curls back above a small open oval. On the right a stroke reaches the oval from farther left. The high forms and the joining bar both change, so this is a poor basis for translating one sign in isolation.',
  32:'Both readers saw two separate tops in each photograph. The book now shows ● ● on the left too. The two tall forms can both precede curves with separate tops.'
}
function short(p){return 'Pair '+p.id+' · f'+photos[p.a].folio+' · '+(p.verified?'Confirmed':'Review')}
for(const p of pairs)get('pick').add(new Option(short(p),String(p.id)))
function route(){
  const [tab,arg]=location.hash.slice(1).split('/')
  const active=['pair','control','heading','test'].includes(tab)?tab:'turns'
  for(const sect of document.querySelectorAll('main>section'))sect.hidden=sect.id!=='section-'+active
  for(const a of document.querySelectorAll('nav a')){
    if(a.hash.split('/')[0]==='#'+active)a.setAttribute('aria-current','page')
    else a.removeAttribute('aria-current')
  }
  if(active==='pair'){
    const p=pairs[Number(arg)-1]||pairs[24]
    get('pick').value=String(p.id)
    get('lead').textContent=(p.direction===1?'The original index put the bar beside △ G7.':'The original index put the bar beside ■ G3, the less frequent arrangement in this comparison.')+' '+(p.same?'The neighbouring guides matched.':'At least one neighbouring guide differed.')
    get('paired').replaceChildren(card(p.a),card(p.b))
    const result=p.verified?'Both readers confirmed the shafts, two curves and the upper link on just the left.':!p.counts?'The readers could not confirm two curves on each side.':'Both readers counted two low curves on each side. The placement of the bar remains in doubt.'
    get('verdict').textContent=specific[p.id]||result
  }
  window.scrollTo(0,0)
}
get('pick').onchange=()=>location.hash='pair/'+get('pick').value
for(const [id,n] of [['prev',-1],['next',1]])get(id).onclick=()=>location.hash='pair/'+((get('pick').selectedIndex+pairs.length+n)%pairs.length+1)
addEventListener('hashchange',route)
route()

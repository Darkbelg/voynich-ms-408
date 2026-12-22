'use strict'
const topics={
  arches:['Striped arches','Follow-up · f82v','Do these signs name an arch?',
    'Both inscriptions on f82v sit beside coloured arches. Two readers saw a leftward projection on the second sign in both places. Compare that detail on f73r and the foldout. Keeping it separate changes which matches survive.',
    '14 complete runs','Only four occupy a line of their own. The f73r form lacks the projection. Ring 4 retains it, but shows scallops and blue marks. Neither repeats the distinctive striped arch.','G87 G3 G296 G64 G57 G54'],
  taper:['Pointed roots','Pharmaceutical · f99v','Which drawing owns the label?',
    'A jar and a red root flank the upper inscription. The same six recorded groups occur beside the hole, with a different head on the second sign. On the reserved leaves the two complete matches both occur on scan 162.',
    'One agreed test root','Above the toothed red root on f101v the last three groups could fit, the first of them tentatively. Two fresh readers left all three obscured locations at the beginning open.','G87 G3 G87 G54 G64 G75'],
  vessel:['Vessels','Pharmaceutical · f99r and f99v','Do the first four signs identify a vessel?',
    'The opening occurs on a container top and on a painted band. In the reserved material, 12 runs start the same way. The two nearest agreed objects within the chosen radius are both roots. One match lies in running text.',
    '0 of 35 vessel tops','No eligible match falls within 260 pixels of an agreed mouth. A caption painted farther down the side could escape this test. The same four signs occur beside people and a channel.','G87 G3 G57 G63'],
  flow:['Water and bodies','Anatomical · f75r–84v','A pipe, a flow or a common beginning?',
    'The first two signs recur beside a join, a vertical stream and an outlet. They also begin a caption by a pool. The two f84v inscriptions share a longer stretch that occurs outside a wheel on f57v and in plant prose on f23v.',
    '3 of 14 versus 1 of 25','On the reserved pages the pair occurs in three captions assigned to conduits and one assigned to something else. Only two scans offer a direct comparison between competing settings with a hit.','G64 G57'],
  opening:['Outlet test','Follow-up · all 20 matches','Does this opening predict an outlet?',
    'The first three groups recur by a stream on f82r and a spray on f83r. Each pair below shows an inscription starting with these groups and a comparison from the same scan. Both occupy a segment on their own in the index.',
    'No stream at 13 of 13 outside the figure pages','Both readers saw flow in 6 of 7 figure settings and 5 of 7 comparisons. Elsewhere both saw none in either set. Open their notes beneath each strip. They inspected shuffled photographs within 250 original pixels of each centre.','G64 G57 G63'],
  star:['Stars and figures','Astronomical · f68r and f71r','Is this a word for a star?',
    'Two short inscriptions beside stars on f68r share four groups. All four recur between outlets on f77r and on a ring on f71r. We tested the first two signs beside figures holding stars against other writing on the same scan.',
    '25 of 43 versus 22 of 43','With each comparison used once and lengths within one sign, the pair is nearly as common elsewhere. Restricting the test to clear boundaries gives 16 of 28 versus 18 of 28.','G87 G3'],
  plant:['Botanical colour','Botanical · reserved leaves first','Can the writing predict a red flower or fruit?',
    'The first three cards show all the reserved pages with this complete sequence. Only f6r has a red or pink head. The pictures above show the plant feature. The strips below show the writing elsewhere on the same page.',
    '5 of 5 became 1 of 3','Every development page with this sequence had red or pink on a flower or fruit. Two of the three fresh examples show blue. All three have at least one uncertain boundary.','G5 G296 G87 G63']
}
const $=id=>document.getElementById(id)
const link=(text,url)=>{
  const a=document.createElement('a')
  a.href=url
  a.target='_blank'
  a.rel='noopener'
  a.textContent=text
  return a
}
const node=(tag,cls,text='')=>{
  const e=document.createElement(tag)
  e.className=cls
  e.textContent=text
  return e
}
let current,views=[]
const normalize=code=>code.replace(/[ab]$/,'')
function makeView(c,term){
  const block=node('article','')
  const heading=node('div','head')
  const inkURL=ink=>'../parallel/index.html#'+c.n+'/0/'+ink
  heading.append(node('strong','',c.label),node('span','','f'+c.folio.replaceAll(' (part)','')))
  const scene=node('canvas','scene'),strip=node('canvas','strip')
  scene.setAttribute('aria-label','Illustrated context for '+c.r)
  strip.setAttribute('aria-label','Ink in run '+c.r)
  const signs=node('div','signs')
  const seq=c.signs.map(m=>normalize(m[2]))
  const p=term.split(' ')
  const start=seq.findIndex((g,i)=>p.every((e,j)=>seq[i+j]===e))
  c.signs.forEach(([ink,symbol,code,box,tentative],i)=>{
    const a=link(symbol,inkURL(ink))
    a.append(node('small','',code==='?'?'Open':code))
    a.title='Ink '+ink+' · x '+box[0]+'–'+box[2]+' · y '+box[1]+'–'+box[3]
    if(start>=0&&i>=start&&i<start+p.length&&(!c.reports||!start))a.className='match'
    if(tentative||code==='?')a.className='unknown'
    signs.append(a)
  })
  const meta=node('div','meta')
  meta.append(node('span','','Run '+c.r+' · '+c.gaps.join(' / ')),
    link('In book ↗',inkURL(c.signs[0][0])),link('TIFF','../../'+c.source),link('Yale ↗',c.yale))
  block.append(heading,scene,strip,signs)
  if(c.head){
    const status=x=>({'1':'yes','0':'no','?':'unclear'})[x] || 'unclear'
    const pair=k=>['a','b'].map(w=>status(c.head[k+'_'+w])).join(' / ')
    block.append(node('p','readers','Left projection on G3 · '+pair('projection')+'　 Closed · '+pair('closed')))
  }
  if(c.reports){
    const notes=node('details','readers')
    notes.append(node('summary','','Read both descriptions'))
    c.reports.forEach((v,i)=>notes.append(node('p','',(i?'B · ':'A · ')+v)))
    block.append(notes)
  }
  block.append(meta)
  $('cases').append(block)
  const img=new Image()
  const bounds=c.signs.map(s=>s[3])
  function draw(canvas,context){
    const w=canvas.clientWidth,h=canvas.clientHeight
    if(!img.naturalWidth||!w||!h||!canvas.isConnected)return
    const ratio=Math.min(devicePixelRatio,2)
    canvas.height=h*ratio
    canvas.width=w*ratio
    const ctx=canvas.getContext('2d')
    const angle=context||!$('turn').checked?0:-c.angle*Math.PI/180
    const [x,y]=c.center
    const C=Math.cos(angle),S=Math.sin(angle)
    let dx=0,dy=0
    for(const [l,t,r,b] of bounds)for(const u of [l-x,r-x])for(const v of [t-y,b-y]){
      dx=Math.max(dx,Math.abs(u*C-v*S))
      dy=Math.max(dy,Math.abs(u*S+v*C))
    }
    const scale=context?w/c.span:Math.min((w-18)/(2*dx+21),(h-10)/(2*dy+12))
    const cx=context?Math.max(w/(2*scale),Math.min(c.xy[0],c.width-w/(2*scale))):x
    const cy=context?Math.max(h/(2*scale),Math.min(c.xy[1],c.height-h/(2*scale))):y
    ctx.scale(ratio,ratio)
    ctx.translate(w/2,h/2)
    ctx.rotate(angle)
    ctx.scale(scale,scale)
    ctx.translate(-cx,-cy)
    ctx.imageSmoothingQuality='high'
    ctx.drawImage(img,0,0,c.width,c.height)
    if($('bounds').checked){
      ctx.translate(x,y)
      ctx.rotate(-angle)
      const length=(context?7:9)/scale
      const rx=dx+3/scale,ry=dy+3/scale
      ctx.beginPath()
      for(const i of [1,-1])for(const j of [1,-1]){
        ctx.moveTo(i*(rx-length),j*ry)
        ctx.lineTo(i*rx,j*ry)
        ctx.lineTo(i*rx,j*(ry-length))
      }
      ctx.lineWidth=3.5/scale;ctx.strokeStyle='#fff9eb';ctx.stroke()
      ctx.lineWidth=1.6/scale;ctx.strokeStyle='#993809';ctx.stroke()
    }
  }
  const paint=()=>{draw(scene,true);draw(strip,false)}
  img.onload=()=>{paint();block.dataset.loaded='yes'}
  img.onerror=()=>block.append(node('p','error','Plate missing. Inspect the local TIFF.'))
  img.src='../parallel/plates/'+String(c.n).padStart(3,'0')+'.jpg'
  return paint
}
function loadTopic(){
  const [requested,number]=location.hash.slice(1).split('/')
  current=Object.hasOwn(topics,requested)?requested:'arches'
  document.body.dataset.topic=current
  $('pairs').hidden=current!=='opening'
  let visible=cards[current]
  if(current==='opening'){
    const pair=Math.max(1,Math.min(visible.length/2,parseInt(number,10)||1))
    $('prev').disabled=pair===1
    $('next').disabled=pair===visible.length/2
    $('pair').value=pair
    visible=visible.slice(2*pair-2,2*pair)
  }
  const [,kicker,title,finding,stat,detail,key]=topics[current]
  for(const a of document.querySelectorAll('nav a'))a.setAttribute('aria-current',a.hash==='#'+current?'page':'false')
  document.querySelector('h1').textContent=title
  for(const [id,value] of Object.entries({kicker,finding,stat,detail}))$(id).textContent=value
  $('count').textContent=visible.length+' views'
  $('cases').replaceChildren()
  views=visible.map(c=>makeView(c,key))
  window.scrollTo(0,0)
}
for(let i=0;i<cards.opening.length;i+=2){
  const c=cards.opening[i], k=1+i/2
  $('pair').add(new Option(k+' / '+cards.opening.length/2+' · f'+c.folio.split(' ')[0]+' · '+c.r,k))
}
$('pair').onchange=()=>location.hash='opening/'+$('pair').value
$('prev').onclick=()=>location.hash='opening/'+(Number($('pair').value)-1)
$('next').onclick=()=>location.hash='opening/'+(Number($('pair').value)+1)
for(const [id,entry] of Object.entries(topics)){
  const a=node('a','',entry[0])
  a.href='#'+id
  document.querySelector('nav').append(a)
}
window.addEventListener('hashchange',loadTopic)
$('bounds').onchange=$('turn').onchange=window.onresize=()=>views.forEach(fn=>fn())
loadTopic()

'use strict'
const $=id=>document.getElementById(id)
const names=['Sky','Zodiac','Full plants','Roots and jars','Baths and figures','Final text','Other diagrams','Other writing']
const hints={
  '▲■◉▲◈':'Both readers saw the mark above the low bar in all four places. On f72r1 the preceding bare pair ◆ is very close. On f23v the last hook fades. Both plant passages continue into other writing.',
  '▲■✦□✦▼▼▷':'Compare the second pocket on f72r2 and f94r. On f71v a break may leave an extra free slant. Four more examples outside the sky and plant pages appear when a possible gap after □ is ignored.',
  '✚■◆●▲★✚':'Two readers saw an extra open cup on f53v and f69r. On f68r it is hard to distinguish that cup from the following ring. Treat this match cautiously.',
  '★✦▼▼▷':'874 whole groups on 190 scans. It ranks first even with clear gaps on both sides. A pocket and its first leg can look separate, so check the joins.',
  '⊕':'The symbol is a lookup code. The ink looks like an angular box. It may divide the ring. It appears once and has no plant match.',
  '●■●●✚':'Both readers flagged a possible crossing on f51r and a round opening on f70v2. The two less clearly spaced examples look closer.'
}
const firm=r=>!(r[7]+r[8]).includes('possible')
const catalog=forms.map(([signs,codes,rows,joined,embedded],i)=>{
  let n=names.map((_,j)=>rows.filter(r=>r[10]===j).length)
  let sky=n[0]+n[1],plant=n[2],other=rows.length-sky-plant
  let rare=!!plant&&!other,both=rare&&rows.some(r=>r[10]<2&&firm(r))&&rows.some(r=>r[10]===2&&firm(r))
  return {id:i+1,signs,codes,rows,n,sky,plant,other,joined,embedded,
    filters:{all:true,rare,match:plant,missing:!plant,firm:both,strict:both&&!joined&&!embedded,
      star:rows.some(r=>r[9]==='star'),figure:rows.some(r=>r[9]==='figure'),band:rows.some(r=>r[9].startsWith('band'))}}
})
let selected,offset=0,generation=0
const chunk=6
function choose(id){
  selected=catalog[id-1]
  const f=selected
  for(const b of document.querySelectorAll('[data-pick]'))b.setAttribute('aria-pressed',+b.dataset.pick===id)
  for(const b of document.querySelectorAll('#list [aria-pressed=true]'))b.setAttribute('aria-pressed','false')
  const active=$('item'+id)
  if(active)active.setAttribute('aria-pressed','true')
  history.replaceState(null,'','#'+id)
  $('detail').hidden=false
  $('ref').textContent='Form '+id+' · '+f.rows.length+' exact occurrences'
  $('chosen').textContent=f.signs
  $('codes').textContent=f.codes
  $('stats').textContent=names.map((s,i)=>s+' '+f.n[i]).join('   ·   ')
  $('note').textContent=hints[f.signs]|| (f.plant?'Beyond the exact groups, the same sequence occurs elsewhere '+f.joined+' times across doubtful spaces and '+f.embedded+' times inside longer groups.':'No whole match in the plant pages. Incomplete groups remain open.')
  $('where').replaceChildren(new Option('All locations','all'))
  names.forEach((s,i)=>{if(f.n[i]||alternatives[f.id]?.some(([r])=>r[10]===i))$('where').add(new Option(s,String(i)))})
  $('firm').checked=false
  const alt=alternatives[id]||[]
  $('alternate').innerHTML=alt.length?'<label><input id="extra" type="checkbox" checked> Include '+alt.length+' alternative '+(alt.length===1?'division':'divisions')+' below</label>':''
  if(alt.length)$('extra').onchange=reset
  reset()
}
function filter(force){
  let term=$('find').value.trim().toLowerCase().replace(/\s+/g,' ')
  const rows=catalog.filter(f=>f.filters[$('subset').value]&&(!term||f.signs.includes(term)||(' '+f.codes.toLowerCase()+' ').includes(' '+term+' ')||f.rows.some(r=>r[1]===term||String(r[4])===term)))
  $('list').innerHTML=rows.map(f=>'<button id="item'+f.id+'" data-id="'+f.id+'"><span class="signs">'+f.signs+'</span><span>'+f.sky+'</span><span>'+f.plant+'</span><span>'+f.other+'</span></button>').join('')
  $('found').textContent=rows.length+' groups'
  $('detail').hidden=!rows.length
  if(!rows.length)return
  const id=force|| (rows.includes(selected)?selected.id:rows[0].id)
  choose(id)
  const b=$('item'+id)
  $('list').scrollTop=b.offsetTop-$('list').firstElementChild.offsetTop-70
}
function reset(){offset=0;show()}
function show(){
  const f=selected
  let rows=f.rows.map(r=>[r,'whole',f.signs])
  if($('extra')?.checked)rows=rows.concat(alternatives[f.id])
  rows=rows.filter(([r])=>($('where').value==='all'||r[10]===+$('where').value)&&(!$('firm').checked||firm(r)))
  const page=rows.slice(offset,offset+chunk)
  $('prev').disabled=!offset
  $('next').disabled=offset+chunk>=rows.length
  $('total').textContent=rows.length?(offset+1)+'–'+(offset+page.length)+' of '+rows.length+' locations':'No locations with this filter'
  $('cards').replaceChildren()
  const run=++generation
  const targets=page.map(([r,type,context])=>{
    const [n,p,seg,w,ink,box,ccw,left,right,site,sec]=r
    let label=type==='whole'?(site==='star'?'Star inscription':site==='figure'?'Figure caption':site.startsWith('band')?'Zodiac band':names[sec]):type==='joined'?'Possible gap':'Inside a longer group'
    let a=document.createElement('article')
    let url='../../parallel/index.html#'+n+'/0/'+ink
    a.innerHTML='<div class="line"><b>'+p+' · '+label+'</b><a href="'+url+'">Ink '+ink+' ↗</a></div><canvas role="img" aria-label="Photograph of '+p+', ink '+ink+'"></canvas><div class="signs">'+context.replaceAll(' ','   ')+'</div><div class="meta">'+left+' · '+right+'</div><div class="foot"><span>Scan '+n+' · segment '+seg+'</span><a href="../'+sources[n][0]+'">Local TIFF</a><a href="'+sources[n][1]+'">Yale ↗</a></div>'
    $('cards').append(a)
    const canvas=a.querySelector('canvas')
    const [x,y,a1,b1]=box.split(' ').map(Number)
    const w0=Math.max(410,Math.round(Math.hypot(a1-x,b1-y)+160))*($('wide').checked?2:1)
    canvas.width=w0;canvas.height=Math.round(w0*.51)
    return {canvas,n,x0:(x+a1)/2,y0:(y+b1)/2,ccw}
  })
  window.paintDone=paint(targets,run)
}
async function paint(targets,run){
  for(const {canvas,n,x0,y0,ccw} of targets){
    if(generation!==run)return
    const pic=new Image()
    const ready=new Promise((resolve,reject)=>{pic.onload=resolve;pic.onerror=reject})
    pic.src='../../parallel/plates/'+String(n).padStart(3,'0')+'.jpg'
    try{await ready}catch(e){canvas.replaceWith('Colour plate unavailable. Open the local TIFF.');continue}
    if(generation!==run)return
    let ctx=canvas.getContext('2d')
    ctx.translate(canvas.width/2,canvas.height/2)
    ctx.rotate(-ccw*Math.PI/180)
    ctx.drawImage(pic,-x0,-y0)
    canvas.dataset.ready='true'
  }
}
$('list').onclick=e=>{let b=e.target.closest('button');if(b)choose(+b.dataset.id)}
$('picks').onclick=e=>{if(e.target.dataset.pick){$('find').value='';$('subset').value='all';filter(+e.target.dataset.pick)}}
$('subset').onchange=$('find').oninput=()=>filter()
$('where').onchange=$('firm').onchange=reset
$('wide').onchange=show
$('prev').onclick=()=>{offset-=chunk;show()}
$('next').onclick=()=>{offset+=chunk;show()}
function route(){let id=+location.hash.slice(1);$('subset').value='all';$('find').value='';filter(catalog[id-1]?id:22)}
window.onhashchange=route
route()

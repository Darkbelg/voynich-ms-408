const el=id=>document.getElementById(id)
const filters=['group','form','gap','set']
let start=0,serial=0
const link=(s,i)=>'../parallel/index.html#'+s.scan+'/0/'+i
const firm=s=>!(s.left+s.right).includes('possible')
function draw(canvas,img,s){
  const [x,y,r,b]=s.box,w=r-x,h=b-y
  const rad=-s.angle*Math.PI/180
  const dw=Math.abs(w*Math.cos(rad))+Math.abs(h*Math.sin(rad))
  const dh=Math.abs(w*Math.sin(rad))+Math.abs(h*Math.cos(rad))
  const scale=Math.min(930/(dw+25),350/(dh+14))
  canvas.width=930;canvas.height=350
  const strip=canvas.closest('article').querySelector('.keys')
  const pct=(dw+18)*scale/930
  strip.style.width='min(100%,max('+Math.round(100*pct)+'%,'+s.text.length*36+'px))'
  const ctx=canvas.getContext('2d')
  ctx.translate(465,175);ctx.scale(scale,scale);ctx.rotate(rad)
  const margin=9
  ctx.imageSmoothingQuality='high'
  ctx.drawImage(img,x-margin,y-margin,w+2*margin,h+2*margin,-w/2-margin,-h/2-margin,w+2*margin,h+2*margin)
}
function render(){
  const rev=++serial
  document.body.dataset.ready=''
  const [group,form,gap,set]=filters.map(k=>el(k).value)
  const source=group==='examples'?picks.map(id=>sites.find(s=>s.id===id)):sites.filter(s=>s.group===group)
  const list=source.filter(s=>(!form||s.text[s.at]===form)&&(!gap||firm(s)===(gap==='firm'))&&(!set||s.set===set))
  if(start>=list.length)start=0
  el('cards').replaceChildren()
  el('empty').hidden=!!list.length
  el('prev').disabled=start===0
  el('more').disabled=start+4>=list.length
  el('summary').textContent=list.length?(start+1)+'–'+Math.min(start+4,list.length)+' of '+list.length:'0 matches'
  history.replaceState(null,'','#'+[group,form,gap,set,start].join('/'))
  const images=new Map(),jobs=[]
  for(const s of list.slice(start,start+4)){
    const card=document.createElement('article')
    const label=s.folio+' · '+(s.row?'Line '+s.row:'Segment '+s.seg)
    const keys=Array.from(s.text,(c,i)=>'<a class="'+(i===s.at?'hot':i===s.at+1?'next':'')+'" title="Ink '+s.ink[i]+'" href="'+link(s,s.ink[i])+'">'+c+'<b>'+s.codes[i]+'</b></a>').join('')
    card.innerHTML='<div class="bar"><h2>'+label+'</h2><small>'+s.left+' / '+s.right+'</small></div><a href="'+link(s,s.ink[s.at])+'"><canvas aria-label="Open '+label+' in context"></canvas></a><div class="keys">'+keys+'</div><div class="meta"><a href="'+link(s,s.ink[s.at])+'">Ink '+s.ink[s.at]+'</a><a href="../../'+s.file+'">Original TIFF</a><a href="'+s.yale+'">Yale ↗</a></div>'
    el('cards').append(card)
    if(!images.has(s.scan)){
      images.set(s.scan,new Promise((resolve,reject)=>{
        const img=new Image()
        img.onload=()=>resolve(img)
        img.onerror=reject
        img.src='../parallel/plates/'+String(s.scan).padStart(3,'0')+'.jpg'
      }))
    }
    jobs.push(images.get(s.scan).then(img=>draw(card.querySelector('canvas'),img,s)))
  }
  Promise.all(jobs).then(()=>{if(rev===serial)document.body.dataset.ready='yes'}).catch(()=>{if(rev===serial)el('summary').textContent='Plate unavailable. Use Original TIFF.'})
}
function openHash(){
  const p=decodeURIComponent(location.hash.slice(1)).split('/')
  filters.forEach((key,i)=>{const s=el(key);s.value=p[i]||'';if(s.selectedIndex<0)s.selectedIndex=0})
  start=Math.max(0,parseInt(p[4])||0)
  render()
}
filters.forEach(id=>el(id).onchange=()=>{start=0;render()})
el('prev').onclick=()=>{start-=4;render()}
el('more').onclick=()=>{start+=4;render()}
el('reset').onclick=()=>{location.hash='examples'}
window.addEventListener('hashchange',openHash)
openHash()

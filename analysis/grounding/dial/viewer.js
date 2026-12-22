'use strict'
const $=id=>document.getElementById(id)
const pics={},src={130:'130_71v_and_72r_1006203',133:'133_73r_1006206',134:'134_73v_1006207'}
let w=5,slot=2,offset=0
const step=()=>$('reverse').checked?-1:1, unit=()=>$('unit').value
const rows=r=>r.alternate&&$('alternate').checked?r.alternate:r.data
const avg=a=>a.reduce((x,y)=>x+y,0)/a.length
const order=(i,n,j=offset,s=step())=>(s*i+j+n)%n
const all=(g,dir=step())=>g.map((r,j)=>{
 const pairs=g.map((p,i)=>[p.relative,g[order(i,g.length,j,dir)][unit()]]).filter(v=>v[1])
 const x=avg(pairs.map(v=>v[0])),y=avg(pairs.map(v=>v[1]))
 let xx=0,yy=0,xy=0
 for(const [a,b] of pairs){xx+=(a-x)**2;yy+=(b-y)**2;xy+=(a-x)*(b-y)}
 return xy/Math.sqrt(xx*yy)||0
})
const label=t=>t.name+' · '+t.ring+' · f'+t.folio
function photo(id,n,x,y,degrees,width){
 const el=$(id),ctx=el.getContext('2d')
 ctx.resetTransform();ctx.fillStyle='#eee4cc';ctx.fillRect(0,0,el.width,el.height)
 if(!pics[n]?.naturalWidth)return
 ctx.save();ctx.translate(el.width/2,el.height/2);ctx.scale(el.width/width,el.width/width)
 ctx.rotate(-degrees*Math.PI/180);ctx.drawImage(pics[n],-x,-y);ctx.restore()
}
function locationOf(r,g){
 if(r.n){
   const [x,y,a,b]=r.box.split(' ').map(Number)
   return [(x+a)/2,(y+b)/2,Math.max(382,Math.hypot(a-x,b-y)+160)]
 }
 const next=g[r.head%g.length],x=(r.x+next.x)/2,y=(r.y+next.y)/2
 return [x+80,y,550]
}
function focus(){
 const ring=wheels[w],g=rows(ring),j=order(slot,g.length),r=g[j],pos=g[slot]
 const [x,y,width]=locationOf(r,g)
 photo('detail',ring.scan,x,y,r.theta+r.degrees/2,width)
 $('selected').textContent='Gap '+(slot+1)+' · '+(r[unit()]||'No')+' '+(unit()==='n'?'shapes':'ink IDs')
 $('signs').textContent=r.signs.replaceAll(' ','　')||'Open position'
 $('ink').textContent=r.ink?'Ink '+r.ink:'Inspect the gap'
 $('ink').href=r.ink?'../../parallel/index.html#'+ring.scan+'/0/'+r.ink:ring.p===3?'#blank':'issue-left.jpg'
 $('also').replaceChildren()
 for(const ref of r.refs.split(' ').slice(1)){
   const a=document.createElement('a'),id=moreInk[ref]
   a.textContent='Ink '+id
   a.href='../../parallel/index.html#'+ring.scan+'/0/'+id
   $('also').append(a,' ')
 }
 $('at').textContent='Caption from gap '+(j+1)
 $('deg').textContent='Selected gap '+pos.degrees.toFixed(2)+'°'
 $('note').textContent=j!==slot?'The detail shows this caption at its original location. Only its length has moved on the wheel.':wheels[w].alternate&&[2,3].includes(slot)?'One inscription straddles the angle of a head. Toggle “One caption per gap” to test the alternative.':r.n?'The symbols show the visual index. A question mark counts as one unresolved shape.':'The drawing shows no clear caption here. This gap is excluded from the fit.'
 for(const list of ['bars','points'])Array.from($(list).children).forEach((el,i)=>el.classList.toggle('active',i===slot))
}
function summary(){
 let good=0,top=0
 $('summary').replaceChildren()
 wheels.forEach((t,i)=>{
   const a=all(rows(t),1),rank=1+a.filter(x=>x>a[0]+1e-9).length
   const win=Math.max(...a.slice(1))<a[0]-1e-9
   good+=+win;top+=+(rank<=2)
   const b=document.createElement('button')
   b.className=(win?'win ':'')+(i===w?'active':'')
   b.innerHTML=t.name+' · '+t.ring+'<strong>'+rank+' / '+a.length+'</strong>f'+t.folio
   b.onclick=()=>{choose(i);$('ring').scrollIntoView({block:'center'})}
   $('summary').append(b)
 })
 $('verdict').textContent=good+' of 13 rings put the original alignment first. It ranked first or second on '+top+' of 13. '+(unit()==='n'?'Counting ink numbers instead combines several short strokes that share an identifier.':'The change shows how much the result depends on the way we count strokes.')
}
function render(){
 const t=wheels[w],g=rows(t),n=g.length, [cx,cy]=t.center
 $('ring').value=w;$('altbox').hidden=!t.alternate
 const radius=Math.max(...g.map(r=>Math.hypot(r.x-cx,r.y-cy)))
 const width=radius*2.52
 photo('page',t.scan,cx,cy,0,width)
 $('points').replaceChildren();$('bars').replaceChildren()
 $('credit').textContent='Yale · f'+t.folio+' · '+n+' positions'
 $('raw').href='../../../images/'+src[t.scan]+'.tif'
 const counts=g.map(r=>r[unit()]).filter(Boolean),m=avg(counts)
 const factor=98/Math.max(2,...g.map(r=>r.relative),...counts.map(x=>x/m))
 $('bars').style.setProperty('--mean',(21+94*factor/100)+'px')
 for(let i=0;i<n;i++){
   const pos=g[i],x=g[order(i,n)][unit()],a=(pos.theta+pos.degrees/2)*Math.PI/180
   const txt='Gap '+(i+1)+' · '+pos.degrees.toFixed(2)+'° · '+(x||'no')+' '+(unit()==='n'?'shapes':'ink numbers')
   for(const kind of ['points','bars']){
     const b=document.createElement('button')
     b.title=txt;b.setAttribute('aria-label',txt)
     b.onclick=()=>{slot=i;focus()}
     if(kind==='points'){
       b.style.left=(50+Math.sin(a)*42.5)+'%';b.style.top=(50-Math.cos(a)*42.5)+'%';b.textContent=x||'–'
     }else b.innerHTML='<i style="height:'+factor*pos.relative+'%"></i><i style="height:'+factor*x/m+'%"></i><span>'+(i+1)+'</span>'
     $(kind).append(b)
   }
 }
 const scores=all(g),value=scores[offset]
 $('score').textContent='Fit r = '+value.toFixed(3)
 $('countLabel').textContent=unit()==='n'?'Shape count':'Ink IDs'
 $('alignment').textContent=step()===1&&!offset?'Original alignment':(step()===1?'Forward':'Reverse')+' · offset '+offset
 $('rank').textContent='Rank '+(1+scores.filter(x=>x>value+1e-9).length)+' of '+n
 focus();summary()
}
function choose(i,k=0){
 w=i;slot=k;offset=0;$('reverse').checked=false;render()
}
$('prev').onclick=()=>{offset=(offset+1)%rows(wheels[w]).length;render()}
$('next').onclick=()=>{offset=(offset+rows(wheels[w]).length-1)%rows(wheels[w]).length;render()}
$('best').onclick=()=>{const v=all(rows(wheels[w]));offset=v.indexOf(Math.max(...v));render()}
$('reset').onclick=()=>{offset=0;$('reverse').checked=false;render()}
$('goBlank').onclick=()=>{choose(5,11);$('experiment').scrollIntoView()}
for(const id of ['unit','reverse','alternate'])$(id).onchange=render
$('ring').onchange=()=>choose(+$('ring').value)
wheels.forEach((t,i)=>$('ring').add(new Option(label(t),i)))
const ink=location.hash.slice(1)
for(let i=0;i<wheels.length;i++){
 const j=wheels[i].data.findIndex(r=>r.refs.split(' ').includes(ink)&&ink!=='')
 if(j>=0){w=i;slot=j;break}
}
for(const n of [130,133,134]){
 const im=pics[n]=new Image()
 im.onload=()=>{
   if(n===130){photo('short',130,5636,949,52,360);photo('long',130,4622,906,312,360);photo('bull',130,3830,1840,124,360)}
   if(n===wheels[w].scan)render()
 }
 im.src='../../parallel/plates/'+n+'.jpg'
}
render()


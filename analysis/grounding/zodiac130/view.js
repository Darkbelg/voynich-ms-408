'use strict'
const $=id=>document.getElementById(id)
const wheels=[null,
 ['Pale bull','f71v · Taurus · May',1440,1420,2060,'5 inner + 10 outer','Many figures wear sleeves and broad caps. Rimmed containers hide their legs. Several others have bare torsos.'],
 ['Red bull','f72r1 · Taurus · May',3240,1390,2000,'5 inner + 10 outer','The five inner figures still stand in containers. The ten outer figures have visible legs. Together the two bull wheels have 30 positions.'],
 ['Joined hands','f72r2 · Gemini · June',5130,1270,2320,'9 inner + 16 middle + 5 above','Count the five figures above the outer line and leave out the central couple. Four clothed neighbours stand at lower left. One gap on the left has no clear label.'],
 ['Two crustaceans','f72r3 · Cancer · July',7000,1450,2430,'7 inner + 11 middle + 12 outer','The animals face opposite ways. Look for the crown at inner 3 and a reversed reach at middle 10. Several stars have long lines running down to the circular border.']]
const source=new Image()
const book='../../parallel/index.html#130/0/'
const local=(p)=>spaces.filter(([s])=>s.panel===p)
const bySeg=n=>spaces.find(([s])=>s.segments.split(' ').includes(String(n)))
const others=([s])=>s.known?spaces.filter(([r])=>r!==s && r.known && r.groups===s.groups):[]
const num=row=>local(row[0].panel).indexOf(row)+1
const site=([s])=>wheels[s.panel][1].split(' · ')[0]+' · '+s.band+' '+s.head
function button(parent,text,action){
 const el=document.createElement('button')
 el.textContent=text
 el.onclick=action
 parent.append(el)
 return el
}
function centre([s,items]){
 if(!items.length)return [4345,1525,260,300]
 const b=items.map(w=>w[5])
 const ext=i=>b.map(r=>r[i])
 const l=Math.min(...ext(0)),t=Math.min(...ext(1)),r=Math.max(...ext(2)),d=Math.max(...ext(3))
 return [(l+r)/2,(t+d)/2,items[Math.floor((items.length-1)/2)][6],Math.max(300,Math.hypot(r-l,d-t)+98)]
}
function draw(el,x,y,angle,width){
 const ctx=el.getContext('2d')
 ctx.save()
 ctx.translate(el.width/2,el.height/2)
 ctx.scale(el.width/width,el.width/width)
 ctx.rotate(-angle*Math.PI/180)
 ctx.drawImage(source,-x,-y)
 ctx.restore()
}
function signs(parent,[s,items]){
 parent.replaceChildren()
 items.forEach(([,chars,codes,after,inks],j)=>{
   const parts=codes.split(' ')
   Array.from(chars).forEach((ch,i)=>{
     const a=document.createElement('a'),id=inks[i],part=i-inks.indexOf(id)+1
     a.href=book+id+(part>1?'/'+part:'')
     a.title='View ink '+id
     a.innerHTML=ch+'<small>'+parts[i]+'</small>'
     parent.append(a)
   })
   if(j+1<items.length){
     const gap=document.createElement('span')
     gap.className='gap'
     gap.textContent=after==='possible'?'·':' '
     gap.title=after==='possible'?'Doubtful gap':'Gap between runs'
     parent.append(gap)
   }
 })
}
let active
function show(row){
 active=row
 const [s,items]=row, p=s.panel, list=local(p)
 const [label,folio,x,y,w,bands,story]=wheels[p]
 $('title').textContent=label
 $('cap').textContent=folio
 $('story').textContent=story
 $('counts').textContent=list.length+' figures · '+bands
 Array.from($('tabs').children).forEach((b,i)=>b.setAttribute('aria-pressed',String(i===p-1)))
 draw($('map'),x,y,0,w)
 $('labels').replaceChildren()
 $('pick').replaceChildren()
 list.forEach((r,i)=>{
   const [u,v]=centre(r)
   const b=button($('labels'),i+1,()=>show(r))
   b.style.left=(50+100*(u-x)/w)+'%'
   b.style.top=(50+100*(v-y)/w)+'%'
   b.title=site(r)
   b.setAttribute('aria-pressed',String(row===r))
   if(others(r).length)b.dataset.kind='repeat'
   const opt=new Option((i+1)+' · '+r[0].band+' '+r[0].head+(r[0].refs?(r[0].known?'':' · partial'):' · no label'),i)
   $('pick').append(opt)
 })
 $('pick').value=list.indexOf(row)
 $('pick').onchange=()=>show(list[Number($('pick').value)])
 $('prev').onclick=()=>show(list[(list.indexOf(row)+list.length-1)%list.length])
 $('next').onclick=()=>show(list[(list.indexOf(row)+1)%list.length])
 draw($('detail'),...centre(row))
 signs($('glyphs'),row)
 const first=items[0]?.[4][0]
 $('note').innerHTML=first?'<a href="'+book+first+'">Ink '+first+'</a> · Select any sign to inspect its ink.'+(items.some(w=>w[3]==='possible')?' A dot marks a doubtful space.':'')+(s.known?'':' An unresolved sign excludes this inscription from the match count.'):'No isolated writing is evident here. The fold obscures part of the figure.'
 const matches=others(row)
 $('matches').textContent=matches.length?'Same sequence in the book  ':s.known?'No second complete match among the 76 comparable inscriptions.':'This space stays outside the 76 comparable inscriptions.'
 for(const m of matches)button($('matches'),site(m)+' →',()=>show(m))
 for(const b of $('shortcuts').children)b.setAttribute('aria-pressed',String(b.dataset.key===s.groups))
 history.replaceState(null,'','#p'+p+'-'+num(row))
}
function card(parent,n,file,title){
 const row=bySeg(n)
 const box=document.createElement('article')
 box.className='panel'
 box.innerHTML='<h3>'+title+'</h3><img src="packet/'+file+'.png" alt="Upright detail of the writing in '+site(row)+'"><div class="signs"></div>'
 signs(box.lastElementChild,row)
 $(parent).append(box)
}
for(let p=1;p<=4;p++){
 const t=button($('tabs'),'',()=>show(bySeg([0,10,70,99,220][p])))
 t.innerHTML='<strong>'+wheels[p][0]+'</strong><span>'+wheels[p][1]+'</span>'
}
for(const n of [70,48,51,96,126]){
 const r=bySeg(n)
 const t=button($('shortcuts'),r[0].signs+'  ×'+(1+others(r).length),()=>show(r))
 t.dataset.key=r[0].groups
}
$('pins').onclick=()=>{const hide=$('labels').hidden=!$('labels').hidden;$('pins').textContent=hide?'Show numbers':'Hide numbers'}
$('map').onclick=e=>{
 const b=e.currentTarget.getBoundingClientRect(),p=active[0].panel
 const [,,x,y,w]=wheels[p]
 const dist=r=>{const [u,v]=centre(r);return Math.hypot((e.clientX-b.left)/b.width-.5-(u-x)/w,(e.clientY-b.top)/b.height-.5-(v-y)/w)}
 show(local(p).sort((a,b)=>dist(a)-dist(b))[0])
}
card('two',70,'03','Taurus · f72r1 · Below the bull')
card('two',99,'10','Gemini · f72r2 · Upper right')
card('three',96,'07','Gemini · First')
card('three',97,'06','Gemini · Extra tail')
card('three',98,'01','Gemini · Third')
source.onload=()=>{
 const link=location.hash
 const r=spaces.find(r=>link==='#p'+r[0].panel+'-'+num(r))
 show(r||bySeg(99))
 if(link==='#repeat'||link==='#direction'){location.hash=link}
 document.body.dataset.ready='true'
}
source.onerror=()=>{$('story').textContent='The local colour plate is missing. Restore analysis/parallel/plates/130.jpg with build.py --plates.'}
source.src='../../parallel/plates/130.jpg'

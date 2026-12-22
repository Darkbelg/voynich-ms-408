'use strict'
const $=id=>document.getElementById(id)
const labels=['Exact group','Same grouping','Joined at destination','One missing sign','Gap by the star','Possible space','Clear space','Inside a longer group','Similar shape','Wider gap','Two gaps']
const kinds={field:'Star field',wheel:'Wheel',paired:'Either side of a star',fish:'Upper fish',cluster:'Near cluster',zodiac:'Zodiac'}
const names={plant:'Plant pages',jars:'Roots and jars',baths:'Baths and figures',sky:'Sky',zodiac:'Zodiac',final:'Final text',diagrams:'Other diagrams',other:'Other writing'}
const notes={S28:'Look between the tall pair and the double loop. The two cups share a top on f68r1. On f34r the bridge is pale. On f41v the tops stay separate. The previous index reversed those two comparisons.',
 S31:'On f68r1 the left shaft fades above its foot. Four readings tentatively favour G3. Selecting G3 gives ten occurrences on eight scans, including four plant pages. Other signs fit elsewhere.',
 S23:'The last hook on f79r is about 15 pixels from the pocket, comparable to the gap before that pocket. The proposed division deserves another look.',
 S58:'Compare the broken first oval at ink 43013001 on f22r and the pale upper loop at 108005002 on f54v. Both suggestions remain tentative.',
 V40:'The star lies between the groups. In the Aries ring the groups follow each other. Check the short mark at 124041002 after the barred pair. It could be a slant or an open cup. The far boundary in Aries is doubtful.',
 S30:'On f108r there is a clear space after the tip, roughly 38 pixels against about 8 at the star. The outline can recur across a division.',
 S11:'At the star both readers questioned whether the first two cups have a continuous top. The exact count depends on this grouping.',
 S75:'Look for two consecutive bars. The second pair on f75v could be a single arch with a leg.',
 Z233:'The first oval on f31v has an opening at the top. Four readers tentatively suggested G87. The writing by the figure is faint.',
 Z75:'On f70r2 a raised hook sits over two feet. The connecting bar is faint. Four readers tentatively suggested G5.'}
const codes=s=>[...s].map(c=>legend[c]||c).join(' ')
const book=(n,i)=>'../../parallel/index.html#'+n+'/0/'+i
const group=ws=>ws.map(w=>places[w][3]).join(' ')
const wsOf=h=>h[1].split(' ').map(Number)
const target=h=>places[parseInt(h[1])]
const whole=h=>h[0]<=1
const firm=h=>!(target(h)[7]+places[wsOf(h).at(-1)][8]).includes('possible')
const catalogRows=Object.entries(catalog).map(([id,[type,subject,ws,hits]])=>{
 const panel=ws.length?places[ws[0]][0]:'f72r2',sig=group(ws),n=ws.length?places[ws[0]][1]:130
 const label=[id,panel,subject||kinds[type],sig||'No writing indexed'].join(' · ')
 const hay=[label,...ws.map(w=>places[w][4])].join(' ').toLowerCase()
 return {id,label,hay,codes:' '+codes(sig).replace(/ +/g,' ').toLowerCase()+' ',ws,hits,n}
})
let selected,results=[],pos=0,generation=0
function options(el,items,chosen){
 el.replaceChildren(...items.map(([v,name])=>new Option(name,v)))
 if(items.some(([v])=>String(v)===String(chosen)))el.value=chosen
}
function filter(id){
 const term=$('find').value.trim().toLowerCase().replace(/ +/g,' ')
 const items=catalogRows.filter(r=>term.startsWith('g')&&/^g\d/.test(term)?r.codes.includes(' '+term+' '):r.hay.includes(term))
 const match=items.find(r=>r.id.toLowerCase()===term)
 options($('site'),items.map(r=>[r.id,r.label]),match?.id||id)
 selectSite($('site').value)
}
function selectSite(id,run){
 selected=catalogRows.find(r=>r.id===id)
 $('site').value=id
 if(!selected){
   options($('mode'),[]);options($('section'),[]);results=[];show(0);return
 }
 const all=selected.hits.filter(h=>($('same').checked||target(h)[1]!==selected.n)&&(!$('firm').checked||firm(h)))
 const choices=labels.map((label,i)=>[i,label+' · '+new Set(all.filter(h=>h[0]===i).map(h=>h[1])).size])
 const found=run&&all.find(h=>parseInt(h[1])===Number(run))
 options($("mode"),choices,0)
 $('mode').value=found?found[0]:all.length?Math.min(...all.map(h=>h[0])):0
 selected.available=all
 changeMode(run)
}
function changeMode(run){
 const rows=selected.available.filter(h=>h[0]===Number($('mode').value))
 const placesFor=s=>new Set(rows.filter(h=>!s||target(h)[2]===s).map(h=>h[1])).size
 options($('section'),[['','All sections · '+placesFor('')],...Object.entries(names).map(([k,v])=>[k,v+' · '+placesFor(k)])],'')
 selected.byMode=rows
 changeSection(run)
}
function changeSection(run){
 results=selected.byMode.filter(h=>!$('section').value||target(h)[2]===$('section').value)
 results.sort((a,b)=>(Number(b[5])-Number(a[5]))||(Number(b[3])-Number(a[3]))||target(a)[1]-target(b)[1]||parseInt(a[1])-parseInt(b[1]))
 show(Math.max(0,results.findIndex(h=>parseInt(h[1])===Number(run))))
}
function card(ws,title,queue){
 const a=document.createElement('article')
 $('photos').append(a)
 if(!ws.length){a.textContent=title;return}
 const rs=ws.map(w=>places[w]),[p,n,sec]=rs[0]
 const points=rs.map(r=>r[5].split(' ').map(Number))
 const x=Math.min(...points.map(t=>t[0])),y=Math.min(...points.map(t=>t[1]))
 const b=Math.max(...points.map(t=>t[2])),d=Math.max(...points.map(t=>t[3]))
 const ccw=rs[0][6]+rs.reduce((sum,r)=>sum+((r[6]-rs[0][6]+540)%360-180),0)/rs.length
 const ink=rs[0][4].split(' ')[0],s=group(ws)
 const inks=rs.map(r=>r[4].split(' ').map(i=>'<a href="'+book(n,i)+'">'+i+'</a>').join(' ')).join(' / ')
 const body=s.split(' ').join('   ')
 const shape=/^V\d+ ·/.test(title)?body.replace('   ','  ✶  '):body
 a.innerHTML='<div class="line"><strong>'+p+' · '+title+'</strong><a href="'+book(n,ink)+'">Ink '+ink+' ↗</a></div><canvas role="img" aria-label="Yale colour scan '+n+', ink '+ink+'"></canvas><div class="under"><div class="signs">'+shape+'</div><div class="codes">'+s.split(' ').map(codes).join('　')+'</div><small>Outer edges · '+rs[0][7]+' / '+rs.at(-1)[8]+'</small></div><div class="foot"><div class="line"><span>Scan '+n+' · '+names[sec]+'</span><a href="../'+originals[n][0]+'">Local TIFF</a><a href="'+originals[n][1]+'">Yale ↗</a></div><details><summary>Ink numbers and position</summary>'+inks+'<br>Original boxes · '+rs.map(r=>r[5]).join(' / ')+'</details></div>'
 const canvas=a.querySelector('canvas')
 canvas.width=Math.max(410,Math.round(Math.hypot(b-x,d-y)+164))*($('wide').checked?2:1)
 canvas.height=Math.round(canvas.width*.49)
 queue.push({canvas,n,x0:(x+b)/2,y0:(y+d)/2,ccw})
}
function show(j){
 pos=j
 const here=results[j],queue=[],step=++generation
 $('prev').disabled=!j;$('next').disabled=j>=results.length-1
 $('photos').replaceChildren();$('places').replaceChildren()
 options($('which'),results.length?results.map((h,k)=>[k,(k+1)+' / '+results.length+' · '+target(h)[0]+' · '+group(wsOf(h))+(h[4]?' · needs '+h[2]:'')]):[['','No result here']],j)
 $('counts').textContent='';$('pageCount').textContent='';$('changes').replaceChildren()
 if(!selected){$('note').textContent='No matching source. Clear the search to see all positions.';return}
 const {id,ws}=selected
 if(edits[id]){
   $('changes').textContent='Whole groups since the earlier index'
   for(const [kind,p,w,n,i] of edits[id]){
     const a=document.createElement('a')
     a.textContent=kind+' '+p
     a.href=selected.hits.some(h=>h[1]===String(w))?'#'+id+'/'+w:book(n,i)
     a.title='Ink '+i
     $('changes').append(a)
   }
 }
 card(ws,ws.length?id+' · '+(catalog[id][1]||kinds[catalog[id][0]]):'Z110 · No writing indexed at this Gemini position.',queue)
 card(here?wsOf(here):[],here?labels[here[0]]:'No comparison in this category. Try another filter.',queue)
 const n=selected.available.filter(whole).length
 $('counts').textContent=n+' whole repeats with the same grouping'
 const notesHere=[]
 if(here){
   const [m,,detail,old,gap,fresh]=here
   if(gap){
     notesHere.push('Ink '+gap+' would need '+detail+' ('+codes(detail)+').')
     for(const i of gap.split(' '))if(readings[i])notesHere.push('Fresh readings for '+i+' · '+readings[i].slice(0,2).join(' and ')+'. '+(readings[i][2]||''))
     if(fresh!==''&&old==='2'&&fresh===2)notesHere.push('Both earlier readings also favoured this completion. Brackets mean tentative.')
   }else if(m===8)notesHere.push('One proposed change at position '+detail+'.')
   else if(m===7)notesHere.push('The matching stretch starts at position '+detail+' in the longer group.')
   else if(m===2)notesHere.push('The source has more than one group. This location has one.')
   else if(detail)notesHere.push('Internal division · '+detail+'.')
   if(!firm(here))notesHere.push('At least one outer boundary here is doubtful.')
 }
 if(notes[id])notesHere.push(notes[id])
 $('note').textContent=notesHere.join(' ')||'The symbols describe the shapes recorded in the book. Each proposed match needs a visual check.'
 const panes=new Map()
 results.forEach((h,k)=>{const p=target(h)[0];if(!panes.has(p))panes.set(p,k)})
 $('pageCount').textContent=new Set(results.map(h=>h[1])).size+' locations on '+panes.size+' panels'
 for(const [p,k] of panes){
   const b=document.createElement('button');b.textContent=p;b.onclick=()=>show(k);b.setAttribute('aria-current',String(p===target(here)[0]));$('places').append(b)
 }
 window.paintDone=paint(queue,step)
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
function component(){
 const c=$('component').value,rows=components[c]
 const seen=new Set(rows.map(r=>r[1]))
 const absent=Object.entries(coverage).filter(([p])=>!seen.has(p))
 $('doubt').replaceChildren()
 for(const [p,[n]] of absent){
   const i=clues[legend[c]+' '+p]
   if(!i)continue
   const a=document.createElement('a')
   a.href=book(n,i)
   a.textContent=p+' · ink '+i+' · '+(readings[i]?.slice(0,2).join(' / ')||'unchecked')
   $('doubt').append(a)
 }
 if($('doubt').children.length)$('doubt').prepend('Possible omissions · fresh readings')
 $('missingTitle').textContent='No indexed '+legend[c]+' on '+absent.length+' panels · '+absent.filter(([,a])=>a[2]).length+' have gaps'
 $('missing').replaceChildren(...absent.map(([p,[n,,num,i]])=>{
    const a=document.createElement('a')
    a.textContent=p+' ('+num+')'
    a.href=i?book(n,i):'../../parallel/index.html#'+n
    return a
 }))
 $('signCount').textContent=c+' '+legend[c]+' appears '+rows.reduce((s,r)=>s+r[3],0).toLocaleString('en')+' times on '+rows.length+' panels. The links show counts by panel.'
 $('signList').replaceChildren(...rows.map(([n,p,sec,num,i])=>{
  const a=document.createElement('a');a.textContent=p+' · '+num;a.href=book(n,i);a.title=names[sec]+' · '+i;return a
 }))
}
function route(){
 const [id,run]=location.hash.slice(1).split('/')
 if(id==='signs'&&selected)return
 $('find').value='';$('same').checked=false;$('firm').checked=false
 options($('site'),catalogRows.map(r=>[r.id,r.label]),id)
 if(catalogRows.some(r=>r.id===id))selectSite(id,run)
 else selectSite('S28','6702201')
}
$('find').oninput=()=>filter(selected?.id)
$('site').onchange=()=>selectSite($('site').value)
$('mode').onchange=()=>changeMode()
$('section').onchange=()=>changeSection()
$('which').onchange=()=>show(Number($('which').value))
$('wide').onchange=()=>show(pos)
for(const name of ['same','firm'])$(name).onchange=()=>{
 const m=$('mode').value
 selectSite($('site').value)
 if(selected){$('mode').value=m;changeMode()}
}
$('prev').onclick=()=>show(pos-1);$('next').onclick=()=>show(pos+1)
$('component').onchange=component
options($('component'),Object.keys(components).map(c=>[c,c+'  '+legend[c]]),'▽')
window.addEventListener('hashchange',route)
document.querySelectorAll('.links a').forEach(a=>a.onclick=()=>{if(a.hash===location.hash)route()})
component();route()

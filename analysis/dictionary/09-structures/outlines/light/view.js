const lightByBox=new Map([['202/S4',['515']],['202/S5',['515']]]);
for(const g of lightGaps){
 for(const k of [g.spans,g.left_edge,g.right_edge].join(' ').split(' ').filter(Boolean)){
  const id=g.scan+'/'+k;
  if(!lightByBox.has(id))lightByBox.set(id,[]);
  lightByBox.get(id).push(g.site);
 }
}
function lightLinks(n,k){
 const a=lightByBox.get(n+'/'+k);
 return a?'<p>Manual gap study · '+a.map(i=>href('#light/'+i,'View '+i)).join(' · ')+'</p>':'';
}
function lightReading(i){
 const g=lightGaps[i-1],n=+g.scan,p=pages[n-1],x=+g.x,u=+g.u,y=+g.y;
 const same=lightGaps.filter(a=>a.scan===g.scan&&a.row===g.row);
 const jump=(t,txt)=>href('#light/'+t,txt);
 const desc={F:'Loop with fall',R:'Rising return',O:'Other outline',A:'Angle on a descent','?':'Unresolved'};
 const nameOf={edges:'Near two box edges',inside:'Inside a wider box',mixed:'Both cuts available',one:'One near edge',neither:'No nearby edge'};
 const side=(s,label,x0)=>{
  const j=+g[s],a=Math.ceil(j/42);
  return `<article class="paper"><h3>${label} · ${desc[g[s+'_shared']]}</h3>
  <svg class="crop" viewBox="${x0} ${y-50} 102 100"><image width="${p.w}" height="${p.h}" href="../08-concordance/${p.frame}" /></svg>
  <p>1 · ${desc[g[s+'1']]}<br>2 · ${desc[g[s+'2']]}</p>${href('outlines/light/'+s+a+'.png','Sheet '+a+' · item '+j)}</article>`;
 };
 const keys=i===515?['S4','S5']:[...new Set([g.spans,g.left_edge,g.right_edge].join(' ').split(' ').filter(Boolean))];
 const next=k=>lightGaps.find(q=>q.state===k&&+q.site>i)||lightGaps.find(q=>q.state===k);
 root.innerHTML=`<h1>What faces the gap?</h1>
 <p class="lead">Compare the intervals in one row. A reader marked the clear ground before seeing any boxes. Other readers saw one side at a time.</p>
 <div class="row bar">${i>1?jump(i-1,'← Previous'):''}<b>${i} / ${lightGaps.length} · ${h(name(n))} · physical row ${g.row}</b>${i<lightGaps.length?jump(i+1,'Next →'):''}
 ${next('inside')?jump(next('inside').site,'Next inside a box'):''}
 ${href('outlines/light/report.md','Results')}${href('outlines/light/'+g.locator+'.md','Row limits')}${href(key('outlines-light-facing',i-1),'Compare all openings')}${href(page(n)+'/site/outlines-light-facing/'+(i-1),'Locate on page')}</div>
 <div class="two" id="gapSides">${side('left','Left',x-96)}${side('right','Right',u-6)}</div>
 <div class="paper"><div class="row bar"><label><input id="out" type="checkbox" checked> Show gap</label>
 <b>${x}–${u} near y${y} · ${u-x} px</b> ${g.note==='-'?'':h(g.note)}</div>
 ${picture(p,{b:[x,y-13,u,y+13]},'context')}
 <p>${i===515?'Outside edge tolerance. Visually between S4 and S5':nameOf[g.state]} · ${keys.map(k=>href(page(n)+'/'+k,k)).join(' · ')} · Geometric comparison only</p>
 <h3>Recorded positions in this row</h3>
 ${same.map(q=>`<p>${+q.site===i?'● ':''}${jump(q.site,'x'+q.x+' · '+q.width+' px')} · ${desc[q.left_shared]} / ${desc[q.right_shared]}</p>`).join('')}
 ${source(p)}</div>`;
 $('out').onchange=()=>root.classList.toggle('off',!$('out').checked);
}
function tryAngles(){
 const steps=[[312,313],[441,443],[322,321],[509,504],[431,437],[435,433]];
 const side=(r,right)=>{
  const p=pages[r.scan-1],x=right?+r.u-6:+r.x-96,y=r.y-50;
  return `<svg class="crop" viewBox="${x} ${y} 102 100"><image width="${p.w}" height="${p.h}" href="../08-concordance/${p.frame}" /></svg>`;
 };
 function show(i){
  const pair=steps[i].map(j=>lightGaps[j-1]);
  root.innerHTML=`<h1>Where would the angle fit?</h1>
   <p class="lead">Two clearances in the same row. One has an angular head on a long descent just beyond the cut. In each picture look at the last low shape on the right.</p>
   <p>This demonstration deliberately includes successes and failures. Both pictures show the left sides. Select either to reveal both continuations.</p>
   <div class="row bar">${i+1} / ${steps.length} · ${h(name(+pair[0].scan))} · row ${pair[0].row} · ${href('outlines/light/report.md','All outcomes')}</div>
   <div class="two" id="quiz">${pair.map((g,j)=>`<article class="paper"><button data-side="${j}">${side(g,false)}Try this gap · ${g.width} px</button><div id="there${j}"></div></article>`).join('')}</div>
   <div id="outcome" class="note" aria-live="polite"></div><button id="advance">${i+1===steps.length?'Start again':'Next pair'}</button>`;
  $('advance').onclick=()=>show((i+1)%steps.length);
  for(const b of $('quiz').querySelectorAll('button'))b.onclick=()=>{
   const right=pair.findIndex(g=>g.right_shared==='A');
   const forecast=pair[right].left_shared==='F';
   $('outcome').textContent=(right===+b.dataset.side?'Correct. ':'The angle is at the other cut. ')+(forecast?'Here the angle faces a falling loop.':'Here the angle faces a rising return. The rule fails.');
   for(const [j,g]of pair.entries()){
    $('there'+j).innerHTML=`${side(g,true)}<strong>${j===right?'Angle':'Other shape'}</strong> · ${href('#light/'+g.site,'Inspect the row')}`;
   }
   for(const btn of $('quiz').querySelectorAll('button'))btn.disabled=true;
  };
 }
 show(0);
}

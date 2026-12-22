'use strict';
const echoByBox=new Map(),echoGroups=new Map();
for(const e of echoes){
 const open=k=>ledger[e.scan][maps[e.scan].findIndex(b=>b.id===k)][0]==='open';
 e.open1=open(e.left);
 e.open2=open(e.right);
 for(const [map,k] of [[echoByBox,e.scan+'/'+e.left],[echoByBox,e.scan+'/'+e.right],[echoGroups,e.code]]){
  if(!map.has(k))map.set(k,[]);
  map.get(k).push(e);
 }
}
const echoLabel=c=>edgeNames[c[0]]+' · '+pairNames[c[1]]+' · '+edgeNames[c[2]];
const echoWarning=e=>[e.conflict?'Readers differ':'',e.wide1||e.wide2?'Wider view available':'',e.open1&&e.open2?'Neither window assigned':e.open1||e.open2?'One window unassigned':''].filter(Boolean).join(' · ');
function echoNote(n,k){
 const all=echoByBox.get(n+'/'+k)||[];
 return all.length?'<p>Neighbouring profiles · '+all.map(e=>href('#echo/'+e.id,e.left+' + '+e.right+' ('+e.scans+' scans)')).join(' / ')+'</p>':'';
}
function echoPicture(e){
 const p=pages[e.scan-1],a=getBox(e.scan,e.left),b=getBox(e.scan,e.right);
 const [x,t,r,d]=a.uv,[l,y,u,v]=b.uv;
 const zone=p.regions.find(z=>z.id===a.zone);
 const top=Math.min(t,y),height=Math.max(d,v)-top;
 const part=(k,[i,j,s,hgt])=>`<a href="#map/${e.scan}/${k}"><rect class="box" x="${i}" y="${j}" width="${s-i}" height="${hgt-j}"><title>${k}</title></rect></a>`;
 return `<svg viewBox="${x-70} ${top-60} ${u-x+140} ${height+120}" class="context" role="img" aria-label="Two windows on ${h(name(e.scan))}"><image href="${h('../08-concordance/'+zone.view)}" width="${zone.w}" height="${zone.h}"/>${part(e.left,a.uv)}${part(e.right,b.uv)}</svg>`;
}
function echoCard(e,detail=false){
 const n=e.scan;
 return `<article class="paper"><div class="row"><b>${href('#echo/'+e.id,name(n))}</b>${href(page(n)+'/'+e.left,e.left)}${href(page(n)+'/'+e.right,e.right)}<small>Gap · ${e.gap} px</small></div>
 ${echoPicture(e)}<p>${h(echoLabel(e.code))}<br>${h(echoLabel(e.code.slice(3)))}</p><small>${h(echoWarning(e))}</small>
 ${detail?['left','right'].map(k=>profileNotes(outlineByBox.get(n+'/'+e[k]))+cutNote(n,e[k])).join(''):''}</article>`;
}
function echoBrowser(raw,n,filter,start){
 const mask=/^[A-Z-]{6}$/.test(raw)?raw:'------';
 const list=echoes.filter(e=>(!n||e.scan===n)&&[...mask].every((v,i)=>v==='-'||v===e.code[i])&&
  (filter==='single'?e.scans===1:filter==='all'||e.scans>=2&&(filter==='open'?e.open1||e.open2:filter==='conflict'?e.conflict:filter==='repeat')));
 const groups=new Map();
 for(const r of list)if(!groups.has(r.code))groups.set(r.code,r);
 const reps=[...groups.values()].sort((a,b)=>b.scans-a.scans||b.instances-a.instances||a.id-b.id);
 const go=i=>'#echoes/'+mask+'/'+n+'/'+filter+'/'+i;
 const nav=`<div class="row bar">${start?href(go(start-12),'← Previous'):''}<b>${reps.length} combinations · ${list.length} pairs</b>${start+12<reps.length?href(go(start+12),'Next →'):''}</div>`;
 const filters=['Left edge','High pair','Right edge'];
 const controls=k=>`<div class="row bar"><strong>${k?'Second':'First'}</strong>${filters.map((label,j)=>`<label class="profile-select">${label}<select id="ef${j+k}">${opts(Object.fromEntries(Object.entries(j===1?pairNames:edgeNames).filter(([a])=>a!=='?')),'Any')}</select></label>`).join('')}</div>`;
 root.innerHTML=`<h1>Find two neighbouring shapes</h1>
 <p class="lead">Compare the edges and high strokes of two windows together. The same six features can hide very different interiors.</p>
 <div class="row">${href('#echoTest/1','Try predicting the other side')}${href('echoes/report.md','Results')}${href('echoes/scans.csv','Coverage')}${href('#echoes/------/0/repeat/0','Reset')}</div>
 <div id="echoFilters">${controls(0)}${controls(3)}<div class="row">
 <select id="efscan" aria-label="Scan">${opts(Object.fromEntries([...new Set(echoes.map(r=>r.scan))].map(s=>[s,name(s)])),'All scans')}</select>
 <select id="efmode" aria-label="Cases"><option value="repeat">Seen on different scans</option><option value="open">Repeated · includes unassigned</option><option value="conflict">Repeated · readers differ</option><option value="single">One scan only</option><option value="all">All profiles</option></select></div></div>
 <p class="sub">One representative per combination in this filter. Counts on cards cover all eligible pages. Positions follow the displayed guide. The openings are provisional.</p>${nav}
 <div class="two" id="echoList">${reps.slice(start,start+12).map(e=>'<section>'+href('#echo/'+e.id,e.instances+' pairs · '+e.scans+' scans →','btn')+echoCard(e)+'</section>').join('')||'No matching profiles.'}</div>${nav}`;
 [...mask].forEach((c,j)=>$('ef'+j).value=c==='-'?'':c);
 $('efscan').value=n||'';$('efmode').value=filter;
 $('echoFilters').onchange=()=>location.hash='#echoes/'+Array.from({length:6},(_,i)=>$('ef'+i).value||'-').join('')+'/'+(+$('efscan').value)+'/'+$('efmode').value+'/0';
}
function echoRead(e,skip){
 const alternatives=echoGroups.get(e.code).filter(r=>r.id!==e.id).sort((a,b)=>(a.scan===e.scan)-(b.scan===e.scan)||Math.abs(a.gap-e.gap)-Math.abs(b.gap-e.gap));
 const choose=(from,size)=>'#echoes/'+e.code.slice(0,from)+'-'.repeat(size)+e.code.slice(from+size)+'/0/all/0';
 const go=j=>'#echo/'+e.id+'/'+j;
 const trials=echoTests.filter(t=>[t.base,t.A,t.B].includes(String(e.id)));
 root.innerHTML=`<div class="row bar">${href('#echoes/------/0/repeat/0','All pairs')}${href(choose(0,3),'Vary the first window')}${href(choose(3,3),'Vary the second')}${href(choose(1,1),'Vary the first high pair')}${href(choose(4,1),'Vary the second high pair')}</div>
 <h1>${h(name(e.scan))} · ${e.left} and ${e.right}</h1>
 <p>${e.instances} occurrences of this combination on ${e.scans} scans. Only the six listed features match. Look for changes in low strokes, raised marks and how the ink crosses the opening.</p>
 <div class="row bar"><label><input id="echoFrames" type="checkbox" checked> Frames</label>${trials.map(t=>href('#echoTest/'+t.trial,'Hidden side trial '+t.trial)).join(' ')}</div>
 <div class="split">${echoCard(e,true)}<div><h2>Other locations</h2>
 <div class="row bar">${skip?href(go(skip-6),'← Previous'):''}${skip+6<alternatives.length?href(go(skip+6),'Next →'):''}</div>
 ${alternatives.slice(skip,skip+6).map(r=>echoCard(r)).join('')||'No further occurrence with these six features.'}</div></div>`;
 $('echoFrames').onchange=()=>root.classList.toggle('off',!$('echoFrames').checked);
}
function echoTrial(t){
 const trial=+t.trial,hidden=t.visible==='left'?'right':'left',q=echoes[t.base-1];
 const candidates=[echoes[t.A-1],echoes[t.B-1]];
 const pic=(e,side)=>picture(pages[e.scan-1],getBox(e.scan,e[side]),'crop');
 const label={near:'Closer image',control:'Other example','=':'Tie','?':'Unclear'};
 root.innerHTML=`<div class="row bar">${href('#echoes/------/0/repeat/0','Neighbouring shapes')}${href('echoes/report.md','Results')}${trial>1?href('#echoTest/'+(trial-1),'← Previous'):''}Trial ${trial} / 80 ${trial<80?href('#echoTest/'+(trial+1),'Next →'):''}</div>
 <h1>Which ${hidden} side fits?</h1>
 <p>Only the ${t.visible} window is visible here. Compare the two proposed continuations from a different page. Both were found beside the same broad shapes. The readers saw the hidden ink and judged which candidate came closer.</p>
 <div class="paper">${pic(q,t.visible)}</div>
 <div class="two bar">${candidates.map((e,j)=>'<section class="paper"><b>'+('AB'[j])+' · proposed '+hidden+'</b>'+pic(e,hidden)+'</section>').join('')}</div>
 <div id="echoReveal"><button>A</button> <button>B</button> <button>Tie</button> <button>Unsure</button></div>`;
 $('echoReveal').onclick=ev=>{
  if(ev.target.tagName!=='BUTTON')return;
  $('echoReveal').onclick=null;
  $('echoReveal').innerHTML=`<p class="note">You chose ${ev.target.textContent}. The closest match to the visible side supplied ${t.nearest}. The other came from the same donor scan. ${href('echoes/a.md','Reader A')} · ${label[t.aChoice]}. ${href('echoes/b.md','Reader B')} · ${label[t.bChoice]}.</p>
  ${href('echoes/sheets/'+Math.ceil(trial/10)+'.png','See the comparison shown to readers')}
  <h2>Original pair</h2>${echoCard(q)}<div class="two">${candidates.map((e,j)=>'<section><h3>'+('AB'[j])+'</h3>'+echoCard(e)+'</section>').join('')}</div>`;
 };
}

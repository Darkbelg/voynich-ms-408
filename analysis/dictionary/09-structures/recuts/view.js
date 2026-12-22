'use strict';
const cutByBox=new Map(recuts.map(r=>[r.scan+'/'+r.box,r]));
const cutBack=new Map();
for(const m of Object.values(cutMatches)){
 for(const pos of new Set([m.whole+'/'+m.left,m.whole+'/'+m.right,m.parts+'/'+m.first,m.parts+'/'+m.last])){
  if(!cutBack.has(pos))cutBack.set(pos,[]);
  cutBack.get(pos).push(m.id);
 }
}
const cutLink=(r,label)=>href('#recut/'+r.id,label);
const cutWiden=v=>/[TBLR]/.test(v);
function cutText(v){
 const names={T:'top',B:'bottom',L:'left',R:'right',K:'Keep',N:'Possibly outside writing','?':'Unclear'};
 return (cutWiden(v)?'Widen ':'')+[...v].map(c=>names[c]||'· opening near '+c+'0%').join(' ');
}
function cutNote(n,k){
 const r=cutByBox.get(n+'/'+k);
 const targets=cutBack.get(n+'/'+k)||[];
 return (targets.length?'<p>Compared from another page · '+targets.map(id=>cutLink(recuts[id-1],id+(cutGrades[id]||cutSame[id]?' · read':' · automatic'))).join(' / ')+'</p>':'')+(r?'<p class="note">'+cutLink(r,'Inspect wider view')+' · '+cutText(r.vote)+(r.again?'<br>Second view · '+cutText(r.again):'')+(cutCorrections[r.id]?'<br>'+h(cutCorrections[r.id].note):'')+'</p>':'');
}
function cutOverlay(n,k){
 const r=cutByBox.get(n+'/'+k),p=cutCorrections[r?.id]||r?.pro;
 if(!p)return '';
 const correction=cutCorrections[r.id];
 const rect=p.area;
 return (correction?.area||cutWiden(r.vote)?'<polygon points="'+rect.join(' ')+'" fill="none" stroke="#1463c4" vector-effect="non-scaling-stroke" stroke-width="2"/>':'')+(p.trace?'<polyline points="'+p.trace.join(' ')+'" stroke="#ab4505" vector-effect="non-scaling-stroke" stroke-width="2"/>':'');
}
function cutPicture(r,p=r.pro,side=0){
 const {width:w,height:t,scale:s}=r,[l,u,a,b]=p.rect;
 const x=300-w*s/2,y=94-t*s/2;
 const frame=(i,j,m,d,color)=>'<rect x="'+(x+i*s)+'" y="'+(y+j*s)+'" width="'+(m-i)*s+'" height="'+(d-j)*s+'" fill="none" stroke="'+color+'" stroke-width="1.25"/>';
 const z=side===1?l:Math.max(l,p.cut-12),end=side===1?Math.min(a,p.cut+12):a;
 const window=side?[x+z*s,y+u*s,(end-z)*s,(b-u)*s].join(' '):'0 0 600 188';
 return '<svg class="newcut" viewBox="'+window+'" role="img" aria-label="'+h(name(r.scan)+' '+r.box)+'"><image width="600" height="188" href="recuts/ink/'+r.id+'.jpg"/>'+(side?'':'<g class="cutmarks">'+frame(0,0,w,t,'#a13e25')+((l||u||a!==w||b!==t)?frame(l,u,a,b,'#185fc5'):'')+(p.cut?'<path d="M'+(x+p.cut*s)+' '+(y+u*s)+'v'+((b-u)*s)+'" stroke="#00624f" stroke-dasharray="4 3" stroke-width="1.6"/>':'')+'</g>')+'</svg>';
}
function cutBrowse(n,filter,start){
 const choices={all:'All wider views',fixed:'Revised on the page',wider:'Widen',divide:'Try both sides',unclear:'Uncertain or possible art',differ:'Different readings',paired:'Two readings',search:'Cross-page leads',same:'Same search result',judged:'Reader comparisons',lead:'Extra leads',open:'No dictionary overlap'};
 const list=recuts.filter(r=>(!n||r.scan===n)&&({fixed:cutCorrections[r.id],wider:cutWiden(r.vote),divide:r.pro.cut,unclear:['?','N'].includes(r.vote),paired:r.again,differ:r.again&&[...r.again].sort().join('')!==[...r.vote].sort().join(''),search:cutMatches[r.id],same:cutSame[r.id],judged:cutGrades[r.id],lead:cutGrades[r.id]?.set==='lead',open:r.open,all:true})[filter]);
 const route=i=>'#cuts/'+n+'/'+filter+'/'+i;
 const nav='<div class="row bar">'+(start?href(route(Math.max(0,start-24)),'← Previous'):'')+'<b>'+(list.length?(start+1)+'–'+Math.min(start+24,list.length)+' of ':'')+list.length+'</b>'+(start+24<list.length?href(route(start+24),'Next →'):'')+'</div>';
 root.innerHTML=`<h1>Look beyond the box</h1><p class="lead">The red line follows the old window. Blue adds room for clipped strokes. A green tick offers a second way to compare the same ink. None establishes a word division.</p>
 <div class="row">${href('recuts/report.md','What changed')}${href('#shafts/1','Try a masked continuation')}${href('#cuts/0/same/0','Where searches agree')}${href('recuts/scans.csv','Coverage')}${href('#cuts/0/judged/0','Compare two searches')}${href('#cuts/0/fixed/0','Corrections in context')}</div>
 <div class="row bar"><select id="cutScan" aria-label="Scan">${opts(Object.fromEntries(pages.map(p=>[p.n,name(p.n)])),'All scans')}</select><select id="cutFilter" aria-label="View">${opts(choices,'Choose a view')}</select>${n?href(page(n),'Full page'):''}</div>${nav}
 <div class="grid cutgrid">${list.slice(start,start+24).map(r=>`<a class="card" href="#recut/${r.id}"><span class="tag">${h(fol(r.scan))} · ${h(r.box)}</span>${cutPicture(r)}${cutText(r.vote)}${r.again?'<br><small>Second · '+cutText(r.again)+'</small>':''}${cutGrades[r.id]?'<br>Trial '+cutGrades[r.id].trial:''}</a>`).join('')||'No wider views here under this filter.'}</div>${nav}`;
 $('cutScan').value=n||'';$('cutFilter').value=filter;
 $('cutScan').onchange=$('cutFilter').onchange=()=>location.hash='#cuts/'+(+$('cutScan').value)+'/'+($('cutFilter').value||'all')+'/0';
}
function cutCompare(r){
 const g=cutGrades[r.id],m=cutMatches[r.id];
 if(!m)return '';
 const meaning={F:'Close throughout',P:'Shared part',N:'No distinctive match','?':'Unclear'};
 const same=cutSame[r.id];
 const panel=(type,n,k,j)=>{
  const p=pages[n-1],left=getBox(n,k),right=getBox(n,j);
  const union=(a,b)=>a.map((v,i)=>i<2?Math.min(v,b[i]):Math.max(v,b[i]));
  const pair={zone:left.zone,uv:union(left.uv,right.uv),b:union(left.b,right.b)};
  return `<div class="paper"><h3>${type==='Whole'?'One image':'Two parts'} · ${h(fol(n))}</h3>
   ${picture(p,pair,'line')}${href(page(n)+'/'+k,k)} + ${href(page(n)+'/'+j,j)}
   ${g?'<p>'+[... 'ab'].map(t=>href('recuts/match/'+t+'.md',t.toUpperCase())+' · '+meaning[g[t+type]]).join('<br>')+'</p>':''}</div>`;
 };
 return `<h2>Which pair preserves the strokes?</h2><p>${g?'Trial '+g.trial+' · '+(g.set==='lead'?'Extra discovery lead':'Shuffled sample')+' · '+href('recuts/match/sheets/'+Math.ceil(g.trial/8)+'.jpg','See the unlabelled comparison')+' · Whole was '+g.whole+'. Preferences in reader order · '+g.aPref+' / '+g.bPref+' (= tie, ? abstention)':''+(same?'Both searches chose the same pair.':'Automatic suggestions only. No independent comparison in this trial.')}</p>
 ${same?'<p class="note">Same-choice trial '+same.trial+' · '+[...'ab'].map(t=>href('recuts/same/'+t+'.md',t.toUpperCase())+' · '+meaning[same[t]]).join(' / ')+' · '+href('recuts/same/sheets/'+Math.ceil(same.trial/8)+'.jpg','Pair sheet')+'</p>':''}
 <div class="two">${panel('Whole',+m.whole,m.left,m.right)}${panel('Parts',+m.parts,m.first,m.last)}</div>
 <p class="sub">Both searches use the old edges. The second cuts at the first reader’s opening. ${href('recuts/match/lock.md','Comparison rules')}</p>`;
}
function cutDetails(r){
 const n=r.scan,p=pages[n-1],b=getBox(n,r.box),fixed=cutCorrections[r.id];
 const panel=(title,v,c,who)=>{
  const [l,t,a,d]=c.rect;
  return `<section class="paper"><div class="row"><strong>${title}</strong>${who?href('recuts/votes/'+who+'.md','Notes · '+who):''}</div><p>${h(v)}</p>
  ${cutPicture(r,c)}${c.cut?'<div class="two cutparts">'+cutPicture(r,c,1)+cutPicture(r,c,2)+'</div><small>Cut near local x '+c.cut+' · views overlap by up to 24 pixels. A low in contrast can fall inside a stroke.</small>':''}
  <details><summary>Original coordinates</summary><p class="sub">Local rectangle ${c.rect.join(', ')} relative to the old corner. Source outline in pixels · ${c.area.map(v=>v.join(', ')).join(' / ')}${c.trace?' · cut from '+c.trace.join(' to '):''}</p></details></section>`;
 };
 root.innerHTML=`<div class="row bar">${href('#cuts/'+n+'/all/0','All wider views on this scan')}${href(page(n)+'/'+r.box,'Locate on page')}${r.id>1?cutLink(recuts[r.id-2],'← Previous'):''}${r.id<recuts.length?cutLink(recuts[r.id],'Next →'):''}</div>
 <h1>${h(name(n))} · ${h(r.box)}</h1>
 ${({3874:href(key('recuts-carry'),'Compare both continuations'),1861:href(key('recuts-carry',5),'See the shorter continuation'),3586:href(key('recuts-enclose'),'Compare two echoes'),830:href(key('recuts-bars'),'Inspect both bars'),2089:href(key('recuts-turn'),'Inspect the outer arc')})[r.id]||''}
 <p>Red follows the old box. Blue shows the extra margin. Green marks a possible opening. ${href('recuts/sheets/'+r.sheet+'.jpg','Sheet '+r.sheet+' · item '+r.item)} · ${href('recuts/report.md','Results')}</p>
 <label><input id="cutToggle" type="checkbox" checked> Show outlines</label>
 <div class="split bar"><div id="cutPanels">
 ${fixed?panel('Rechecked in the passage',fixed.note,fixed):''}
 ${panel('First reader',cutText(r.vote),r.pro,r.reader)}
 ${r.again?panel('Independent check',cutText(r.again),r.alt,r.check):''}</div>
 <div class="paper"><h3>On the original page</h3>${picture(p,b)}${boxNotes(n,b,maps[n].indexOf(b))}${source(p)}
 <p>Earlier condition · ${[r.prior,r.second].filter(Boolean).map(s=>({I:'Possible art',F:'Clipped',K:'Usable',J:'Combined','?':'Unresolved'})[s]).join(' / ')}</p>
 ${fixed?href('recuts/page'+fixed.panel+'.png','Continuous passage · original pixels'):''}</div></div>
 ${cutCompare(r)}`;
 $('cutToggle').onchange=()=>root.querySelectorAll('.cutmarks').forEach(g=>g.style.visibility=$('cutToggle').checked?'visible':'hidden');
}


'use strict';
const barFields=[
 ['Position',{L:'At left',R:'At right',I:'Between forms',S:'Alone','?':'Unclear'}],
 ['Posts through bar',{N:'None',T:'One',P:'Two or more','?':'Unclear'}],
 ['Above',{B:'Bare',H:'Open hook',O:'Closed eye',F:'Spot',X:'Other row or drawing','?':'Unclear'}],
 ['Contact',{J:'Touches',G:'Clear ground','?':'Uncertain','-':'No mark to check'}]
];
const barWords=c=>c==='-'?'No clear shared bar in the window':c==='?'?'Unresolved ink or link':
 [...c].map((k,i)=>barFields[i][1][k]+(i===1?' through bar':'')).join(' · ');
const barURL=(mask='****',n=0,o=0,mode='link')=>'#bars/'+mask.replaceAll('?','q')+'/'+n+'/'+o+'/'+mode;
const barGroups=new Map();
const barRows=barList.map(([a,c,b,d,left,right,why,stage],j)=>{
 const r=interiors[j];
 if(r.group&&c.startsWith('LN')&&'BHOF'.includes(c[2])&&!interiorReview[r.id]&&(!r.other||r.other===r.profile)&&(!r.w||r.w===r.v)){
   if(!barGroups.has(r.group))barGroups.set(r.group,[]);
   barGroups.get(r.group).push(r.id);
 }
 return {...r,a,c,b,d,left,right,why,stage};
});
function barNote(n,k){
 const z=interiorByBox.get(n+'/'+k);
 if(!z)return '';
 const r=barRows[z.id-1];
 return '<p>'+href('#bar/'+r.id,'Check the bar')+' · '+h(barWords(r.c))+(r.d&&r.d!==r.c?' · Readings differ':'')+'</p>';
}
function barTile(r){
 return `<article class="paper"><div class="row"><strong>${href('#bar/'+r.id,name(r.n))}</strong>${href(page(r.n)+'/'+r.k,r.k)}<small>${r.state==='open'?'Unassigned':r.state==='part'?'Partial overlap':'Close overlap'} · ${h(r.group||'Outside repeated set')}</small></div>
 <a href="#bar/${r.id}">${interiorImage(r)}</a>
 <p>${h(barWords(r.c))}</p>
 ${r.d?'<p class="'+(r.d===r.c?'sub':'note')+'">Second · '+h(barWords(r.d))+'</p>':''}${reviewedMiddle(r)}</article>`;
}
function barBrowse(code,n,offset,mode){
 const mask=/^[LRISq*][NTPq*][BHOFXq*][JGq*-]$/.test(code)?code.replaceAll('q','?'):'****';
 const labels={link:'Visible bars',mark:'With raised mark',all:'All positions',no:'No bar',unclear:'Uncertain feature',diff:'Different readings',twice:'Second reading',open:'Unassigned',turned:'Other turned views',ring:'Rings',test:'Forecast targets',switch:'Opposite mark on another page'};
 const list=barRows.filter(r=>{
  if(n&&r.n!==n)return false;
  for(let i=0;i<4;i++)if(mask[i]!=='*'&&mask[i]!==r.c[i])return false;
  return mode==='all'||mode==='link'&&r.c.length===4||mode==='no'&&r.c==='-'||mode==='mark'&&'HOF'.includes(r.c[2])||mode==='diff'&&r.d&&r.c!==r.d||mode==='twice'&&r.d||mode==='unclear'&&r.c.includes('?')||mode==='open'&&r.state==='open'||mode==='turned'&&r.kind!=='ring'&&Number(r.turn)%360||mode==='ring'&&r.kind==='ring'||mode==='test'&&barPred[r.id]||mode==='switch'&&barOther[r.id];
 });
 const start=offset>0&&offset<list.length?offset:0;
 const go=i=>barURL(mask,n,i,mode);
 const nav=`<div class="row bar">${start?href(go(start-12),'← Previous'):''}<strong>${list.length?(start+1)+'–'+Math.min(start+12,list.length)+' of ':''}${list.length.toLocaleString('en')} views</strong>${new Set(list.map(r=>r.n)).size} scans ${start+12<list.length?href(go(start+12),'Next →'):''}</div>`;
 root.innerHTML=`<h1>Two low turns under one stroke</h1>
 <p class="lead">Look for a small hook, eye or spot above the shared stroke. Follow its foot down. Does it touch the bar? Check the row above for an incoming tail.</p>
 <div class="row">${href(barURL(),'Reset')}${href('#repetition/54','Three beside the pool')}${href(barURL('LN**',0,0,'switch'),'Compare marked and bare')}${href('crests/read.md','Reader guide')}${href('crests/report.md','Results')}${href('crests/scans.csv','Coverage')}</div>
 <div id="barFilters"><div class="row bar">${barFields.map(([label,choices],i)=>'<label class="profile-select">'+label+'<select id="bf'+i+'">'+opts(choices,'Any')+'</select></label>').join('')}</div>
 <div class="row bar"><select id="bfPage" aria-label="Scan">${opts(Object.fromEntries(pages.map(p=>[p.n,name(p.n)])),'All scans')}</select>
 <select id="bfMode" aria-label="Scope">${Object.entries(labels).map(([k,label])=>'<option value="'+k+'">'+label+'</option>').join('')}</select>${n?href(page(n),'Full photograph'):''}</div></div>
 <p class="sub">First readings set the filters. Count the leftmost bar whose centre falls between the ticks. The ticks can divide one stroke. Open the full row before deciding.</p>
 ${nav}<div class="two" id="barResults">${list.slice(start,start+12).map(barTile).join('')||'No eligible views here. Check the scan notes or widen the filters.'}</div>${nav}`;
 [...mask].forEach((m,i)=>$('bf'+i).value=m==='*'?'':m);
 $('bfPage').value=n||'';$('bfMode').value=mode;
 $('barFilters').onchange=()=>location.hash=barURL(barFields.map((f,i)=>$('bf'+i).value||'*').join(''),+$('bfPage').value,0,$('bfMode').value);
}
function barRead(r){
 const n=r.n,p=pages[n-1],b=getBox(n,r.k),i=maps[n].indexOf(b);
 const panel=(name,reader,c)=>'<p><b>'+name+'</b> · '+href('crests/votes/'+reader+'.md','Notes from '+reader)+' · '+h(c)+'<br>'+h(barWords(c))+'</p>';
 const others=(barOther[r.id]||[]).map(id=>barRows[id-1]);
 const label={pool:'Overall',layout:'Layout',width:'Add width',combined:'Add seven features',left:'Also left neighbour',right:'Also right neighbour',raised:'Add mark to width and layout'};
 const pred=barPred[r.id];
 const score=(task,rows)=>'<h3>'+task+'</h3>'+rows.map(([m,guess,hit,prob])=>'<p>'+label[m]+' · '+h(task==='Mark'?(guess==='1'?'Marked':'Bare'):edgeNames[guess])+' · '+Math.round(prob*100)+'% · '+(hit?'correct':'miss')+'</p>').join('');
 const s=Math.floor((r.id-1)/24)+1;
 root.innerHTML=`<div class="row bar">${href(barURL('****',n,0,'all'),'This scan')}${href(page(n)+'/'+r.k,'Page map')}${href('#middle/'+r.id,'Interior strokes')}${r.left?href('#bar/'+r.left,'← Across left gap'):''}${r.right?href('#bar/'+r.right,'Across right gap →'):''}</div>
 <h1>${h(name(n))} · ${h(r.k)}</h1><div class="split"><div class="paper">${interiorImage(r)}
 <p class="sub">${href('middles/sheets/'+s+'.jpg','Sheet '+s+' · item '+((r.id-1)%24+1))} · ${href('crests/read.md','Count definitions')} · ${b.b.join(', ')}</p>
 ${reviewedMiddle(r)}${panel('First',r.a,r.c)}${r.d?panel('Independent check',r.b,r.d):''}
 ${picture(p,b)}${boxNotes(n,b,i)}${source(p)}</div>
 <div class="paper"><h2>With the earlier features</h2>
 <p>${h(profileWords(r.profile))}</p><p>${h(interiorText(r.v))}</p>
 ${r.group?href(intURL(r.group,0,0,'linked'),'All seven-feature matches'):'No repeated set'}
 ${pred?score('Mark',pred.mark)+score('Right edge',pred.end)+'<p class="sub">Probability of the first choice on a scan left out of fitting. The right edge test uses the visible mark.</p>':'<p>Outside forecast · '+h(r.why||'Used for fitting')+'</p>'}
 ${href('crests/report.md','What can we recover?')}</div></div>
 ${others.length?'<h2>Same seven features, opposite reading above</h2><p>First judgments on other scans. Compare the rest of each line before treating the strokes as equivalent.</p><div class="two">'+others.map(barTile).join('')+'</div>':''}`;
}

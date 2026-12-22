'use strict';
const interiorByBox=new Map(),interiorGroups=new Map();
const interiors=interiorList.map(([id,n,k,reader,v,checker,w,profile,other,flag,state,kind,turn,group,lead])=>{
 const r={id,n,k,reader,v,checker,w,profile,other,flag,state,kind,turn,group,lead};
 interiorByBox.set(n+'/'+k,r);
 if(group){
  if(!interiorGroups.has(group))interiorGroups.set(group,[]);
  interiorGroups.get(group).push(r);
 }
 return r;
});
const interiorCounts={'0':'None','1':'One','2':'Two','3':'Three','4':'Four or more','-':'No anchor','?':'Unclear'};
const interiorFields=[['Left edge',edgeNames],['High pair',pairNames],['Right edge',edgeNames],
 ['Shafts',{P:'Two long shafts',B:'Low bar crosses both',S:'Unequal step',M:'Multiple pairs',N:'No pair','?':'Unclear'}],
 ['Pinched lobes',{Y:'Present',N:'Absent','?':'Unclear'}],['Open bends',interiorCounts],['Short slants',interiorCounts]];
function interiorText(code){
 return interiorFields.slice(3).map(([field,labels],i)=>field+' · '+labels[code[i]]).join(' / ');
}
function reviewedMiddle(r){
 const x=interiorReview[r.id];
 if(!x)return '';
 const label={extend:'Wider cut',divide:'Alternative division',qualify:'Additional detail',reconsider:'Uncertain feature',reject:'False match'};
 return '<p class="note">'+href(x.link,label[x.action])+' · '+h(x.evidence)+'</p>';
}
function interiorNote(n,k){
 const r=interiorByBox.get(n+'/'+k);
 return r?reviewedMiddle(r)+'<p>'+href('#middle/'+r.id,'Inspect low strokes')+' · '+h(interiorText(r.v))+(r.w&&r.v!==r.w?' · Second reading differs':'')+'</p>':'';
}
function interiorImage(r){
 const s=Math.floor((r.id-1)/24)+1,j=(r.id-1)%24;
 return `<svg role="img" aria-label="Ink on ${h(name(r.n))} · ${h(r.k)}" viewBox="${Math.floor(j/12)*508+28} ${j%12*138+2} 476 134"><image width="1016" height="1656" href="middles/sheets/${s}.jpg"/></svg>`;
}
const intURL=(mask='*******',n=0,start=0,mode='all')=>'#middles/'+mask.replaceAll('?','q')+'/'+n+'/'+start+'/'+mode;
const intMask=r=>(r.profile?r.profile.slice(0,3):'***')+r.v;
function interiorTile(r){
 return `<article class="paper"><div class="row"><strong>${href('#middle/'+r.id,name(r.n))}</strong>${href(page(r.n)+'/'+r.k,r.k)}<small>${r.state==='open'?'Unassigned':r.state==='part'?'Partial overlap':'Close overlap'}${r.kind==='ring'?' · Ring':''}</small></div>
 <a href="#middle/${r.id}">${interiorImage(r)}</a>${reviewedMiddle(r)}
 <p>${h(interiorText(r.v))}</p>
 ${r.w&&r.w!==r.v?'<p class="note">Second · '+h(interiorText(r.w))+'</p>':''}
 <small>${r.profile?h(profileWords(r.profile)):'No earlier four-field profile'}</small>
 <p>${r.group?href(intURL(r.group,0,0,'linked'),interiorGroups.get(r.group).length+' with these seven features'):h(r.flag||'Only on this scan')}${r.lead?' · Compare named examples':''}</p></article>`;
}
function interiorBrowse(pattern,n,offset,mode){
 const mask=/^[A-Zq0-4*-]{7}$/.test(pattern)?pattern.replaceAll('q','?'):'*******';
 const labels={all:'All inspected',linked:'Repeated on different scans',open:'Unassigned',leads:'Unassigned with named parallels',two:'Two readings',diff:'Different readings',ring:'Rings',turned:'Other turned views',unresolved:'Unresolved window',revised:'After full row review',extra:'Added edge readings',conflict:'Different edge readings',test:'Forecast targets'};
 const list=interiors.filter(r=>{
  if(n&&r.n!==n)return false;
  const code=intMask(r);
  for(let i=0;i<7;i++)if(mask[i]!=='*'&&mask[i]!==code[i])return false;
  return mode==='all'||mode==='linked'&&r.group||mode==='open'&&r.state==='open'||mode==='leads'&&r.lead||mode==='two'&&r.w||mode==='diff'&&r.w&&r.v!==r.w||mode==='ring'&&r.kind==='ring'||mode==='turned'&&r.kind!=='ring'&&Number(r.turn)%360||mode==='unresolved'&&r.v==='????'||mode==='revised'&&interiorReview[r.id]||mode==='extra'&&lateEdges[r.id]||mode==='conflict'&&r.other&&r.profile!==r.other||mode==='test'&&interiorForecast[r.id];
 });
 const start=offset>0&&offset<list.length?offset:0;
 const go=i=>intURL(mask,n,i,mode);
 const nav=`<div class="row bar">${start?href(go(start-12),'← Previous'):''}<strong>${list.length?(start+1)+'–'+Math.min(start+12,list.length)+' of ':''}${list.length.toLocaleString('en')} views</strong>${new Set(list.map(r=>r.n)).size} scans ${start+12<list.length?href(go(start+12),'Next →'):''}</div>`;
 const menus=interiorFields.map(([label,choices],i)=>`<label class="profile-select">${label}<select id="mf${i}">${opts(choices,'Any')}</select></label>`);
 root.innerHTML=`<h1>Look inside a recurring shape</h1>
 <p class="lead">Compare the short open curves before two stacked lobes or a falling eye. Count slants before a broad upturn separately. Red corners locate the old window.</p>
 <div class="row">${href(intURL(),'Reset')}${href(patternURL(),'Recurring patterns')}${href(compareURL(7),'Compare three passages')}${href('#chain','Five variations by the pool')}${href('middles/read.md','Reader guide')}${href('middles/report.md','Results')}${href('middles/scans.csv','Coverage')}</div>
 <div id="middleFilters"><div class="row bar">${menus.slice(3).join('')}</div>
 <div class="row bar">${menus.slice(0,3).join('')}</div>
 <div class="row bar"><select id="mfPage" aria-label="Scan">${opts(Object.fromEntries(pages.map(p=>[p.n,name(p.n)])),'All scans')}</select>
 <select id="mfMode" aria-label="Scope">${Object.entries(labels).map(([k,label])=>'<option value="'+k+'">'+label+'</option>').join('')}</select>${n?href(page(n),'Full photograph'):''}</div></div>
 <p class="sub">First readings set the filters. “None” means zero before a visible anchor. “No anchor” means that counting condition was absent. One match in all seven features can still differ in unmeasured ink.</p>
 ${nav}<div class="two" id="middleList">${list.slice(start,start+12).map(interiorTile).join('')||'No eligible views here. Check the scan notes or widen the filters.'}</div>${nav}`;
 [...mask].forEach((m,i)=>$('mf'+i).value=m==='*'?'':m);
 $('mfPage').value=n||'';$('mfMode').value=mode;
 $('middleFilters').onchange=()=>location.hash=intURL(interiorFields.map((f,i)=>$('mf'+i).value||'*').join(''),+$('mfPage').value,0,$('mfMode').value);
}
function addedProfile(r){
 const z=lateEdges[r.id];
 if(!z)return '';
 const [sheet,item,a,b]=z;
 const line=(reader,profile)=>'<p>'+href('middles/outer/votes/'+reader+'.md','Reader '+reader)+' · '+h(profileWords(profile))+'</p>';
 return '<div class="note"><b>Additional edge readings</b>'+line(a,r.profile)+(b?line(b,r.other):'')+href('middles/outer/sheets/'+sheet+'.png','Sheet '+sheet+', item '+item)+' · '+href('middles/outer/read.md','Reading guide')+'</div>';
}
function interiorRead(r){
 const n=r.n,p=pages[n-1],b=getBox(n,r.k),i=maps[n].indexOf(b),s=Math.floor((r.id-1)/24)+1;
 const others=interiorReview[r.id]?.action==='reject'?[]:(interiorGroups.get(r.group)||[]).filter(o=>o.n!==n&&interiorReview[o.id]?.action!=='reject');
 const named=others.filter(o=>o.state==='close');
 const labels=o=>ledger[o.n][maps[o.n].indexOf(getBox(o.n,o.k))][1].map(address=>{
  const [id,j]=address.split('/');
  return href(key(id,+j),entries[id].title+' · '+roles[sites[id][+j].role]);
 }).join(' / ');
 const near=others.filter(o=>o.state!=='close').sort((a,c)=>Math.abs(a.n-n)-Math.abs(c.n-n));
 const suggestions=[...named,...near];
 const forecasts=interiorForecast[r.id];
 const panel=(name,reader,c)=>`<p><b>${name}</b> · ${href('middles/votes/'+reader+'.md','Notes from '+reader)}<br>${h(interiorText(c))}</p>`;
 const mask=intMask(r);
 root.innerHTML=`<div class="row bar">${href(intURL('*******',n),'All interiors on this scan')}${href(page(n)+'/'+r.k,'Locate on the page')}${r.id>1?href('#middle/'+(r.id-1),'← Previous'):''}${r.id<interiors.length?href('#middle/'+(r.id+1),'Next →'):''}</div>
 <h1>${h(name(n))} · ${h(r.k)}</h1>
 <div class="split"><div class="paper">
 ${interiorImage(r)}
 <p class="sub">${href('middles/sheets/'+s+'.jpg','Sheet '+s+' · item '+((r.id-1)%24+1))} · ${href('middles/read.md','Count definitions')} · ${b.b.join(', ')}</p>
 ${reviewedMiddle(r)}
 ${repeats.includes(r.id)?href('#repetition/'+(53+repeats.indexOf(r.id)),'Compare all three windows'):''}
 ${patternIndex.get(r.group)?.options.length?href('#related/'+r.group,'Change one feature'):''}
 ${poolRows.includes(r.id)?href('#poolRows/'+(32+poolRows.indexOf(r.id)),'Inspect the whole row and both readings'):''}
 ${trialLookup.has(r.id)?href(compareURL(trialLookup.get(r.id)),'Inspect the comparison with two other pages'):''}
 ${[3094,4979,1656,583,21872,13992,14615].includes(r.id)?passagePanel([3094,4979,1656,583,21872,13992,14615].indexOf(r.id)+1):''}
 ${panel('First',r.reader,r.v)}${r.w?panel('Independent check',r.checker,r.w):''}
 ${forecasts?'<div class="note"><b>Forecast · '+(r.profile[2]==='D'?'bends':'slants')+'</b><br>'+Object.entries(forecasts).map(([m,c])=>m+' · '+['0','1','2+'][c]).join(' / ')+'<br>'+href('middles/report.md','How the guesses were made')+'</div>':''}
 ${r.group?'<p>'+href(intURL(r.group,0,0,'linked'),'All comparable windows with the same seven features')+'</p>':'<p class="sub">Outside repeated sets · '+h(r.flag||'Only on this scan')+'</p>'}
 <div class="row">${href(intURL(mask.slice(0,5)+'*'+mask[6]),'Vary bends')}${href(intURL(mask.slice(0,6)+'*'),'Vary slants')}${href(intURL('***'+r.v),'Vary edges')}${href(intURL(mask.slice(0,3)+'****'),'Vary interior')}</div>
 ${picture(p,b,'context')}${source(p)}
 </div><div class="paper">${labels(r)}${boxNotes(n,b,i)}${addedProfile(r)}${profileNotes(outlineByBox.get(n+'/'+r.k))}${cutNote(n,r.k)}${echoNote(n,r.k)}${shaftLink(n,r.k)}</div></div>
 ${suggestions.length?'<h2>Compare other scans</h2><p>These have the same measured features. A nearby dictionary selection can be an example, an alternative or a counterexample. Compare the entire stretch before adopting any identification.</p><div class="two">'+suggestions.slice(0,6).map(o=>'<section>'+labels(o)+interiorTile(o)+'</section>').join('')+'</div>':''}`;
}
const trialLookup=new Map();
for(const t of interiorTrials)for(const side of ['base','A','B'])trialLookup.set(+t[side].id,t.i);
function passagePanel(panel){
 const path='middles/passages/'+panel;
 return '<p>'+href(path+'.png','Full-size lines')+' · '+href(path+'-page.jpg','Illustration and page')+'</p><div class="sheet passage"><a href="'+path+'.png"><img style="max-width:none;width:1660px" src="'+path+'.png" alt="Continuous lines with guide corners"></a></div>';
}
const compareURL=i=>'#compareInk/'+i;
const expandedTrial=[7,21,3,5,2,4,42,78];
function compareInk(t){
 const {i,task}=t,anchor=expandedTrial.indexOf(i);
 const compare=side=>{
  const q=t[side],r=interiors[q.id-1],s=side==='base'?'Reference':side;
  return `<article class="paper"><h2>${s} · ${href('#middle/'+r.id,name(r.n))}</h2>
  ${interiorImage(r)}
  <p>${href(page(r.n)+'/'+r.k,'Page and neighbours')} · ${getBox(r.n,r.k).b.join(', ')}</p>
  <div class="trialNotes" hidden>${s!=='Reference'?'<h3>'+(side===t.same?'Seven features':'Three features with different interior')+' · '+q.similarity+'</h3>':''}
  <p>${h(profileWords(r.profile))}<br>${h(interiorText(r.v))}</p>
  ${(q.votes||[]).map((v,j)=>'<p><b>'+href(v.notes.split('#')[0],'Reader '+(j+1))+' · '+({F:'Full',N:'Different',P:'Partial','?':'Unclear'})[v.score]+'</b> '+h(v.ink)+'<br><small>Left · '+h(v.left)+' / Right · '+h(v.right)+'</small></p>').join('')}
  ${anchor<0?picture(pages[r.n-1],getBox(r.n,r.k),'context'):passagePanel(8+anchor*3+['base','A','B'].indexOf(side))}
  </div></article>`;
 };
 root.innerHTML=`<div class="row bar">${i>1?href(compareURL(i-1),'← Previous'):''}
 <select id="trSelect" aria-label="Comparison">${interiorTrials.map(r=>'<option value="'+r.i+'" '+(r.i===i?'selected':'')+'>'+r.i+' · '+fol(interiors[r.base.id-1].n)+'</option>').join('')}</select>
 ${i<interiorTrials.length?href(compareURL(i+1),'Next →'):''}${href('middles/report.md','Results')}${href('middles/unassigned/sheets/'+Math.ceil(i/8)+'.jpg','Original comparison sheet')}</div>
 <h1>How far does the resemblance go?</h1>
 <p>Inspect the ${task} and surrounding marks. Both choices, one or neither may repeat the reference. Red ticks mark provisional cuts.</p>
 <button id="showVotes">Show both readings</button>
 <div class="trialNotes" hidden><p>The search matched edges and the high pair in both. One choice also shared four interior features. The score measures image similarity.</p>
 ${anchor>=0?href('#entry/middles-t'+i+'/0','Follow the full rows')+' · '+href('middles/passages/b'+(Math.floor(anchor/2)+1)+'.md','Independent extended reading'):''}</div>
 <div class="triad">${['base','A','B'].map(compare).join('')}</div>`;
 $('trSelect').onchange=()=>location.hash=compareURL($('trSelect').value);
 $('showVotes').onclick=()=>{
  root.querySelectorAll('.trialNotes').forEach(p=>p.hidden=!p.hidden);
  $('showVotes').textContent=root.querySelector('.trialNotes').hidden?'Show both readings':'Hide readings';
 };
}

const poolRows=[11606,11613,11693,11700,11708,11712,15663,15666,15676,15683,15685,15722,15797,15857,15867,15871,15895,15911,15918,15954,15961];
function wheelCompare(i){
 const j=i-32,r=interiors[poolRows[j]-1];
 const t=i<38?1:i<46?3:5;
 const path='middles/passages/';
 const section=n=>[32,33,36,38,39].includes(n)?'Beside figures':n<38?'Curved row':'Running line';
 const notes=['Pale first bowl. Upper join close to the drawing.','An open curve then a low round.','A small curve, no separate round. The guide extends into the next stretch.','Two further curves before the fall. The intervening round may be open.','A separate round after the curve.','Possible oval merged with the low lobe.','Two stretches in the window.','Compare directly below the water.','Compare the isolated run above.','Two scoops and an open fork. Set aside as a direct match.','Close in order to the upper inscription.','Small left tip.','Two separate rounds before the tall pair.','A crossed eye intervenes. The low wedge is faint.','A crossed loop and a short gap to the shafts.','The final stroke reaches another pair below.','Faint or open upper lobe.','Pronounced left projection.','One shallow turn here. Compare two below.','Pale upper return.','Dark opening has several small light spaces.'];
 const go=n=>'#poolRows/'+n;
 root.innerHTML=`<div class="row bar">${i>32?href(go(i-1),'← Previous'):''}${i<52?href(go(i+1),'Next →'):''}${href('#pool','Earlier comparison')}${href('#entry/middles-crossing/0','Three adjacent rows')}${href('middles/report.md','Results')}</div>
 <h1>Between the figures and the lines</h1>
 <p class="lead">${name(r.n)} · ${section(i)} · ${i} of panels 32–52</p>
 <div class="split"><div class="paper">${interiorImage(r)}
 <p>${notes[j]}</p>
 <div class="row">${href('#middle/'+r.id,'Stroke readings')}${href(page(r.n)+'/'+r.k,'Page map')}${href(path+i+'-local.png','Local view')}${[t,t+1].map(n=>href(path+'wheel'+n+'.md','Reader '+n)).join('')}</div>
 <p class="sub">Original frame · ${getBox(r.n,r.k).b.join(', ')}. Scroll across the full lines below. The corners mark the old rectangle.</p>
 </div><div class="paper"><h2>All 21 search results</h2>
 ${['Beside figures','Curved row','Running line'].map(s=>'<p>'+s+'</p><div class="row">'+poolRows.map((id,k)=>section(k+32)===s?href(go(k+32),k+32+' · '+fol(interiors[id-1].n),i===k+32?'btn active':'btn'):'').join('')+'</div>').join('')}</div></div>
 ${passagePanel(i)}`;
 const frame=root.querySelector('.passage');
 frame.scrollLeft=Math.max(0,830-frame.clientWidth/2);
}

'use strict';
const patternURL=(mode='all',n=0,start=0)=>'#patterns/'+mode+'/'+n+'/'+start;
const patternData=[...interiorGroups].map(([code,items])=>{
 const scans=new Set(items.map(r=>r.n));
 const first=items.find(r=>!interiorReview[r.id]&&r.w===r.v&&(!r.other||r.other===r.profile))||items[0];
 const next=items.find(r=>r.n!==first.n&&!interiorReview[r.id])||items.find(r=>r.n!==first.n);
 const close=items.filter(r=>r.state==='close');
 const open=items.filter(r=>r.state==='open');
 const difference=items.filter(r=>r.w&&r.w!==r.v||r.other&&r.other!==r.profile);
 return {code,items,scans,first,next,close,open,difference};
}).sort((a,b)=>b.scans.size-a.scans.size||(a.code<b.code?-1:1));
const patternIndex=new Map(patternData.map(t=>[t.code,t]));
const oneChange=(s,t)=>s.slice(0,3)===t.slice(0,3)&&[3,4,5,6].filter(i=>s[i]!==t[i]).length===1;
for(const t of patternData)t.options=patternData.filter(o=>oneChange(t.code,o.code));
function patternWords(code){
 return interiorFields.slice(0,3).map(([,d],i)=>d[code[i]]).join(' · ');
}
function patternInfo(t){
 const {code,first,next,items,open,scans,difference,close}=t;
 const frame=r=>'<a href="#middle/'+r.id+'">'+interiorImage(r)+h(fol(r.n))+' · '+h(r.k)+'</a>'+reviewedMiddle(r);
 const v=t.options[0],field=v&&[3,4,5,6].find(i=>code[i]!==v.code[i]);
 const c=close[0],m=open[0],f=difference[0];
 const named=c?ledger[c.n][maps[c.n].indexOf(getBox(c.n,c.k))][1][0].split('/'):null;
 return `<article class="paper">
 <div class="tag">${scans.size} scans · ${items.length} views · ${open.length} unassigned</div>
 <h2>${href(intURL(code,0,0,'linked'),patternWords(code))}</h2>
 <p>${h(interiorText(code.slice(3)))}</p>
 <div class="two">${frame(first)}${frame(next)}</div>
 <p class="row">${named?href(key(named[0],+named[1]),'Overlaps '+entries[named[0]].title):'No close overlap'}${m?href('#middle/'+m.id,'Unassigned example'):''}${f?href('#middle/'+f.id,'See disagreement'):''}</p>
 ${v?`<p class="note">${href(intURL(v.code,0,0,'linked'),interiorFields[field][0]+' · '+interiorFields[field][1][v.code[field]])} · ${href('#related/'+code,'Compare all '+t.options.length+' one-feature changes')}</p>`:href(intURL(code.slice(0,3)+'****'),'Widen to all interiors')}
 </article>`;
}
function patternShelf(mode='all',n=0,start=0,base=null){
 const modes={all:'By number of scans',rare:'Fewest scans first',unlinked:'Without close overlaps',change:'One feature varies',diff:'Readers differ',lead:'Unassigned and named overlap',ring:'Includes a circular track'};
 const options=base?base.options:patternData;
 const set=options.filter(t=>(!n||t.scans.has(n))&&(mode==='all'||mode==='rare'||mode==='unlinked'&&!t.close.length||mode==='change'&&t.options.length||mode==='diff'&&t.difference.length||mode==='lead'&&t.open.length&&t.close.length||mode==='ring'&&t.items.some(r=>r.kind==='ring')));
 if(mode==='rare')set.reverse();
 if(start>=set.length||start<0)start=0;
 const go=s=>base?'#related/'+base.code+'/'+s:patternURL(mode,n,s);
 const nav=`<div class="row bar">${start?href(go(start-8),'← Back'):''}<strong>${set.length?(start+1)+'–'+Math.min(start+8,set.length)+' of ':''}${set.length.toLocaleString('en')} patterns</strong>${start+8<set.length?href(go(start+8),'Next →'):''}</div>`;
 root.innerHTML=`<h1>${base?'Change one feature':'Recurring patterns'}</h1>
 <p class="lead">Compare positions sharing seven observations. A close overlap can include a counterexample. An extra loop, a raised hook or even a whole intervening shape may escape this search.</p>
 <div class="row">${href(patternURL(),'All patterns')}${href(intURL(),'Choose strokes')}${href('#repetition/53','Three in a row')}${href('middles/families.csv','Counts')}${href('middles/report.md','How to read these')}</div>
 ${base?'<h2>Starting pattern</h2>'+patternInfo(base)+'<h2>Same edges and high pair, one interior difference</h2>':`<div class="row bar"><select id="sortPatterns" aria-label="Filter">${Object.entries(modes).map(([v,s])=>'<option value="'+v+'">'+s+'</option>').join('')}</select><select id="patternPage" aria-label="Occurs on scan">${opts(Object.fromEntries(pages.map(p=>[p.n,name(p.n)])),'Any scan')}</select></div>`}
 ${nav}<div class="two" id="patternList">${set.slice(start,start+8).map(patternInfo).join('')||'No comparable patterns. The original reservations and exposure exclusions apply.'}</div>${nav}`;
 if(!base){
  $('sortPatterns').value=mode;$('patternPage').value=n||'';
  $('sortPatterns').onchange=$('patternPage').onchange=()=>location.hash=patternURL($('sortPatterns').value,+$('patternPage').value);
 }
}
const repeats=[9629,13136,520,2440,3160];
function repetitionView(panel){
 const idx=panel-53,id=repeats[idx];
 const x=interiors[id-1];
 const text=[
 'The same orientation and high pair recur. Compare the low turns before the round and the openings in the stacked lobes. Beyond the three, the angular beginning returns with another finish.',
 'Check the lifted mark above the bar in each stretch. A low bend and stacked lobes recur even where the high mark disappears. Long downstrokes from the upper row approach the stacks.',
 'The first outline holds a crossed loop and a separate round. The last is much shorter. Compare their returns beside the plant stem.',
 'Look for a round after the first low bar. A lighter interval and rising stroke make the division difficult. The apparent repetition depends on the cut.',
 'The two bars, ovals and crossed loops flank a stack and sloping strokes. The long falling curve from above runs close to the high return.'
 ];
 root.innerHTML=`<h1>Three consecutive windows</h1>
 <div class="row bar">${repeats.map((m,i)=>href('#repetition/'+(i+53),fol(interiors[m-1].n),idx===i?'btn active':'btn')).join('')}${href(patternURL(),'Recurring patterns')}${href('middles/sequence-scores.csv','All scores')}</div>
 <h2>${name(x.n)} · ${idx<2?'All three agree in the search':'Only the outer two agree in the search'}</h2>
 <p class="lead">${text[idx]}</p>${passagePanel(panel)}
 <div class="row bar">${href('middles/passages/three1.md','Reader A')}${href('middles/passages/three2.md','Reader B')}${href('middles/report.md','What the test found')}</div>
 <div class="triad">${interiors.slice(id-2,id+1).map(interiorTile).join('')}</div>`;
 const frame=root.querySelector('.passage');
 frame.scrollLeft=Math.max(0,830-frame.clientWidth/2);
}


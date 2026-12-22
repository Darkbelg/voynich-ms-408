'use strict';
const $=id=>document.getElementById(id),root=$('main');
const h=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const href=(u,t,c='')=>`<a class="${c}" href="${h(u)}">${h(t)}</a>`;
const img=(src,t='')=>`<img loading="lazy" src="${h(src)}" alt="${h(t)}">`;
const fol=n=>pages[n-1].label.replace(/^(\d)/,'f$1');
const name=n=>`Scan ${n} · ${fol(n)}`;
const lanes={middles:'Inside recurring forms',recuts:'Across different cuts','outlines/pool':'Wheel and pool','outlines/light':'Measured openings',outlines:'Strokes in context','outlines/contact':'Across the cut',turns:'From rings to rows','loss/hidden':'Concealed ink',doubles:'Immediate repetitions',loss:'Damaged writing','continuity/a':'Continuous rows · A','continuity/b':'Continuous rows · B',flanks:'Across a gap','trials/early':'Matched shapes · early','trials/late':'Matched shapes · late',transfer:'Turning short runs',meaning:'Figures and captions',surfaces:'Later material',entries:'Position & neighbours',syntax:'Sequences & breaks',anchors:'Plants & vessels',rings:'Circular writing',challenge:'Figure labels',earlier:'Earlier dictionary'};
const roles={example:'Example',variant:'Comparison',counter:'Counterexample',uncertain:'Uncertain'};
const page=n=>'#map/'+n,old=n=>'../08-concordance/index.html#'+n;
const key=(id,i=0)=>'#entry/'+id+'/'+i;
const index=pages.map(()=>[]);
for(const [id,ss] of Object.entries(sites))ss.forEach((s,i)=>index[s.scan-1].push({...s,id,i}));
const source=p=>`<div class="row sub">${href(p.file,'Original TIFF')}${href(p.url,'Yale · '+p.yale)}${href(old(p.n)+'/regions','Turned views')}${href(old(p.n)+'/tiles','Full scan walk')}${href(old(p.n),'Previous map')}</div>`;
const opts=(o,label)=>`<option value="">${label}</option>`+Object.entries(o).map(([v,t])=>`<option value="${h(v)}">${h(t)}</option>`).join('');
const turnBack=new Map();
for(const t of turned){
 const location=t.comparison+'/'+t.other;
 if(!turnBack.has(location))turnBack.set(location,[]);
 turnBack.get(location).push(t);
}
const turnLookup=new Map(turned.map(t=>[t.scan+'/'+t.box,t]));
const leads=new Map();
for(const [id,rows] of Object.entries(suggestions))
 for(const [n,k,i] of rows)leads.set(n+'/'+k,key(id,i));
const search={home:['',''],scans:['','']};
function home(scans){
  const mode=scans?'scans':'home';
  const list=Object.values(entries).sort((a,b)=>Object.keys(lanes).indexOf(a.lane)-Object.keys(lanes).indexOf(b.lane));
  root.innerHTML=`<div class="bar tag">MS 408 · ${pages.length} photographs · ${list.length} entries</div><h1>${scans?'Page maps':'Recurring structures'}</h1>
   <p class="lead">${scans?'Select a box to see the neighbouring lines and look for the same shape elsewhere.':'Follow a shape across the manuscript. Compare what stays together, what changes and where a proposed reading breaks down.'}</p>
   <div class="row note">${href("#repetition/54","Three in a row")}${href("#compareInk/7","Compare three passages")}${href("#entry/middles-return/0","Count the slants")}${href("#poolRows/45","Three rows on f84r")}${href("#pool","Wheel and pool")}${href("#angles","Which gap faces an angle?")}${href("#entry/outlines-bars/0","Where the gap changes")}${href("#return/82","Predict a hidden shaft")}${href("#entry/outlines-contact-arm/11","Six projecting arms")}${href("#walk","The hole on f115v")}${href("#bends","Four starts on f104r")}${href("#match/30","When the ranking loses")}${href(key('entries-edge'),'First three rows')}${href(key('syntax-SY01'),'Passage breaks')}${href(key('anchors-AN01'),'A label and a line')}${href(key('rings-R01'),'Four turns of a ring')}${href(page(158),'The foldout')}${href('#tests','Prediction results →')}</div>
   <div class="row bar"><input id="q" type="search" placeholder="${scans?'Scan, folio or page feature':'Try tall, curl, f108v or a scan number'}" aria-label="Search">
   <select aria-label="Filter" id="lane">${opts(scans?{rings:'Rings',changes:'Revised boxes',turned:'Turned views'}:lanes,scans?'All scans':'All studies')}</select><span id="count" class="sub"></span></div><div class="grid ${scans?'scans':''}" id="cards"></div>`;
  [$('q').value,$('lane').value]=search[mode];
  const draw=()=>{
    const [q,k]=search[mode]=[$('q').value,$('lane').value];
    const words=q.toLowerCase().trim().split(/\s+/);
    const matches=(content,ns)=>words.every(w=>/^\d+$/.test(w)?ns.includes(+w):/^f\d+[rv]$/.test(w)?ns.some(n=>new RegExp('(^|\\D)'+w.slice(1)+'(?!\\w)').test(pages[n-1].label)):content.includes(w));
    const cards=scans?pages.filter(p=>{
      let r=reviews[p.n];
      return (!k||(k==='changes'?r.added+r.retired.length:p.regions.some(z=>k==='rings'?z.kind==='ring':z.turn||z.kind==='ring')))&&matches([r.checked,r.outstanding,p.label,p.scope].join(' ').toLowerCase(),[p.n])
    }).map(p=>`<a class="card" href="${page(p.n)}"><div class="tag">Scan ${p.n}</div>${img('../08-concordance/'+p.map,fol(p.n))}<h3>${h(fol(p.n))}</h3><small>${maps[p.n].length} boxes · ${reviews[p.n].added} redrawn or added</small></a>`):
    list.filter(e=>(!k||e.lane===k)&&(!words[0]||matches(JSON.stringify([e,sites[e.id]]).toLowerCase(),sites[e.id].map(s=>s.scan)))).map(e=>{
      const ss=sites[e.id];
      return `<a class="card" href="${key(e.id)}"><div class="tag">${lanes[e.lane]}</div>${img(ss[0].src,e.title)}<h3>${h(e.title)}</h3><small>${ss.length} selections · ${new Set(ss.map(s=>s.scan)).size} scans</small></a>`
    });
    $('cards').innerHTML=cards.join('')||'No recorded matches.';$('count').textContent=cards.length+' results';
  };
  $('q').oninput=$('lane').onchange=draw;draw();
}
function picture(p,r,mode='context',extra=0){
  const z=r.zone&&mode!=='context'?p.regions.find(a=>a.id===r.zone):null;
  const [x,y,a,b]=z?r.uv:r.b,ang=extra+(mode==='context'||z?0:r.turn||0);
  const pad=mode==='context'?[325,158]:mode==='line'?[205,38]:[9,10];
  let w=a-x+2*pad[0],v=b-y+2*pad[1];if(ang%180){
    const phi=ang*Math.PI/180,c=Math.abs(Math.cos(phi)),s=Math.abs(Math.sin(phi));
    [w,v]=[w*c+v*s,v*c+w*s];
  }
  const file=mode==='small'?p.map:p.frame;
  const src=z?'../08-concordance/'+z.view:'../08-concordance/'+file;
  return `<svg class="${mode==='context'||mode==='line'?'context':'crop'}" viewBox="0 0 ${w} ${v}" role="img" aria-label="${h(name(p.n))}"><g transform="translate(${w/2} ${v/2}) rotate(${ang}) translate(${-(x+a)/2} ${-(y+b)/2})"><image width="${z?z.w:p.w}" height="${z?z.h:p.h}" href="${h(src)}" preserveAspectRatio="none"/>${mode==='context'||mode==='line'?`<rect class="outline" x="${x}" y="${y}" width="${a-x}" height="${b-y}" stroke="#c32c0a" fill="none" stroke-width="1.7" vector-effect="non-scaling-stroke"/>`:''}</g></svg>`;
}
function card(id,i){
  const s=sites[id][i];
  return `<a class="card" href="${key(id,i)}"><div class="tag">${roles[s.role]} · ${h(fol(s.scan))}</div>${img(s.src,s.visible)}<small>${h(s.visible)}</small></a>`;
}
function entry(id,i){
  const e=entries[id],ss=sites[id],s=ss[i],p=pages[s.scan-1];
  root.innerHTML=`<div class="row bar">${href('#home','← Dictionary')}<span class="tag">${lanes[e.lane]} · ${h(id)}</span>${href(e.lane==='earlier'?'../07-lexicon/index.html#'+id:e.lane==='entries'?'report.md':e.lane+'/report.md','Study notes')}</div>
  <h1>${h(e.title)}</h1><p class="lead">${h(e.form)}</p>
  <div class="split"><div class="paper" id="focus"><div class="row">${i?href(key(id,i-1),'← Previous'):''}<b>${h(name(s.scan))}</b><span>${i+1} / ${ss.length}</span>${i+1<ss.length?href(key(id,i+1),'Next →'):''}</div>
  <div class="row bar"><span class="chip">${roles[s.role]}</span><button id="rotate">Turn 90°</button><button id="fine">+15°</button><button id="back">−15°</button><label><input id="out" type="checkbox" checked> Outline</label>${href(page(s.scan)+'/site/'+id+'/'+i,'Locate on page')}</div>
  <div id="detail"></div><p>${h(s.visible)}</p><p><strong>Nearby</strong> · ${h(s.neighbours)}</p><p class="sub">${h(s.position)} · ${h(s.illustration)}</p>
  ${s.middle?`<aside class="note"><h3>Compared with ${href(key(id,s.target),name(ss[s.target].scan))}</h3>
   ${picture(pages[ss[s.target].scan-1],ss[s.target],'context',ss[s.target].turn)}
   <p>${href('#middle/'+s.middle,'Inspect low strokes')} · ${href('middles/report.md','Two readings')} · F full · P partial · N different · ? unclear</p></aside>`:`
  ${id==='recuts-chain'||id==='pools-02'||id==='trials-early-loops'?href('#chain','Inspect the whole line on f75r'):''}
  ${id==='recuts-carry'?href(i<5?'#recut/3874':'#recut/1861','Compare the original windows')+' · '+href('#shafts/1','Try the continuation'):''}
  ${id==='recuts-enclose'?href('#recut/3586','Compare both searches'):''}
  ${id==='recuts-bars'?href('#recut/830','Recover the high loops'):''}
  ${id==='recuts-turn'?href(i<2?'#recut/2089':'#recut/1566','Straighten the arc'):''}
  ${id===gapEntry?inkAcross(i):''}
  ${id==='outlines-light-facing'?href('#light/'+(i+1),'Separate views and all gaps on this row'):''}
  ${e.lane==='outlines/pool'||id==='meaning-ME01'?href('#pool','Compare the wheel and pool'):''}
  ${id==='outlines-return'?href('#return/'+(i+1),'Inspect separate sides and reader notes'):''}
  ${id==='outlines-bars'?href('outlines/report.md','Follow all three rows'):''}
  ${id==='outlines-contact-arm'?href('#return/82','Predict the hidden upright on f104r'):''}
  ${id==='loss-hidden-mask'?bendReading(i):''}`}
  ${s.inspection?`<aside class="note"><h3>Compared with ${href(key(id,s.target),name(ss[s.target].scan))}</h3>${picture(pages[ss[s.target].scan-1],ss[s.target],'context',ss[s.target].turn)}
    ${s.inspection===123?'<p><b>Closure unresolved.</b> Both readers of the whole wheel saw a cup whose upper rim may be open. The original two judgments below are unchanged.</p>':''}${href('inspection/report.md','Two readings')} · F full · P partial · N different · ? unclear</aside>`:''}
  ${id.startsWith('middles-t')?href(compareURL(+id.slice(9)),'Compare all three and reveal reader judgments'):''}
  ${id==='middles-crossing'?href('#poolRows/'+[45,46,47,44,39,40][i],'Trace the rows and all 21 cases'):''}
  ${id==='middles-oval'?passagePanel(i===2?2:1):''}
  ${id==='middles-return'?passagePanel(i+5)+'<p>'+href('#entry/outlines-return/114','Original cut on f104r')+'</p>':''}
  ${id==='outlines-return'&&i===114?href('#entry/middles-return/0','See the whole return beyond this cut'):''}
  ${s.reason?`<p>${h(s.reason)}</p>`:''}<p class="sub">${h(s.caution)}</p>
  <p class="sub">Original pixels · ${s.b.join(', ')} · ${s.turn}° clockwise · ${href(s.source,'Record')}</p>${source(p)}</div>
  <div>${[['Possible use',e.function],['Competing reading',e.rival],['Supporting observations',e.support],['Limits and counterexamples',e.against],['What to test',e.next]].map(([t,v])=>`<h3>${t}</h3><p>${h(v)}</p>`).join('')}
  <div class="note">These selections can overlap or show only part of a proposed group. A comparison is a lead. Word boundaries and meanings remain open.</div></div></div>
  <div class="row bar"><h2>Compare the ink</h2><select id="roles" aria-label="Comparison type">${opts(ss.some(r=>r.inspection||r.middle)?{...roles,reviewed:'All new inspections',full:'Both saw full agreement',partial:'Both saw only part'}:roles,'All selections')}</select><span class="sub">${ss.length} selections</span></div><div class="grid" id="matches"></div><div id="queue"></div>`;
  let angle=0;
  let suggestionsHere=suggestions[id]||[];
  if(suggestionsHere.length){
    $('queue').innerHTML='<h2>Unverified comparisons</h2><p>Unassigned map windows retrieved by shape. Each links to its source and the particular example that suggested it. '+href('ledger/report.md','Method')+'</p><div id="more" class="grid"></div><button id="extend"></button>';
    let shown=0;
    const extend=()=>{
      const rows=suggestionsHere.slice(shown,shown+12);
      $('more').insertAdjacentHTML('beforeend',rows.map(([n,k,j])=>`<div class="card"><a href="${page(n)}/${k}">${picture(pages[n-1],getBox(n,k),'small')}${h(name(n))} · ${k}</a><p>${href(key(id,j),'Compare selection '+(j+1))}</p></div>`).join(''));
      shown+=rows.length;$('extend').hidden=shown===suggestionsHere.length;
      $('extend').textContent='Show more · '+(suggestionsHere.length-shown)+' left';
    };
    $('extend').onclick=extend;extend();
  }
  const paint=()=>{$('detail').innerHTML=picture(p,s,'crop',angle)+picture(p,s,'context',angle+s.turn)};
  for(const [id,d] of [['rotate',90],['fine',15],['back',-15]])$(id).onclick=()=>{angle=(angle+d+360)%360;paint()};
  paint();
  $('out').onchange=()=> $('focus').classList.toggle('off',!$('out').checked);
  const render=()=>{
    const k=$('roles').value;
    $('matches').innerHTML=ss.map((r,j)=>{
      const show=!k||k===r.role||((r.inspection||r.middle)&&(k==='reviewed'||k==='full'&&r.visible.startsWith('Full visual')||k==='partial'&&r.visible.startsWith('Partial agreement')));
      return show?card(id,j):'';
    }).join('')||'No selections in this category.';
  };
  $('roles').onchange=render;render();
}
function tests(){
 const e='entries-run';
 const points=[[1,3,155,405],[4,7,405,664],[8,9,664,808],[10,12,808,997],[13,14,997,1130],[15,16,1130,1295]];
 const p=pages[188];
 root.innerHTML=`<div class="tag bar">Read a continuous passage · f106r</div><h1>Where does a new passage begin?</h1>
 <p class="lead">Follow the line to the right. When it stops early, look back to the left on the row below. On this page five internal breaks lead to a double crossing beside a large star.</p>
 <div class="row bar"><label><input id="bands" type="checkbox" checked> Show proposed starts and stops</label>${href(page(189),'Full page')}${href(key(e),'Individual rows')}${href('report.md','Research report')}</div>
 <div class="paper"><svg viewBox="90 92 2430 1245" aria-label="First sixteen rows of folio 106 recto"><image href="../08-concordance/${p.frame}" width="${p.w}" height="${p.h}"/><g id="guides"></g></svg>
 <div class="row bar" id="controls">${points.map(([a,b],i)=>`<button data-index="${i}">Rows ${a}–${b}${i===5?'+':''}</button>`).join('')}</div>
 <p id="read"></p><div class="sub">Green marks a possible opening. Rust marks the end of the last row before the next break. These are physical rows counted from the top. Row 16 is the limit of our sample.</div></div>
 <h2>What survived testing?</h2>
 <div class="two"><article class="paper"><h3>Two places for an angle</h3><p>When one gap alone faces an angle, choosing the one after a falling loop beat choosing the one after a rising return 80 to 4. In 181 other comparisons neither choice won.</p>${href('#light/311','Compare gaps')} · ${href('#light/504','An exception')} · ${href('outlines/light/report.md','Results')}</article>
 <article class="paper"><h3>A missing oval</h3><p>Look at the low curve after the tall strokes. The two central captions above the wheel have an extra oval. The closer fit to the pool is in the curved line beneath them.</p>${href('#pool','Compare the details')} · ${href('outlines/pool/report.md','Evidence')}</article></div>
 <div class="two"><article class="paper"><h3>The hidden upright</h3><p>On 28 of 33 clear projections the second shaft returned early. In the five misses a lower curve could mimic the arm.</p>${href('#return/82','Follow f104r')} · ${href('#return/79','Check an exception')}</article>
 <article class="paper"><h3>The next edge</h3><p>Using the facing edge raised correct guesses from 400 to 451 in 1,286 trials. On one row all five guesses failed.</p>${href('#map/152/G7.1','Inspect a prediction')} · ${href('#map/157/G43.1','See the failures')} · ${href('outlines/report.md','Results')}</article></div>
 <div class="two">${[
 ['loss-hidden-mask','Predict a covered shape','Two people saw only the flanks. Two others saw the concealed strips. An oval appeared in 33 of 35 clear cases with a drop, and 26 of 53 without it.','loss/hidden/report.md'],
 ['doubles-two-bends','Repeating a long outline','Look at 77r and 84r. One low bend becomes two, then the two-bend form repeats. The high cap changes too.','doubles/report.md'],
 ['continuity-a-A01','The damaged interval','The oval fits the space on f115v. Compare an open cup on f108r before accepting a complete oval.','loss/report.md'],
 ['transfer-T01','Can we turn a label?','The combined rule recovered 55 of 62 earlier views. It declined 67 more and lost to keeping the view on f99v.','transfer/report.md'],
 ['trials-early-bridge','Is the whole group alike?','Of 52 distinct pairs with a shared preference, 51 favoured the image search. Only 35 choices looked complete to both readers.','trials/report.md'],
 ['meaning-ME01','Figures on two pages','Two similar captions on f73v did not recur in the selected f75v pool passages. Their shorter ending also appears in running lines.','meaning/report.md'],
 ['entries-edge','Top of the block','Two readers agreed on the first three left edges on 13 primary scans. Tall forms occurred on 12 first rows, 2 second rows and 7 third rows. Three scans were unresolved.','test/scores.csv'],
 ['entries-restart','Inside a column','Across seven additional scans a tall form appeared after 19 of 24 early endings and 18 of 66 other endings. One target was unclear. Some stars have low writing beside them.','restart/check/counts.tsv'],
 ['entries-curl','The next row','Several double bars here are followed one row below by a falling curl. That sequence failed to generalize across the other starred pages.','restart/hook/summary.tsv'],
 ['entries-swap','Restoring missing groups','When offered two real fragments for two holes, matching both neighbours by shape solved 136 of 256 trials. Width alone scored 144½ with ties split.','test/pairs-summary.tsv'],
 ['challenge-CH1','A direction for comparing labels','With the wheel exterior up, 41 agreed figure labels had paired shafts only on the left, one only on the right, and 14 had neither. Readers abstained or differed on 24 more.','challenge/report.md'],
 ['anchors-AN02','Can we name the object?','A label near a red taper resembles writing farther down. The vessel is just as close. Part of the same ending also occurs elsewhere. Neither object supplies a secure name.','anchors/report.md']
 ].map(([k,t,s,u])=>`<div class="paper"><h3>${t}</h3><a href="${key(k)}"><img class="crop" loading="lazy" src="${sites[k][0].src}" alt="${t}"></a><p>${s}</p>${href(key(k),'Compare examples')} · ${href(u,'Evidence')}</div>`).join('')}</div>`;
 const draw=i=>{
   $('controls').querySelectorAll('button').forEach((b,j)=>b.classList.toggle('active',i===j));
   const first=points[i][0];
   const start=sites[e][first-1].b;
   const box=([x,y,a,b],c)=>`<rect x="${x}" y="${y}" width="${a-x}" height="${b-y}" stroke="${c}" vector-effect="non-scaling-stroke" stroke-width="2.2" fill="none"/>`;
   const ends=[[1140,320,1315,406],[1445,581,1625,670],[1410,720,1610,814],[1100,920,1300,1003],[1580,1032,1795,1126]];
   $('guides').innerHTML=box(start,'#005749')+(ends[i]?box(ends[i],'#b12d07'):'');
   $('read').innerHTML=[
    'A short crossing with little loops opens the first row. The third row reaches about halfway across the written width.',
    'A long double bar projects over the low writing. Notice the miniature star at row 7. A division there is possible, although the row above runs long.',
    'A wide return, then a different low sequence. The row below opens with a small descending curl and ends early again.',
    'The two horizontal strokes are shorter here. Row 12 also has tall strokes after a small oval, without a comparable two-level opening.',
    'The tail above comes very close to the right tip of the bar. The next row begins low and falls short at the right.',
    'The raised end looks dark and filled. The next line begins with an open hook. Continue below the sample before assigning an ending.'
   ][i]+' '+href(key(e,first-1),'Examine this start →');
 };
 $('controls').onclick=ev=>{if(ev.target.dataset.index!==undefined)draw(+ev.target.dataset.index)};
 $('bands').onchange=()=> $('guides').style.visibility=$('bands').checked?'visible':'hidden';
 draw(1);
}
function map(n,id,entryId,pos){
 const p=pages[n-1],review=reviews[n],rs=maps[n],imposed=id==='site'?sites[entryId]?.[pos]:null;
 const prior=archived[n]?.[id];
 const extra=prior|| (imposed?{...imposed,id:entryId,site:true}:null);
 const all=extra?[...rs,extra]:rs;
 const kind=r=>cutCorrections[cutByBox.get(n+'/'+r.id)?.id]?.status==='exclude'?'Excluded from writing':r===prior?'Retired window':r.site?'Entry selection':r.replaces?'New reading':r.zone?'Automatic suggestion':'Earlier visual reading';
 const issues={cut:'Check cut',art:'Possible drawing','?':'Unclear ink'};
 const outline=(r,i)=>{
   const issue=issues[turnLookup.get(n+'/'+r.id)?.condition]||profileIssue(outlineByBox.get(n+'/'+r.id));
   const [x,y,a,b]=r.b;
   const [tag,attrs]=r.points?.length?['polygon',`points="${r.points.join(' ')}"`]:['rect',`x="${x}" y="${y}" width="${a-x}" height="${b-y}"`];
   return `<${tag} data-i="${i}" class="box ${issue?'flagged':''} ${r.zone?r.weak?'weak':'':r.replaces?'rev':'hand'}" ${attrs}><title>${h(r.id)} · ${kind(r)}${issue?' · '+issue:''}</title></${tag}>`;
 };
 root.innerHTML=`<div class="row bar">${href('#scans','← Page maps')}${href('#inventory/'+n,'Inspect coverage')}${href('#pairs/'+n+'/0','Compare across pages')}${rs.some(r=>outlineByBox.has(n+'/'+r.id))?href('#profiles/------/'+n+'/0','Find by stroke'):''}<h2>${h(name(n))}</h2><span class="spacer"></span>${n>1?href(page(n-1),'← Previous'):''}${n<213?href(page(n+1),'Next scan →'):''}</div>
 <div class="row bar"><select id="zoom" aria-label="Size"><option value="">Fit page</option><option value="wide">Fill width</option><option value="zoom">Enlarge</option></select>
 <label><input id="show" type="checkbox" checked> Boxes · ${rs.length}</label>
 <span class="sub"><b style="color:#174cbe">Blue · ${review.added} new</b> &nbsp; <b style="color:#6040a5">Purple · earlier visual reading</b> &nbsp; Green · automatic &nbsp; Brown · uncertain automatic ${gapsRead.some(v=>n===v[0]&&v[7]==='YY')?' · Gold · inspect ink between boxes':''} ${rs.some(r=>issues[turnLookup.get(n+'/'+r.id)?.condition]||profileIssue(outlineByBox.get(n+'/'+r.id)))?'<b style="color:#8e2357"> · Pink dashes · check ink or cut</b>':''}</span>${n===3?href(old(3)+'/2','Separate reading of scan 3'):''}</div>
 <div class="split"><div class="sheet" id="sheet" style="--fit:${78*p.w/p.h}vh;--mobile:${54*p.w/p.h}vh;--zoom:${Math.max(1450,p.w*.78)}px"><svg viewBox="0 0 ${p.w} ${p.h}"><image href="${h('../08-concordance/'+p.frame)}" width="${p.w}" height="${p.h}"/><g id="boxes">${all.map(outline).join('')}${gapSquares(n)}<g id="cutOverlay" pointer-events="none"></g></g></svg></div>
 <div class="paper"><div class="row" ${all.length?'':'hidden'}><button id="prev" aria-label="Previous box">←</button><select id="pick" aria-label="Box">${all.map((r,i)=>`<option value="${i}">${h(r.id)} · ${i+1}/${all.length}</option>`).join('')}</select><button id="next" aria-label="Next box">→</button></div><div id="info"></div>
 <h3>Page review</h3>${rs.some(r=>cutByBox.has(n+'/'+r.id))?href('#cuts/'+n+'/all/0','All wider views on this page'):''} ${review.extra?href(review.extra+'/report.md','Further inspection') : ''}<p>${h(review.checked)}</p><p class="sub">${h(review.outstanding)}</p>${href(review.folder+'/report.md','Review notes')} · ${href(review.folder+'/edits.tsv','Edits')}<p>${source(p)}</p></div></div>
 <h2>Dictionary selections on this scan</h2><div class="grid">${index[n-1].map(s=>card(s.id,s.i)).join('')||'None assigned yet.'}</div>`;
 let current;
 function center(){
   if($('zoom').value&&current){
      const win=$('sheet'),v=win.getBoundingClientRect(),b=current.getBoundingClientRect();
      win.scrollLeft+=b.left-v.left+(b.width-v.width)/2;win.scrollTop+=b.top-v.top+(b.height-v.height)/2;
   }
 }
 function show(i,move=true){
   const r=all[i];if(!r)return;
   $('pick').value=i;$('prev').disabled=!i;$('next').disabled=i===all.length-1;
   current?.classList.remove('selected');current=$('boxes').children[i];current.classList.add('selected');
   if(move)center();
   const [x,y,a,b]=r.b;
   $('cutOverlay').innerHTML=cutOverlay(n,r.id);
   const related=index[n-1].filter(s=>{
      const [l,t,u,v]=s.b;
      return Math.max(0,Math.min(u,a)-Math.max(l,x))*Math.max(0,Math.min(v,b)-Math.max(t,y))>.2*Math.min((a-x)*(b-y),(u-l)*(v-t));
   });
   const look=r.site||prior===r||cutCorrections[cutByBox.get(n+'/'+r.id)?.id]?.status==='exclude'?[]:near(n,r.id);
   $('info').innerHTML=`<div class="row bar"><span class="tag">${kind(r)} · ${h(r.id)}</span><button id="rotate">Turn 90°</button><button id="fine">+15°</button><button id="back">−15°</button></div>
   <div id="detail"></div>
   ${cutNote(n,r.id)}${shaftLink(n,r.id)}${echoNote(n,r.id)}${interiorNote(n,r.id)}${boxNotes(n,r,i)}${!r.site?gapCaption(n,r)+lightLinks(n,r.id)+profilePrediction(n,r.id):''}
   ${r.site?'':profileNotes(outlineByBox.get(n+'/'+r.id))}
   <p>${h(r.visible||'Check the extent of the ink against the surrounding lines. This division was suggested by spacing.')}</p>
   <p class="sub">${h(r.note||r.caution||'')} · ${r.b.join(', ')}</p>
   ${r.zone?href(old(n)+'/'+r.zone+'/'+r.guide,'Inspect local guide and gaps'):''}
   ${r.replaces?`<p class="sub">${r.replaces.length?'Previous cuts · '+r.replaces.map(m=>href(r.id.startsWith('S')?page(n)+'/'+m:old(n)+'/1/'+m,m)).join(' '):'Added in this review'} · ${href(r.source,'Record')}</p>`:''}
   ${r.site?href(key(entryId,pos),'← Return to entry'):''}
   ${related.length?`<h3>Overlapping selections</h3>${related.map(s=>href(key(s.id,s.i),entries[s.id].title+' · '+roles[s.role])).join('<br>')}`:''}
   ${look.length?`<h3>Look elsewhere</h3><p class="sub">Unverified image matches. A close crop can hide a difference. ${href('retrieval/notes.md','Method')}</p>
    <div class="grid mini">${look.map(([m,j])=>{
      const match=maps[m].find(b=>b.id===j);
      return `<a class="card" href="${page(m)}/${j}">${picture(pages[m-1],match,'small')}${h(fol(m))} · ${j}</a>`;
    }).join('')}</div>`:''}`;
   let angle=0;
   const paint=()=>$('detail').innerHTML=picture(p,r,'crop',angle)+(r.zone?picture(p,r,'line',angle):'')+picture(p,r,'context',angle);
   paint();for(const [id,d] of [['rotate',90],['fine',15],['back',-15]])$(id).onclick=()=>{angle=(angle+d+360)%360;paint()};
   if(!r.site)history.replaceState(null,'',page(n)+'/'+r.id);
 }
 $('zoom').onchange=()=>{$('sheet').className='sheet '+$('zoom').value;center()};
 $('show').onchange=()=>root.classList.toggle('off',!$('show').checked);
 $('boxes').onclick=e=>{if(e.target.dataset.i!==undefined)show(+e.target.dataset.i,false)};
 $('pick').onchange=()=>show(+$('pick').value);
 $('prev').onclick=()=>show(+$('pick').value-1);$('next').onclick=()=>show(+$('pick').value+1);
 if(all.length)show(extra?rs.length:Math.max(0,rs.findIndex(r=>r.id===id)),false);
 else $('info').innerHTML='<p>No writing groups marked on this surface.</p>';
}
function route(){
 const [tab,k,i,t,j]=location.hash.slice(1).split('/');
 root.classList.remove('off');
 if(tab==='map'&&maps[k])map(+k,i,t,+j);
 else if(tab==='entry'&&sites[k]?.[+i||0])entry(k,+i||0);
 else if(tab==='inventory'&&maps[k])inventory(+k,i||'all');
 else if(tab==='pairs')pairs(+k||0,+i||0);
 else if(tab==='patterns')patternShelf(k||'all',+i||0,+t||0);
 else if(tab==='related'&&patternIndex.has(k))patternShelf('all',0,+i||0,patternIndex.get(k));
 else if(tab==='repetition'&&repeats[+k-53])repetitionView(+k);
 else if(tab==='poolRows'&&poolRows[+k-32])wheelCompare(+k);
 else if(tab==='compareInk'&&interiorTrials[+k-1])compareInk(interiorTrials[+k-1]);
 else if(tab==='middles')interiorBrowse(k,+i||0,+t||0,j||'all');
 else if(tab==='middle'&&interiors[+k-1])interiorRead(interiors[+k-1]);
 else if(tab==='echoes')echoBrowser(k,+i||0,t||'repeat',Math.max(0,+j||0));
 else if(tab==='echo'&&echoes[+k-1])echoRead(echoes[+k-1],Math.max(0,+i||0));
 else if(tab==='echoTest'&&echoTests[+k-1])echoTrial(echoTests[+k-1]);
 else if(tab==='chain')fiveRuns();
 else if(tab==='shafts'&&shaftCases[+k-1])shafts(shaftCases[+k-1]);
 else if(tab==='cuts')cutBrowse(+k||0,i||'all',+t||0);
 else if(tab==='recut'&&recuts[+k-1])cutDetails(recuts[+k-1]);
 else if(tab==='pool')comparePool();
 else if(tab==='angles')tryAngles();
 else if(tab==='light'&&lightGaps[+k-1])lightReading(+k);
 else if(tab==='return'&&splitViews[+k-1])splitReading(+k);
 else if(tab==='profiles')outlineSearch(k,+i||0,+t||0);
 else if(tab==='bends')fourStarts();
 else if(tab==='turned'&&turned[+k-1])turnStudy(+k,i||'all');
 else if(tab==='walk')walk();
 else if(tab==='match'&&trials[+k-1])comparison(+k);
 else if(tab==='tests')tests();
 else home(tab==='scans');
 window.scrollTo(0,0);
}
window.addEventListener('hashchange',route);
route();
function getBox(n,k){return maps[n].find(b=>b.id===k)||archived[n]?.[k]}
function boxNotes(n,r,i){
 if(r.site)return '';
 if(archived[n]?.[r.id]){
   const next=maps[n].filter(b=>b.id.startsWith('S')&&b.replaces.includes(r.id));
   return '<p class="note">Retired after reinspection. '+(next.map(b=>href(page(n)+'/'+b.id,'See '+b.id)).join(' · ')||'Excluded without replacement.')+' '+href('revisions/edits.tsv','Record')+'</p>';
 }
 const reading=turnLookup.get(n+'/'+r.id),partners=turnBack.get(n+'/'+r.id)||[];
 const [state,,,warn,mutual]=ledger[n][i],lead=leads.get(n+'/'+r.id);
 const z=pages[n-1].regions.find(z=>z.id===r.zone);
 const row=r.line?maps[n].filter(t=>t.line===r.line&&t.zone===r.zone&&t.guide===r.guide):[];
 const at=row.indexOf(r);
 const orient=z?z.kind==='box'?z.turn==null?'Turn unresolved':z.turn+'° counterclockwise':z.kind+' · locally straightened':(r.turn||0)+'° clockwise';
 return `<div class="sub">${h(orient)} ${r.line?' · '+r.line:''} · ${({close:'Close overlap',part:'Partial overlap',open:'Unassigned'})[state]}
 ${warn?'<b> · possible duplicate view</b>':''}</div>
 ${reading?`<p class="note">${href('#turned/'+reading.id,'Visual check · '+reading.condition)} · ${h(reading.visible)} ${reading.warning?'Exposure warning. Exclude from counts.':''}</p>`:''}
 ${partners.length?`<p>Compared with turned ink · ${partners.map(t=>href('#turned/'+t.id,t.scan+' '+t.box+(t.warning?' (exposure warning)':''))).join(' / ')}</p>`:''}
 ${row.length>1?`<p>Same guide · ${row.slice(Math.max(0,at-4),at+5).map(b=>b===r?'<strong>'+b.id+'</strong>':href(page(n)+'/'+b.id,b.id)).join(' ')}<br><small>Surviving windows only. Missing numbers can indicate redrawn or removed ink.</small></p>`:''}
 ${lead?'<p>'+href(lead,'Unverified dictionary suggestion')+'</p>':''}
 ${mutual.length?'<p>Mutual image suggestions · '+mutual.map(([m,k])=>href(page(m)+'/'+k,m+' '+k)).join(' / ')+'</p>':''}`;
}
function inventory(n,k){
 const labels={middle:'Low strokes',recut:'Wider view',all:'All windows',open:'Unassigned',part:'Partial overlap',close:'Close overlap',manual:'Reader drawn',auto:'Automatic',weak:'Weak automatic',warn:'Exposure warning',mutual:'Mutual suggestions',lead:'Suggested entry',read:'Turned ink reviewed',issue:'Check ink or cut',profiles:'Stroke review',conflict:'Different readings'};
 const rows=maps[n].map((r,i)=>{
   const [state,,,warn,other]=ledger[n][i],reading=turnLookup.get(n+'/'+r.id),profile=outlineByBox.get(n+'/'+r.id);
   return {r,state,tags:['all',state,interiorByBox.has(n+'/'+r.id)?'middle':'',cutByBox.has(n+'/'+r.id)?'recut':'',reading?'read':'',profile?'profiles':'',profile?.[7]&&profile[5]!==profile[7]?'conflict':'',profileIssue(profile)||reading&&reading.condition!=='ok'?'issue':'',r.zone?'auto':'manual',r.weak?'weak':'',warn?'warn':'',other.length?'mutual':'',leads.has(n+'/'+r.id)?'lead':'']};
 });
 const target=m=>'#inventory/'+m+'/'+k;
 const list=rows.filter(t=>t.tags.includes(k));
 root.innerHTML=`<div class="row bar">${href(page(n),'Full map')} ${n>1?href(target(n-1),'← Previous'):''}<select aria-label="Scan" id="surface">${pages.map(p=>`<option value="${p.n}" ${n===p.n?'selected':''}>${h(name(p.n))}</option>`).join('')}</select> ${n<213?href(target(n+1),'Next →'):''}</div>
 <h1>Which windows have a comparison?</h1><p>Overlap locates a dictionary selection, including counterexamples. A reader can draw a window and leave it unassigned.</p>
 <div class="row bar">${Object.entries(labels).map(([v,t])=>href('#inventory/'+n+'/'+v,t+' · '+rows.filter(z=>z.tags.includes(v)).length,v===k?'btn active':'btn')).join('')}</div>
 <p class="note">${h(reviews[n].outstanding)} ${href('ledger/report.md','How to interpret this list')}</p>
 <div class="grid mini" id="windows"></div><button id="extend">Show more</button>`;
 $('surface').onchange=()=>location.hash=target($('surface').value);
 let shown=0;
 const draw=()=>{
   const batch=list.slice(shown,shown+36);
   $('windows').insertAdjacentHTML('beforeend',batch.map(({r,state})=>`<a class="card" href="${page(n)}/${r.id}">${r.id} · ${r.zone?r.weak?'Weak':'Auto':'Reader'}${picture(pages[n-1],r,'small')}${labels[state]}</a>`).join(''));
   shown+=batch.length;$('extend').hidden=shown===list.length;
   if(!shown)$('windows').textContent='No windows in this set.';
 };
 $('extend').onclick=draw;draw();
}
function comparison(i){
 const t=trials[i-1];
 const panel=(name,n,k)=>{
   const p=pages[n-1],r=getBox(n,k);
   return `<div class="paper"><h3>${name} · ${href(page(n)+'/'+k,fol(n)+' '+k)}</h3>${picture(p,r,'crop')}<div class="surround">${picture(p,r,'context')}</div></div>`;
 };
 root.innerHTML=`<div class="row bar">${i>1?href('#match/'+(i-1),'← Previous'):''}<select aria-label="Trial" id="trial">${trials.map(r=>`<option value="${r.id}" ${+r.id===i?'selected':''}>Trial ${r.id} of ${trials.length}</option>`).join('')}</select>${i<trials.length?href('#match/'+(i+1),'Next →'):''} ${href('trials/report.md','Methods and scores')}</div>
 <h1>Which sequence is closer?</h1><p>Compare the reference crop with A and B. Then inspect the adjacent rows. A mark that looks detached can continue from above.</p>
 <label><input id="expand" type="checkbox"> Show surroundings</label>
 <div id="trio" class="bar">${panel('Reference',+t.scan,t.query)}<div class="two bar">${panel('A',+t.a_scan,t.a)}${panel('B',+t.b_scan,t.b)}</div></div>
 <details class="note"><summary>Show the two readings and prediction</summary><p>Image ranking chose ${t.rank}. Width chose ${t.width==='T'?'a tie':t.width}. ${+t.repeat?'This reverses a previously shown pair.':''}</p>
 <p><b>Reader 1 · ${t.first}</b> ${h(t.one)}</p><p><b>Reader 2 · ${t.second}</b> ${h(t.two)}</p><p>${href(i<29?'trials/early/report.md':'trials/late/report.md','What changed in context')} · T means tie.</p></details>`;
 $('trial').onchange=()=>location.hash='#match/'+$('trial').value;
 $('expand').onchange=()=>$('trio').classList.toggle('expanded',$('expand').checked);
}
function walk(){
 const p=pages[203];
 const steps=[
 ['1–2','A margin pattern','Beside the red star, two tall shafts stand over low curves. A pinched double bend, an oval and a raised hook follow. Look across the second row to its far right. A long drop and a pair enclose a small round. Keep that interval in mind.','continuity-b-B1',0],
 ['3–5','Two versions side by side','Three long drops stand among paired shafts. The first two stretches share low bends, a pinch and a fall. The top marks differ. A third stretch has a simpler finish. The fifth row stops short.','continuity-b-B2',0],
 ['6–7','A broad return','Follow the two horizontal sweeps down the shaft beside the pale star. They reach the lower row. The next line starts with a low hanging loop. This is one possible break, even if the sweeping form is decoration.','continuity-a-A03',0],
 ['8–10','A second red star','The pair at left returns. Inside the stretch are two small ovals and two high bends. The outer resemblance to row 1 hides different low ink. Row 10 again leaves a long blank at right.','continuity-b-B1',2],
 ['11','A hole among repeats','The far left resembles row 1 more closely than row 8 does. Follow the line across. At the right a long drop and two tall strokes flank a loss. The interval spans about 49 pixels. A low oval is plausible. The surviving curve alone cannot close it.','continuity-a-A01',1],
 ['12','A shorter version','A looped slant sits beside low cups, a pinched bend and a hanging tail. Close by, tall strokes intervene between slant and cups. The next broad sweeps belong lower down. The comparison leaves open which side owns the slant.','continuity-b-B4',1]
 ];
 root.innerHTML=`<div class="row bar"><span class="tag">Scan 204 · f115v</span>${href(page(204),'Open page map')}${href('#tests','Compare f106r')}${href('loss/report.md','Restoration tests')}</div>
 <h1>What fits between the surviving strokes?</h1>
 <p class="lead">Follow twelve physical rows. The numbers locate ink from the top. They leave the reading direction open.</p>
 <div id="steps" class="row bar">${steps.map(([a],i)=>`<button data-step="${i}">Rows ${a}</button>`).join('')}<label><input id="outline" type="checkbox" checked> Mark detail</label></div>
 <div class="sheet wide passage"><svg viewBox="250 130 2360 915"><image width="${p.w}" height="${p.h}" href="../08-concordance/${p.frame}"/><rect id="spot" class="outline" stroke="#a6250f" fill="none" stroke-width="3"/></svg></div>
 <div id="stage" class="two bar"></div>
 <h2>Check the proposed restoration</h2>
 <div class="grid">${[0,1,2,3].map(i=>card('continuity-a-A01',i)).join('')}</div>
 <p class="note">${href(key('loss-drop'),'48 other intervals')} · ${href('continuity/material/report.md','Both faces of the hole')} · ${href('continuity/a/notes.md','Reader A')} · ${href('continuity/b/raw-notes.md','Reader B')}</p>${source(p)}`;
 const draw=i=>{
   const [,title,text,id,j]=steps[i],s=sites[id][j];
   const [x,y,a,b]=s.b;
   for(const [k,v] of Object.entries({x,y,width:a-x,height:b-y}))$('spot').setAttribute(k,v);
   $('stage').innerHTML=`<div><h2>${title}</h2><p>${text}</p>${href(key(id,j),'Compare the original strokes →')}</div><div class="paper">${picture(p,s,'context')}</div>`;
   $('steps').querySelectorAll('button').forEach((b,k)=>b.classList.toggle('active',i===k));
   $('spot').scrollIntoView({block:'nearest',inline:'center'});
 };
 $('steps').onclick=e=>{if(e.target.dataset.step!=null)draw(+e.target.dataset.step)};
 $('outline').onchange=()=>root.classList.toggle('off',!$('outline').checked);
 draw(4);
}
function pairs(n=0,start=0){
 const rs=[];
 for(const p of pages){
   ledger[p.n].forEach(([state,,,warn,others],i)=>{
     for(const [m,id,score] of others)if(m>p.n&&(!n||p.n===n||m===n))
       rs.push([score,p.n,m,maps[p.n][i],getBox(m,id)]);
   });
 }
 rs.sort((a,b)=>b[0]-a[0]);
 const box=(n,r)=>{
   const loc=leads.get(n+'/'+r.id);
   return `<div><a href="${page(n)}/${r.id}">${h(fol(n))} · ${r.id}${picture(pages[n-1],r,'crop')}${picture(pages[n-1],r,'context')}</a>
   ${loc?href(loc,'Suggested entry'):''}</div>`;
 };
 root.innerHTML=`<h1>Compare recurring shapes</h1>
 <p class="lead">Both windows rank each other among their closest three matches. Check the marks above and below before accepting a likeness.</p>
 <div class="row bar"><select id="scope" aria-label="Limit to scan"><option value="0">All scans</option>${pages.map(p=>`<option value="${p.n}" ${n===p.n?'selected':''}>${h(name(p.n))}</option>`).join('')}</select>
 <strong>${rs.length} unverified pairs</strong> ${href('ledger/report.md','Methods')} ${href('#match/1','Reader comparisons')}</div>
 <div id="pairlist">${rs.slice(start,start+8).map(([v,a,b,l,r],i)=>`<section class="paper bar"><small>Pair ${start+i+1} · image similarity ${(v/10000).toFixed(4)}</small><div class="two">${box(a,l)}${box(b,r)}</div></section>`).join('')}</div>
 <div class="row bar">${start?href('#pairs/'+n+'/'+Math.max(0,start-8),'← Previous pairs'):''}${start+8<rs.length?href('#pairs/'+n+'/'+(start+8),'Next pairs →'):''}</div>`;
 $('scope').onchange=()=>location.hash='#pairs/'+$('scope').value+'/0';
}
function turnStudy(i,filter){
 const t=turned[i-1];
 const groups={all:['All readings',()=>true],agreed:['Full and usable twice',r=>!r.warning&&!r.repeat&&r.score==='F'&&r.second==='F'&&r.condition==='ok'&&r.check==='ok'],partial:['Partial',r=>r.score==='P'],cuts:['Check the cut',r=>r.condition==='cut'],drawing:['Possible drawing',r=>r.condition==='art'],doubt:['Unclear',r=>r.score==='?'],exposure:['Exposure warning',r=>r.warning]};
 const corrections={366:[1,'Both wider readings link this arc to the adjacent pair on row 2. Compare the pale break at the foot and the shorter tail.'],367:[2,'The longer interval has several more low turns.'],368:[0,'The wider arc shows a bridge over two low feet, with a possible extra bend. Keep that detail separate.'],369:[3,'Two upper links follow the high pair, against two open bends on rows 8 and 9 of f116r.'],446:[8,'Shares the f13v comparison with 515.'],515:[9,'Shares the f13v comparison with 446.']};
 const note=corrections[i];
 const rs=turned.filter((groups[filter]||groups.all)[1]),at=rs.indexOf(t);
 const target=(id,k=filter)=>'#turned/'+id+'/'+k;
 const panel=(n,k)=>{
   const p=pages[n-1],r=getBox(n,k);
   return `<div class="paper"><h2>${href(page(n)+'/'+k,name(n)+' · '+k)}</h2>
   ${picture(p,r,'crop')}${picture(p,r,'line')}${picture(p,r,'context')}
   <p class="sub">Source pixels · ${r.b.join(', ')}</p>${source(p)}</div>`;
 };
 root.innerHTML=`<h1>Read the turned ink</h1>
 <p class="lead">Compare the local view with the original rows. Some apparent repeats are pieces of a border or a single oval.</p>
 <div class="row bar"><select id="subset" aria-label="Review status">${Object.entries(groups).map(([k,[v,fn]])=>`<option value="${k}" ${k===filter?'selected':''}>${v} · ${turned.filter(fn).length}</option>`).join('')}</select>
 <select id="which" aria-label="Comparison">${rs.map(r=>`<option value="${r.id}" ${+r.id===i?'selected':''}>${r.id} · ${fol(+r.scan)} ${r.box}</option>`).join('')}</select>
 ${at>0?href(target(rs[at-1].id),'← Previous'):''}${at+1<rs.length?href(target(rs[at+1].id),'Next →'):''}
 ${href('turns/report.md','Study notes')} ${href(key('turns-arc'),'Follow a ring into a row')}</div>
 <div class="two">${panel(+t.scan,t.box)}${panel(+t.comparison,t.other)}</div>
 <div class="note"><b>${t.view==='ring'?'Straightened ring':t.turn+'° clockwise'} · ${t.condition}</b>
 ${t.warning?' · Possible repeated exposure. Excluded.':''}${t.repeat?' · Same pair as '+href(target(t.repeat,'all'),t.repeat):''}
 ${note?`<p>${href(key('turns-arc',note[0]),'Wider reading')} · ${note[1]}</p>`:''}
 <p>First reading · ${t.score} · ${h(t.visible)}</p>${t.second?`<p>Second reading · ${t.second} · ${t.check} · ${h(t.detail)}</p>`:''}
 <small>F full visible sequence · P partial · N different · ? unclear. These are comparisons of selected windows, including possible cuts. ${href('turns/s'+Math.ceil(i/10)+'.jpg','Inspection sheet')}</small></div>`;
 $('subset').onchange=()=>{const k=$('subset').value;location.hash=target(turned.find(groups[k][1]).id,k)};
 $('which').onchange=()=>location.hash=target($('which').value);
}

'use strict';
const $=id=>document.getElementById(id);
const main=$('main'), guideData={}, {forms,records,tiles}=book;
const all=pages.flatMap(p=>records[p.n].map(r=>Object.assign(r,{n:p.n})));
const ids=new Map(all.map(r=>[r.id,r]));
const fresh=all.filter(r=>r.phase==='fresh'||r.phase==='directed'||r.phase==='followup');
const esc=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const label=p=>p.label.startsWith('[')?p.label:'f'+p.label;
const link=r=>'#'+r.n+'/'+r.id;
const href=(url,s,cl='')=>`<a class="${cl}" href="${esc(url)}">${esc(s)}</a>`;
const img=(src,alt='',cl='')=>`<img class="${cl}" src="${esc(src)}" loading="lazy" alt="${esc(alt)}">`;
const families=new Map(),edges=new Map(Object.keys(forms).map(k=>[k,[]]));
for(const r of fresh){
  if(r.family!=='surface'&&r.phase!=='followup'){
    const k=r.id[0]+' '+r.family;
    if(!families.has(k))families.set(k,[]);
    r.group=families.get(k);
    r.group.push(r);
  }
  for(const [key] of r.links)if(key!=='-')edges.get(key).push(r);
}
const trails=[
 ['Six similar starts in one line','check1 check2 check3 core-10.1 j48 j49 j50 j229 j51 j52',
 'Start on f108v. In the first photograph look just before the six hanging tails. A small stacked loop appears three times, then the low curves lead straight to the tail three times. Two lines below, both versions are mixed. Compare f107v and f77v, then inspect the six individual selections from f108v in order. The high tips also change. This gives a way to recognise the shorter endings without assuming each stretch is a word.'],
 ['Two sets of slants in a row','c195 c197 check4 c198 c199 b31 d89 j131',
 'On f32v the pair comes between taller groups. On f35v it starts at the left edge. Look directly below it. A single stack and slants there lead straight into a point and tall strokes. On f37r and f37v the pair reaches a plant. Compare the number of short bends before each upturn. The four pairs came from a directed search. The last three selections are shorter comparisons by other readers.'],
 ['What lies under the double bar?','g88 g89 g85 g83 j32 j36 h1',
 'On f79r two consecutive starts near the green pool have a ring and crossing below a long double bar. The upper one has a second ring and crossing before the tall strokes. Look higher up beside a figure and there is a low stroke with a raised hook instead. On f108r compare the hollow star with the red one farther down. The double bar persists while the low writing changes. Look also at the foldout.'],
 ['A tall cross after a pointed drop','a36 c70 d67 g113',
 'On f3r and f31v look for the drop, a small oval and a narrow high cross with a returning loop. An angular enclosure and crossing follow on f3r. On f31v a gap leads into several low curves. At the left edges of f43v and f80v the tall cross stands without the same lead. The f80v staff is unusually long. Keep these differences visible.'],
 ['Two crossings and what comes next','b222 b223 b252 b251 b248',
 'On f15v look for the linked low curves, small ring and crossing twice in a row. A stack and slants follow. Two lines higher a third low stretch changes the ending. The longer arrangement appears again at the foot of the block on f21r, partly against a blue stain. Compare the three adjacent runs above it and the altered finish on f20v.'],
 ['Across the turned rims','f94 f131 f228 f229 f230 f231',
 'Follow the little open curve and oval linking two tall pairs at the top of f70v. A similar link appears twice on the right of f71r, turned here to follow the local writing. The last tall pair is faint. In another passage on the sheet with f69v and f70r, compare three short stretches with a crossing and a fourth that changes.'],
 ['Similar labels by different roots','i63 i64 i40 i80 i88 i79',
 'The two short labels on f101v have a little round, two high strokes and an angular crossing. Compare the upper loops with f99v, then look for the ending in a paragraph on f102v. Another small label has a high curl in place of the crossing. These are possible parallels. The drawings do not identify a common name.'],
 ['What changes at the very end?','a43 a44 a45 c32 c33',
 'On f3v compare three neighbouring stretches. The second keeps the low curves before the round. The third goes straight from the tall stems to the round. Both end with a high curl. On f28v a low bar crosses the tall stems. The examples on opposite sides of the leaves end in a rising curl and a descending crossing. Keep the two finishes separate.'],
 ['Paired tails beside a branch','c177 c178 c179 g219 g220 core-10.1 core-10.2 core-10.4',
 'On f26r compare the pair to the right of a branch with the pairs farther down the page. The low curves differ. Follow the first two starts on f77v and f84r one group farther. A third start follows. On f43r the endings already differ within the first pair.']
];
const phase={followup:'Follow-up',reference:'First edition',fresh:'First pass',directed:'Directed search',context:'Earlier survey'};
const stamp=(r)=>r.links.map(([key,t])=>t==='new'?'Unassigned':t==='uncertain'||t==='unclear'?'Uncertain':t==='surface'?'Surface':t[0].toUpperCase()+t.slice(1)).join(' · ');
const title=r=>forms[r.family]?.name||r.family;
const locationCard=r=>`<a class="card" href="${link(r)}"><div class="label">${esc(label(pages[r.n-1]))} · ${r.id}</div>${img(r.src,r.visible)}<h3>${esc(title(r))}</h3><small>${phase[r.phase]} · ${esc(stamp(r))}</small></a>`;
const grid=(rs)=>`<div class="grid">${rs.map(locationCard).join('')}</div>`;
function header(tag,name,lead=''){
  document.title=name+' · MS 408';
  return `<header><div class="label">${esc(tag)}</div><h1>${esc(name)}</h1><p class="lead">${esc(lead)}</p></header>`;
}
function clues(){
  return `<div class="trails">${trails.map(([name,keys],i)=>`<a href="#trail/${i}">${img(ids.get(keys.split(' ')[0]).src)}${esc(name)} →</a>`).join('')}</div>`;
}
function tagMatches(q,p){
  if(/^f?\d+[rv]$/.test(q))return new RegExp('(^|\\D)'+q.replace(/^f/,'')).test(p.label);
  if(/^#?\d+$/.test(q))return +q.replace('#','')===p.n||q===p.yale;
  return null;
}
function matches(q,r){
  const page=pages[r.n-1];
  return q.every(w=>tagMatches(w,page)??[r.id,r.family,r.near,r.visible,r.note,title(r),...r.links.flat()].join(' ').toLowerCase().includes(w));
}
const scopeSelect=(opts)=>`<select id="type" aria-label="Filter results">${opts.map(([k,t])=>`<option value="${k}">${t}</option>`).join('')}</select>`;
const state={};
function search(key,placeholder,options,fn){
  main.insertAdjacentHTML('beforeend',`<div class="row"><input type="search" aria-label="Search" id="q" placeholder="${esc(placeholder)}">${scopeSelect(options)}<button id="clear">Clear</button></div><p class="meta" aria-live="polite" id="count"></p><div id="results"></div>`);
  const draw=()=>{
    state[key]=[$('q').value,$('type').value];
    const [arr,render,cl]=fn($('q').value.toLowerCase().trim().split(/\s+/),$('type').value);
    $('count').textContent=arr.length?arr.length+' results':'No results for this search. Try another form or clear the filters.';
    $('results').className='grid '+(cl||'');$('results').innerHTML=arr.map(render).join('');
  };
  if(state[key])[$('q').value,$('type').value]=state[key];
  $('clear').onclick=()=>{$('q').value='';$('type').selectedIndex=0;draw()};
  $('q').oninput=$('type').onchange=draw;draw();
}
function home(){
  main.innerHTML=header('Voynich manuscript · 213 Yale scans','Manuscript index','Open a scan to see the boxes on the photograph. Select one to inspect it beside the surrounding lines.')+
  `<p>Scan 3 has two independent readings. Elsewhere, readers checked draft maps and added or removed boxes. Automatic divisions can still miss a mark or join neighbouring groups. The 56 dictionary entries cover selected comparisons.</p><p><a class="button" href="#3">Scan 3 · Two readings</a> <a class="button" href="#4">Scan 4 · Around the plant</a> <a class="button" href="#121">Scan 121 · Rings</a> <a class="button" href="#194">Scan 194 · Dense lines</a></p>`+clues();
  search('pages','Folio, scan number or feature · try f4v, 158 or star',[['','All scans'],['turned','Turned or circular views'],['rings','Circular views'],['unknown','Unresolved areas'],['repeat','Repeated exposures']],(q,k)=>[
    pages.filter(p=>(!k||({turned:p.regions.some(z=>z.turn||z.kind!=='box'),rings:p.regions.some(z=>z.kind==='ring'),unknown:p.regions.some(z=>z.state!=='inspected'||z.turn===null),repeat:p.repeat.length})[k])&&
       q.every(w=>tagMatches(w,p)??([p.label,p.scope,p.limits,...(mapIndex[p.n]?.review||[])].join(' ').toLowerCase().includes(w)||records[p.n].some(r=>matches([w],r))))),
    p=>`<a class="card" href="#${p.n}"><div class="label">Scan ${p.n}</div>${img(p.map,label(p))}<h3>${esc(label(p))}</h3><small>${p.n===3?'Two line-by-line maps':mapIndex[p.n].count?mapIndex[p.n].count+' boxes · '+mapIndex[p.n].marks.length+' reader additions':'No groups marked'}</small></a>`,'scans']);
}
const additions=pages.flatMap(p=>(mapIndex[p.n]?.marks||[]).map(r=>({...r,n:p.n,phase:'manual',family:'Reader addition',links:[],layer:'1'})));
const detailed=['1','2'].flatMap(layer=>leafData[layer].map(r=>({...r,n:3,phase:'map'+layer,layer,links:[],family:r.line})));
function searchCard(r){
  if(!r.layer)return locationCard(r);
  if(r.phase==='manual'){
    const p=pages[r.n-1];
    return `<a class="card" href="#${r.n}/1/${r.id}"><div class="label">${esc(label(p))} · Scan ${r.n} · ${r.id}</div><h3>${esc(r.visible)}</h3><small>${esc(r.note)}</small></a>`;
  }
  const [x,y,u,v]=r.b;
  return `<a class="card" href="#3/${r.layer}/${r.id}"><div class="label">f1r · Reading ${r.layer} · ${r.id}</div>
  <svg style="display:block;width:100%;height:100px;margin:12px auto" viewBox="${x} ${y} ${u-x} ${v-y}" aria-label="${esc(r.visible)}"><svg x="${x}" y="${y}" width="${u-x}" height="${v-y}" viewBox="${x} ${y} ${u-x} ${v-y}"><use href="#searchPhoto"/></svg></svg>
  <span>${esc(r.visible)}</span></a>`;
}
function directory(mode){
  if(mode==='forms'){
    main.innerHTML=header('First edition and subsequent comparisons','Dictionary by shape','Each photograph opens its earlier examples and the passages that readers compared with it. A comparison can involve just one part of a larger group.')+clues();
    search(mode,'Search shapes, descriptions, folios or entry IDs',[['','All types'],...[...new Set(Object.values(forms).map(a=>a.kind))].sort().map(k=>[k,k])],(q,k)=>[
      Object.keys(forms).filter(id=>(!k||forms[id].kind===k)&&q.every(w=>[id,forms[id].name,forms[id].info].join(' ').toLowerCase().includes(w)||[...edges.get(id),...all.filter(r=>r.family===id)].some(r=>matches([w],r)))),
      id=>`<a class="card" href="#form/${id}"><div class="label">${id} · ${forms[id].kind}</div>${img(forms[id].src)}<h3>${esc(forms[id].name)}</h3><small>${edges.get(id).length} later comparisons</small></a>`]);
  }else if(mode==='families'){
    main.innerHTML=header('Independent visual records','Reader groups','Each reader kept their own names. Open a group to see all its examples, including single sightings and possible differences. Similar names from different readers remain separate.');
    search(mode,'Try slants, beam, f79r or 123',[['','All groups'],['many','On several scans'],['single','Single record'],['new','Includes unassigned']],(q,k)=>[
      [...families.values()].filter(rs=>(!k||({many:new Set(rs.map(r=>r.n)).size>1,single:rs.length===1,new:rs.some(r=>r.links.some(t=>t[1]==='new'))})[k])&&rs.some(r=>matches(q,r))),
      rs=>`<a class="card" href="#group/${rs[0].id}"><div class="label">Reader ${rs[0].id[0]} · ${rs.length} records</div>${img(rs[0].src)}<h3>${esc(rs[0].family)}</h3><small>${new Set(rs.map(r=>r.n)).size} scans</small></a>`]);
  }else{
    main.innerHTML=header('Look up a location','Find a passage','Type a folio or scan number, a visible feature, or a record ID. A missing result means there is no matching description in this index.');
    main.insertAdjacentHTML('beforeend',`<svg width="0" height="0" style="position:absolute"><defs><image id="searchPhoto" width="2972" height="3766" href="${pages[2].frame}"/></defs></svg>`);
    search(mode,'Try f35v slants, cross ring, c197 or 143',[['','All records'],['manual','Reader additions'],['map1','Scan 3 · Reading 1'],['map2','Scan 3 · Reading 2'],['parallel','Visual parallels'],['contrast','Contrasts'],['uncertain','Uncertain'],['new','Unassigned'],['rotated','Locally turned'],...Object.entries(phase)],(q,k)=>[
      [...detailed,...additions,...all].filter(r=>(!k||r.phase===k||(k==='rotated'&&r.turn)||r.links.some(t=>t[1]===k||(k==='uncertain'&&t[1]==='unclear')))&&matches(q,r)),searchCard]);
  }
}
function form(k){
  const a=forms[k],rs=edges.get(k);
  main.innerHTML=header(k+' · '+a.kind,a.name,a.info)+href(a.link,'Read the first edition’s interpretation')+'<h2>Reference photographs</h2>'+grid(all.filter(r=>r.family===k))+
   `<h2>Later comparisons</h2><p>Readers compared visible parts of these passages with the reference. Open a record for the reason. Overlapping selections and repeated exposures can show the same ink.</p>`+
    (rs.length?['parallel','contrast','uncertain'].map(t=>{const group=rs.filter(r=>r.links.some(e=>e[0]===k&&e[1]===t));return group.length?`<h3>${t==='parallel'?'Similar features':t==='contrast'?'Differences':'Uncertain'} · ${group.length}</h3>`+grid(group):''}).join(''):'<p>No later comparison is attached to this entry.</p>');
}
function map(p,boxes,sel=''){
  return `<div class="map">${img(p.map,label(p))}${boxes.map(({id,b:[x,y,x1,y1]},i)=>{
    const style=`left:${100*x/p.w}%;top:${100*y/p.h}%;width:${100*(x1-x)/p.w}%;height:${100*(y1-y)/p.h}%`;
    return id?`<a aria-label="Open ${esc(id)}" href="#${p.n}/${id}" title="${esc(id)}" class="${id===sel?'on':''}" style="${style}"></a>`:`<span style="${style}"></span>`;
  }).join('')}</div>`;
}
function controls(){
  return `<div class="row tools"><label><input id="outlines" type="checkbox" checked> Outlines</label><button id="enlarge">Enlarge</button><button id="rotate">Turn 90°</button></div>`;
}
function attachment(p,b){
  const [x,y,u,v]=b;
  return href('../06-viewer/index.html#scan='+p.n+'&pick='+encodeURIComponent(JSON.stringify([[x,y],[u,y],[u,v],[x,v]])),'Explore original area');
}
function toolbar(p){
  return `<div class="row tools">${href('#'+p.n,label(p)+' · scan '+p.n+' · box map')}${p.n>1?href('#'+(p.n-1),'← Previous scan'):''}${p.n<213?href('#'+(p.n+1),'Next scan →'):''}${href('#pages','All scans')}</div>`;
}
function source(p){
  const links=k=>p[k].split(';').map(m=>href('../../line-context/'+m,m)).join(' · ');
  return `<details><summary>Sources, checks and limitations</summary><p>${esc(p.scope)} · ${esc(p.limits)}</p><p>${esc(p.method)}</p><p>${links('neutral')} · ${links('directed')} · ${links('report')}</p><p>Yale ${p.yale} · ${p.w} × ${p.h} pixels · ${href(p.file,'Local TIFF')} · ${href(p.url,'Yale TIFF')} · ${href(p.frame,'Full PNG')} · ${href('../06-viewer/index.html#scan='+p.n,'Earlier viewer')}</p><small style="overflow-wrap:anywhere">SHA-256 ${p.sha}</small></details>`;
}
function repeats(p){
  return p.repeat.length?`<details class="note"><summary>Repeated exposures on this sheet · check before counting</summary>${p.repeat.map(([a,b,t])=>`<p>${b?href('#'+p.n+'/'+a,a)+' ↔ '+href('#'+parseInt(b.slice(1,4))+'/'+b,b):a} · ${esc(t)}</p>`).join('')}</details>`:'';
}
function panel(p,tab){
  const rs=records[p.n], readings=rs.filter(r=>r.phase!=='context'), prior=rs.filter(r=>r.phase==='context');
  const sections=[['ink','Reading records',readings],['context','Earlier survey',prior],['regions','Turned views and areas',p.regions],['tiles','Walk the scan',tiles[p.n].map((b,i)=>({id:'tile'+(i+1),b}))]];
  const chosen=sections.find(s=>s[0]===tab)||sections[0],items=chosen[2];
  const cards=items.map((r,i)=>{
    if(chosen[0]==='regions')return `<a class="card" href="#${p.n}/${r.id}"><div class="label">${esc(r.id)} · ${esc(r.state)}</div>${img(r.view,r.id)}<h3>${turnLabel(r)}</h3><small>${r.lines} guides · ${r.runs} ink runs</small></a>`;
    if(chosen[0]==='tiles')return href('#'+p.n+'/'+r.id,`${i+1} · ${r.b.join(', ')}`,'card');
    return locationCard(r);
  }).join('');
  main.innerHTML=toolbar(p)+header('Scan '+p.n+' of 213',label(p),p.scope)+`<div class="row browse">${sections.map(([key,title,rs])=>href('#'+p.n+'/'+key,title+' · '+rs.length,chosen[0]===key?'on':'')).join('')}</div>
  <div class="split"><div><p>${esc(p.limits)}</p>${repeats(p)}${source(p)}
  <p>${href('#'+p.n+'/tile1','Start at the upper left and walk the entire scan →')}</p>
  <p class="meta">The boxes locate ${esc(chosen[1].toLowerCase())}. They can overlap. Use the list below to reach a covered box. Empty areas may still contain writing.</p>
  <label><input id="outlines" type="checkbox" checked> Outlines</label><h3>${esc(chosen[1])}</h3>
  <p>${chosen[0]==='regions'?'The earlier layout study preserved possible orientations, including unresolved turns. The ink runs are automatic navigation aids.':chosen[0]==='tiles'?'These overlapping windows cover the whole frame, including unmarked surface. Coordinates are in the original image.':chosen[0]==='context'?'These earlier visual comparisons sometimes cover a whole line. The photos stay in scan orientation.':'These are selections for comparison. Several boxes may refer to the same ink.'}</p>
  ${!items.length?'<p>No records in this layer. See the other layers above.</p>':''}</div>
  ${map(p,items)}</div><h2>${esc(chosen[1])}</h2><div class="grid">${cards}</div>`;
  switches();
}
function turnLabel(z){
  return z.kind==='spiral'?'Spiral alternative':(z.kind==='ring'?'Ring · ':'')+(z.turn===null?'Unresolved turn':z.turn?z.turn+'° counterclockwise':'Upright view');
}
function expand(p,b){
  const [x,y,u,v]=b,dx=Math.max(360,(u-x)*.24),dy=Math.max(175,(v-y)*.34);
  return [Math.max(0,Math.floor(x-dx)),Math.max(0,Math.floor(y-dy)),Math.min(p.w,Math.ceil(u+dx)),Math.min(p.h,Math.ceil(v+dy))];
}
let rotation=0,paint;
function scene(src,w,h,b,turn,marks=''){
  const [x,y,r,d]=b,tw=r-x,th=d-y,deg=(360+turn+rotation)%360,swap=deg%180!==0;
  const [W,H]=swap?[th,tw]:[tw,th];
  return `<div class="viewport" style="--natural:${W*1.6}px"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Selected passage with neighbouring ink"><g transform="translate(${W/2} ${H/2}) rotate(${deg}) translate(${-(x+r)/2} ${-(y+d)/2})"><image width="${w}" height="${h}" href="${esc(src)}"/><g class="trace" fill="none" stroke="#006a59" stroke-width="2">${marks}</g></g></svg></div>`;
}
function rect([x,y,r,d]){return `<rect x="${x}" y="${y}" width="${r-x}" height="${d-y}" vector-effect="non-scaling-stroke"/>`}
function switches(){
  main.classList.remove('hide');
  if($('outlines'))$('outlines').onchange=()=>main.classList.toggle('hide',!$('outlines').checked);
  if($('rotate'))$('rotate').onclick=()=>{rotation=(rotation+90)%360;paint()};
  if($('enlarge'))$('enlarge').onclick=()=>{
    const zoom=$('enlarge').textContent==='Enlarge';
    document.querySelectorAll('.viewport').forEach(v=>v.classList.toggle('zoom',zoom));
    $('enlarge').textContent=zoom?'Fit width':'Enlarge';
  };
}
function neighbours(p,b,id){
  const [x,y,u,v]=b;
  const hits=r=>r.id!==id&&r.family!=='surface'&&r.b[0]<u&&r.b[2]>x&&r.b[1]<v&&r.b[3]>y;
  const nearby=records[p.n].filter(hits),areas=p.regions.filter(hits);
  return `<h2>Other records in this area</h2><p class="meta">These boxes overlap the window in the original scan. Overlap alone cannot identify matching writing.</p>
  <div class="row">${areas.map(z=>href('#'+p.n+'/'+z.id,z.id+' · '+turnLabel(z))).join('')}</div><br>${nearby.length?grid(nearby):'<p>No other visual record overlaps the window.</p>'}`;
}
function view(p,r){
  const tile=!r.phase, b=r.b,around=tile?b:expand(p,b);
  const items=tile?tiles[p.n].map((b,i)=>({b,id:'tile'+(i+1)})):records[p.n].filter(x=>(x.phase==='context')===(r.phase==='context'));
  const i=items.findIndex(v=>v.id===r.id),url=j=>'#'+p.n+'/'+items[j].id;
  main.innerHTML=toolbar(p)+header(`${label(p)} · ${tile?'Full frame walk':phase[r.phase]} · ${r.id}`,tile?'Window '+(i+1)+' of '+items.length:title(r))+
   `<div class="row">${href('#'+p.n+'/'+(tile?'tiles':r.phase==='context'?'context':'ink'),'Back to page')}${!tile&&r.phase!=='context'&&r.family!=='surface'&&((p.n===3&&leafData.old.some(g=>g.id===r.id))||mapIndex[p.n]?.count)?href('#'+p.n+'/old/'+r.id,'Show on the box map'):''}${i>0?href(url(i-1),'← Previous'):''}${i<items.length-1?href(url(i+1),'Next →','button'):p.n<213&&tile?href('#'+(p.n+1)+'/tile1','Continue to next scan →','button'):''}</div>
    <div class="split stage"><div>${controls()}<div id="scene"></div>
    <p class="meta">Original box ${b.join(', ')} · ${r.turn? r.turn+'° clockwise':r.turn===null?'Local turn unspecified':'As scanned'} · ${attachment(p,b)}</p>
    ${!tile?`<div class="paper"><div class="label">${esc(stamp(r))}</div>${img(r.src,r.visible,'specimen')}<p>${esc(r.visible)}</p><p><strong>Nearby</strong> · ${esc(r.near)}</p><p><strong>Keep open</strong> · ${esc(r.note)}</p>
    ${r.group?href('#group/'+r.group[0].id,'All '+r.group.length+' records in this reader group')+' · ':''}${href(r.source,'Source record')}${r.review?' · '+href(r.review,'Comparison notes'):''}</div>`:''}
    ${!tile?r.links.map(([key,role,reason])=>`<div class="paper stage"><div class="label">${key==='-'?esc(stamp(r)):esc(role)+' · '+key}</div>${key!=='-'?`<a class="anchor" href="#form/${key}">${img(forms[key].src)}<strong>${esc(forms[key].name)} →</strong></a>`:''}<p>${esc(reason)}</p></div>`).join(''):''}
    ${r.phase==='context'?href('../../line-context/study/design.md','What do A and B mean?'):''}${source(p)}${repeats(p)}</div><div>${map(p,[{b}])}</div></div>${neighbours(p,around,r.id)}`;
  paint=()=>{$('scene').innerHTML=scene(p.frame,p.w,p.h,around,r.turn||0,tile?'':rect(b));$('enlarge').textContent='Enlarge'};
  paint();switches();
}
function guides(p,z,l,v){
  if(!guideData[p.n]){
    main.textContent='Opening local guide records…';
    const s=document.createElement('script'),hash=location.hash;
    s.src='guides/'+p.n+'.js';
    s.onload=()=>{if(hash===location.hash)route()};
    s.onerror=()=>{if(hash===location.hash)main.textContent='Guide file unavailable. Keep the guides folder beside this index.'};
    document.head.appendChild(s);return;
  }
  const lines=guideData[p.n][z.id], row=lines[l-1],run=row?.[2][v-1];
  if(l&&!row||v&&!run)return missing();
  const base='#'+p.n+'/'+z.id;
  const marked=run?run.slice(2,6):z.b;
  let bounds=[0,0,z.w,z.h],marks='';
  if(row){
    const [,path,runs]=row;
    const us=path.map(a=>a[0]),vs=path.map(a=>a[1]);
    let x0=Math.min(...us),x1=Math.max(...us);
    if(run){
      x0=run[0];x1=run[1];
      marks+=`<rect x="${x0}" y="0" width="${x1-x0}" height="${z.h}" fill="#fabc3155" stroke="none"/>`;
    }
    const pad=run?410:80;
    const ys=path.filter(([x])=>x>=x0-pad&&x<=x1+pad).map(a=>a[1]);
    const vertical=ys.length?ys:vs;
    bounds=[Math.max(0,x0-pad),Math.max(0,Math.min(...vertical)-175),Math.min(z.w,x1+pad),Math.min(z.h,Math.max(...vertical)+160)];
    marks+=`<polyline vector-effect="non-scaling-stroke" stroke-opacity=".72" points="${path.map(pt=>pt.join(',')).join(' ')}"/>`;
  }
  const picker=(id,limit,num,name)=>`<label>${name} <select id="${id}">${Array.from({length:limit+1},(_,i)=>`<option value="${i}" ${num===i?'selected':''}>${i||'All'}</option>`).join('')}</select> / ${limit}</label>`;
  const adjacent=(i,max,stem)=>`${i>1?href(stem+(i-1),'← Previous'):''}${i<max?href(stem+(i+1),'Next →'):''}`;
  const ix=p.regions.indexOf(z);
  main.innerHTML=toolbar(p)+header(label(p)+' · '+z.id+' · '+z.state,turnLabel(z))+
    `<div class="row">${href('#'+p.n+'/regions','All areas')}${ix?href('#'+p.n+'/'+p.regions[ix-1].id,'← Earlier area'):''}${ix+1<p.regions.length?href('#'+p.n+'/'+p.regions[ix+1].id,'Next area →'):''}${href(z.view,'Full strip')}${z.full?href(z.full,'Full ring'):''}${z.arc?href(z.arc,'Clipped arc'):''}</div>
    <p>${esc(z.basis)} ${esc(z.other)}</p>
    <div class="row">${lines.length?picker('line',lines.length,l,'Line guide')+adjacent(l,lines.length,base+'/'):'No automatic line guide here.'}</div>
    ${row?`<div class="row stage">${picker('run',row[2].length,v,'Ink run')}${adjacent(v,row[2].length,base+'/'+l+'/')}</div>`:''}
    <p class="meta">Guides follow narrow bands of dark ink. They may follow drawings, fragment lines or cross gaps. Numbering is for navigation only.</p>
    ${controls()}<div id="scene"></div>
    <p>${run?'Original core pixels '+marked.join(', ')+' · '+esc(run[6].join(', '))+(run[7].length?' · Overlaps '+esc(run[7].join(', ')):''):'Area '+z.b.join(', ')} · ${attachment(p,marked)}</p>
    <div class="split"><div>${run?'<h3>In the original scan</h3><div id="original"></div>':''}
    <p>${z.kind==='ring'?'This flattened band can show the same ink at both ends. Check the original circle.':z.kind==='spiral'?'The spiral is an alternative view through overlapping sweeps.':'The displayed area includes the surroundings of the proposed writing.'}</p>
    ${z.duplicate?`<p class="flag">${esc(z.duplicate)}</p>`:''}${repeats(p)}${source(p)}</div>${map(p,[{b:marked}])}</div>`+
    neighbours(p,run?expand(p,marked):z.b,z.id);
  if($('line'))$('line').onchange=()=>location.hash=base+'/'+$('line').value;
  if($('run'))$('run').onchange=()=>location.hash=base+'/'+l+'/'+$('run').value;
  paint=()=>{
    $('scene').innerHTML=scene(z.view,z.w,z.h,bounds,0,marks);
    if(run)$('original').innerHTML=scene(p.frame,p.w,p.h,expand(p,marked),0,rect(marked));
    $('enlarge').textContent='Enlarge';
  };
  paint();switches();
}
function help(){
  main.innerHTML=header('Reader’s guide','How far does the index go?','Scan 3 has two independent visual readings. Elsewhere, the page map combines automatic proposals with visual corrections. G labels follow local ink guides. M labels are individual additions by readers. Some covers and edges have no groups marked. Word boundaries are still open.')+
  `<p>Use ${href('#pages','All scans')} to open a page by folio, scan number or Yale ID. The complete scan includes margins and adjacent leaves in the photograph. “Walk the scan” moves through overlapping windows in photographic order. Turn the window to inspect another orientation.</p>
  <h2>Look up handwriting</h2><p>${href('#forms','Dictionary')} shows the 56 starting examples. Each links to selected parallels, contrasts and doubtful cases, including partial similarities. ${href('#families','Reader groups')} keeps each reader’s descriptive titles separate. A group can include one record or several. “Unassigned” means a reader did not link the selection to an entry. It makes no claim of novelty.</p>
  <p>First pass records precede inspection of the reference sheet. Directed searches came afterwards. Follow-ups combine or widen earlier selections. The first edition and earlier survey include overlapping examples. Multiple images of the same exposed ink do not demonstrate repetition.</p>
  <h2>Check the boundaries yourself</h2><p>Open “Turned views and areas” for locally rotated writing and flattened rings. A blank orientation stays unresolved. The line and ink selectors let you walk through every recorded automatic proposal in the earlier boundary study. The stripe follows columns in a narrow band. It can cut through a stroke and may include other ink. Select a run to see its original location, or hide the outlines to inspect adjacent lines. Selecting a guide does not establish reading direction.</p>
  <p>Coordinates are original pixels from upper left with the far edges excluded. Overview maps are reduced. The enlarged windows use local PNGs. Everything works offline except links to Yale. Keep the project folders together.</p>${clues()}`;
}
function missing(){main.innerHTML='<p>This location is unavailable. <a href="#pages">Open the scan list</a>.</p>'}
function route(){
  main.classList.remove('hide');rotation=0;
  const [k='pages',sub='',l='',v='']=(location.hash.slice(1)||'pages').split('/');
  if(k==='pages')home();
  else if(['forms','families','find'].includes(k))directory(k);
  else if(k==='form'&&Object.hasOwn(forms,sub))form(sub);
  else if(k==='help')help();
  else if(k==='group'&&ids.get(sub)?.group){
    const r=ids.get(sub);
    main.innerHTML=header('Reader '+r.id[0]+' · '+r.group.length+' records',r.family,'Compare the details and open each location to check the surrounding lines. These are one reader’s proposed groupings.')+grid(r.group);
  }else if(k==='trail'&&Number.isInteger(+sub)&&trails[+sub]){
    const [name,keys,info]=trails[+sub];
    main.innerHTML=header('Compare across pages',name,info)+grid(keys.split(' ').map(id=>ids.get(id)))+clues();
  }else if(pages[+k-1]){
    const p=pages[+k-1],r=ids.get(sub),z=p.regions.find(x=>x.id===sub);
    if(p.n===3&&['','1','2','old'].includes(sub))mountLeaf(main,p.frame,sub,l);
    else if(p.n!==3&&['','1','marks','old'].includes(sub))openMap(p,sub,l);
    else if(['regions','tiles','ink','context'].includes(sub))panel(p,sub);
    else if(r?.n===p.n)view(p,r);
    else if(z)guides(p,z,+l||0,+v||0);
    else if(/^tile\d+$/.test(sub)&&tiles[p.n][+sub.slice(4)-1])view(p,{id:sub,b:tiles[p.n][+sub.slice(4)-1]});
    else missing();
  }else missing();
  window.scrollTo(0,0);
}
window.addEventListener('hashchange',route);
route();

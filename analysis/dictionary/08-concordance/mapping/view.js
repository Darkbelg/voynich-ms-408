function openMap(p,layer,key){
  const n=p.n, overview=mapIndex[n];
  if(!mapData[n]){
    const script=document.createElement('script'),hash=location.hash;
    main.textContent='Opening the local box map…';
    script.src='mapping/pages/'+n+'.js';
    script.onload=()=>{if(hash===location.hash)openMap(p,layer,key)};
    script.onerror=()=>{if(hash===location.hash)main.innerHTML='Box file unavailable. '+href('#'+n+'/ink','Open earlier records')};
    document.head.appendChild(script);
    return;
  }
  const earlier=records[n].filter(r=>r.phase!=='context'&&r.family!=='surface').map(r=>({...r,line:'Earlier'}));
  const zones=new Map(p.regions.map(z=>[z.id,z]));
  const auto=mapData[n].map(r=>({...r,visible:(r.weak?'Uncertain automatic box':'Automatic box')+' · '+turnLabel(zones.get(r.zone))}));
  const layers={1:[...auto,...overview.marks]};
  if(auto.length&&overview.marks.length)layers.marks=overview.marks;
  if(earlier.length)layers.old=earlier;
  const labels={1:'Page map',marks:'Reader additions',old:'Earlier selections'};
  const [layout,caution,check,limits]=overview.review;
  const heading=esc(label(p))+' · Scan '+n;
  const top=`<div class="row"><h1>${heading}</h1>${href('#'+n+'/ink','Earlier records')}${href('#'+n+'/regions','Page areas')}${href('#'+n+'/tiles','Walk the scan')}
    <span class="sourcebuttons"></span>${n>1?href('#'+(n-1),'← Previous scan'):''}${n<213?href('#'+(n+1),'Next scan →'):''}</div>`;
  const bottom=`<div class="row bottom">${href('mapping/groups.csv','All default boxes · CSV')}${href('mapping/notes.md','How the maps were made')}${href('mapping/'+overview.reader.split('#')[0],'First observations')}${href('mapping/'+overview.assessment.split('#')[0],'Corrections')}${href(p.file,'Local TIFF')}${href(p.url,'Yale · '+p.yale)}</div>${repeats(p)}${source(p)}`;
  const pageNote=`<h3>What to look for</h3><p>${esc(layout)}</p><p class="meta">${esc(caution)}</p><h3>Coverage on this scan</h3><p>${esc(check)}</p><p class="meta">${esc(limits)}</p>`;
  if(!overview.count){
    document.title=label(p)+' · Scan '+n+' · Visual map';
    main.innerHTML=`<section class="leaf">${top}<div class="body"><div class="sheet fit"><svg viewBox="0 0 ${p.w} ${p.h}"><image href="${esc(p.frame)}" width="${p.w}" height="${p.h}"/></svg></div>
      <div class="paper inspect"><div class="label">No writing groups marked</div>${pageNote}${href(p.frame,'Inspect the full photograph')}</div></div>${bottom}</section>`;
    return;
  }
  const legend='<span class="marker"></span> Automatic &nbsp; <span class="marker drawn"></span> Reader &nbsp; <span class="marker other"></span> Uncertain automatic &nbsp; <span class="marker chosen"></span> Selected';
  const instructions='Select a box for the surrounding ink. G numbers identify local guides, which can split a line or follow a drawing. M numbers identify reader additions. The page was inspected as a whole. Individual automatic divisions remain open.';
  function detail(r,currentLayer,sample,intersect,overlap){
    const z=zones.get(r.zone),manual=!!r.source&&r.line==='M',prior=currentLayer==='old';
    const [x,y,u,v]=r.uv||r.b,turn=z?0:r.turn||0;
    const photo=z?`<image href="${esc(z.view)}" width="${z.w}" height="${z.h}"/>`:'<use href="#leafPhoto"/>';
    const crop=(a,b,outline)=>{
      let w=u-x+2*a,h=v-y+2*b;
      if(turn%180)[w,h]=[h,w];
      return `<svg class="${outline?'context':'sample'}" style="--ratio:${w/h}" viewBox="0 0 ${w} ${h}" role="img" aria-label="Local view of ${esc(r.id)}">
        <g transform="translate(${w/2} ${h/2}) rotate(${turn}) translate(${-(x+u)/2} ${-(y+v)/2})">${photo}
        ${outline?`<rect class="guide" fill="none" stroke="#bc340c" stroke-width="1.7" vector-effect="non-scaling-stroke" x="${x}" y="${y}" width="${u-x}" height="${v-y}"/>`:''}</g></svg>`;
    };
    const nearby=prior?[r]:intersect(r,'old').filter(s=>overlap(r,s)>300);
    const prev=nearby.map(s=>href('#'+n+'/'+s.id,s.id+' · '+s.visible)).join('<br>');
    const upright=z&&(z.turn||z.kind==='ring');
    const line=z?href('#'+n+'/'+z.id+'/'+r.guide,'Inspect guide and gaps'):'';
    const other=prior?intersect(r,'1').slice(0,8).map(s=>`<button data-to="1" data-id="${s.id}">${s.id}</button>`).join(' '):'';
    const caption=manual?'Reader addition':prior?'Earlier selection':r.weak?'Uncertain automatic box':'Automatic box';
    return `<div class="label">${caption} · ${esc(r.id)}</div>${crop(11,z?32:10,false)}
      ${z?`<p class="meta">${esc(turnLabel(z))} · ${line}</p>`:`<p>${esc(r.visible)}</p><p class="meta">${esc(r.note)}</p>`}
      ${upright?crop(230,z.kind==='ring'?34:65,true):''}
      ${sample(r,340,150,true)}<small>Original pixels · ${r.b.join(', ')} · ${attachment(p,r.b)}</small>
      ${prev?`<h3>Earlier comparisons here</h3><p>${prev}</p>`:''}${other?`<div class="row">${other}</div>`:''}
      ${manual?`<p class="meta">${href('mapping/'+r.source.split('#')[0],'Reader record · line '+r.source.split('#L')[1])}</p>`:''}
      ${pageNote}`;
  }
  mountLeaf(main,p.frame,layer,key||(!layer&&[4,194].includes(n)?"M1":""),false,{p,layers,labels,top,bottom,legend,instructions,detail});
}

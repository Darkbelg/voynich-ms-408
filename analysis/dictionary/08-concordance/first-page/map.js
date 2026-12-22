/* The two readings keep their own positions, names and divisions. */
function mountLeaf(root,photo,initial,key,portable=false,map=null){
  const q=id=>root.querySelector('#'+id);
  const html=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
  const source=portable?'index.html':'';
  const layers=map?.layers||leafData;
  const {n,w,h}=map?.p||{n:3,w:2972,h:3766};
  const labels=map?.labels||{1:'Reading 1',2:'Reading 2',old:'Earlier selections'};
  let layer=Object.hasOwn(layers,initial)?initial:'1';
  const name=r=>map?r.id:r.line.startsWith('M')?'Separate mark '+r.id:r.id;
  const allRows=map?[...new Set(layers[1].map(r=>r.line))]:['A','B','C','D'].flatMap((b,i)=>Array.from({length:[5,3,10,6][i]},(_,j)=>b+(j+1)));
  const xy=r=>r.b.join(', ');
  const overlap=(r,s)=>{
    const [x,y,u,v]=r.b,[l,t,a,b]=s.b;
    return Math.max(0,Math.min(u,a)-Math.max(x,l))*Math.max(0,Math.min(v,b)-Math.max(y,t));
  };
  const intersect=(r,to)=>(layers[to]||[]).filter(s=>overlap(r,s)>0).sort((a,b)=>overlap(r,b)-overlap(r,a));
  const links=[
    ['A bar with a raised bend, then a ring and a stack. On B3 the stack leads into a hanging tail. On C2 there are short slants and a high return.',['A3',1430],['B3',1180],['C2',1810]],
    ['The tall strokes cross a low bar. Follow the writing to the right. On A2 and A3 a high return follows. The row below has a different start and a stack nearby.',['A2',1910],['A3',1910],['A4',1520],['A5',1050]],
    ['A small stack followed by slants and a rising return. Look for changes in the arch and the number of short strokes.',['A4',1770],['B3',620],['B3',1925],['C5',601],['C10',1170],['D2',940]],
    ['The two groups in D6 start alike. The second has a small extra bend before the hanging tail. A similar opening higher on the page has a different finish.',['D6',1175],['D6',1410],['D1',1010]],
    ['Compare the writing set apart on the right of each block. The wide space recurs, but what stands after it varies.',['A5',2150],['B3',1925],['C10',2020],['D6',2070]],
    ['A ring and a narrow crossing at the right of paired uprights. Compare the placement of the lower bar.',['C10',2020],['D3',1250],['D3',1760]],
    ['A small ring, stacked loops and a hanging tail stand twice on B3. Compare the raised bend in one example with the tall strokes in the other. On D5 a darker angular loop stands before the stack.',['B3',2250],['B3',1250],['D5',808]]
  ];
  const sample=(r,padX=9,padY=8,outline=false)=>{
    const [x,y,u,v]=r.b;
    const ratio=(u-x+2*padX)/(v-y+2*padY);
    return `<svg style="--ratio:${ratio}" class="${outline?'context':'sample'}" viewBox="${x-padX} ${y-padY} ${u-x+2*padX} ${v-y+2*padY}" role="img" aria-label="${html(r.visible)}"><use href="#leafPhoto"/>${outline?`<rect class="guide" x="${x}" y="${y}" width="${u-x}" height="${v-y}" fill="none" stroke="#bc340c" stroke-width="1.8" vector-effect="non-scaling-stroke"/>`:''}</svg>`;
  };
  document.title=map?label(map.p)+' · Scan '+n+' · Visual map':'f1r · Scan 3 · Visual map';
  root.innerHTML=`<section class="leaf">
  ${map?map.top:`<div class="row"><h1>f1r · Scan 3</h1><a href="${source}#3/ink">Earlier records</a><a href="${source}#3/regions">Page areas</a><a href="${source}#pages">All scans</a><a href="${source}#4" class="sourcebuttons">Next scan →</a></div>`}
  <div class="row bar"><select id="layer" aria-label="Box map">${Object.keys(layers).map(k=>`<option value="${k}">${labels[k]} · ${layers[k].length} boxes</option>`).join('')}</select>
  <label><input type="checkbox" checked id="boxes"> Boxes</label>
  <select id="size" aria-label="Zoom"><option value="fit">Fit page</option><option value="wide">Fill width</option><option value="in">Enlarge</option></select>
  <select id="jump" aria-label="Jump to a line"><option value="">${map?"Go to guide…":"Go to line…"}</option>${allRows.map(s=>`<option value="${s}">${s==='M'?'Reader additions':s}</option>`).join('')}${map?'':'<option value="MM">Margins</option>'}</select>
  <span class="meta">${map?map.legend:`<span class="marker"></span> Group or mark &nbsp; <span class="marker other"></span> Separate mark &nbsp; <span class="marker chosen"></span> Selected`}
  </span></div>
  <div class="body">
  <div id="sheet" class="sheet fit"><svg id="pageDrawing" viewBox="0 0 ${w} ${h}" aria-label="Scan ${n} with selectable groups"><defs><image id="leafPhoto" width="${w}" height="${h}"/></defs><use href="#leafPhoto"/><g id="rects"></g></svg></div>
  <div class="paper inspect"><div class="row detailbar"><button id="prev" aria-label="Previous box">←</button><select class="pick" id="pick" aria-label="Choose a box"></select><button id="next" aria-label="Next box">→</button></div>
  <div id="info" aria-live="polite"></div></div></div>
  <p class="meta">${map?map.instructions:`Select any box to read the description and see adjacent ink. A–D are the four blocks from top to bottom. Dots separate the line number and the box number. Boxes are proposals. They include uncertain traces and can overlap.`}
  </p>
  <div class="row bar"><input id="leafQuery" type="search" placeholder="${map?'Find a box ID or description in this layer':'Find descriptions on this page · try slants, stain or B3'}" aria-label="Find a description on scan ${n}"><span id="feedback" aria-live="polite"></span><button id="hit">Next match</button></div>
  ${map?map.bottom:`<div class="row bottom"><a href="first-page/groups.csv">Both readings · CSV</a><a href="first-page/notes.md">Method and limitations</a><a href="../../../images/003_1r_1006076.tif">Local TIFF</a><a href="https://collections.library.yale.edu/download/tiff/1006076">Yale · 1006076</a>${portable?'':'<a href="scan-003.html">Single-file map</a>'}</div>`}
  ${portable?'<p class="meta">The page and both readings are embedded. The records, other scans and supporting files open from the project folder.</p>':''}</section>`;
  q('leafPhoto').setAttribute('href',photo);
  if(map){
    q('sheet').style.setProperty('--fit',80*w/h+'vh');
    q('sheet').style.setProperty('--mobile-fit',55*w/h+'vh');
    q('sheet').style.setProperty('--zoom',Math.max(1450,w*.74)+'px');
  }
  let current, hits=[];
  const filter=()=>{
    const text=q('leafQuery').value.toLowerCase().trim();
    hits=text?data().filter(r=>text.split(/\s+/).every(t=>(r.id+' '+r.visible+' '+r.note).toLowerCase().includes(t))):[];
    Array.from(q('rects').children).forEach((node,i)=>node.classList.toggle('dim',!!text&&!hits.includes(data()[i])));
    q('feedback').textContent=text?hits.length+' matching boxes':'';
    q('hit').disabled=!hits.length;
  };
  const data=()=>layers[layer];
  function draw(){
    q('layer').value=layer;
    q('jump').disabled=layer!=='1'&&!!map||layer==='old';
    q('rects').innerHTML=data().map((r,i)=>{
      const [x,y,u,v]=r.b;
      const kind=map?(r.zone?(r.weak?'other':''):'drawn'):r.line.startsWith('M')?'other':'';
      const [tag,shape]=r.points?.length?['polygon',`points="${r.points.join(' ')}"`]:['rect',`x="${x}" y="${y}" width="${u-x}" height="${v-y}"`];
      return `<${tag} class="unit ${kind}" ${shape} data-index="${i}"><title>${html(name(r))} · ${html(r.visible)}</title></${tag}>`;
    }).join('');
    q('pick').innerHTML=data().map((r,i)=>`<option value="${i}">${html(name(r))} · ${i+1}/${data().length}</option>`).join('');
  }
  function show(r,move=true,save=true){
    if(!r)return;
    const i=data().indexOf(r);
    current=r;
    q('pick').value=i;
    q('next').disabled=i===data().length-1;
    q('prev').disabled=i===0;
    const rects=q('rects').children;
    for(const node of rects)node.classList.remove('on','peer');
    rects[i].classList.add('on');
    if(move&&q('size').value!=='fit'){
      const box=rects[i].getBoundingClientRect(),sheet=q('sheet'),win=sheet.getBoundingClientRect();
      sheet.scrollLeft+=box.left-win.left+(box.width-win.width)/2;
      sheet.scrollTop+=box.top-win.top+(box.height-win.height)/2;
    }
    if(map){
      q('info').innerHTML=map.detail(r,layer,sample,intersect,overlap);
      if(save)history.replaceState(null,'','#'+n+'/'+layer+'/'+r.id);
      return;
    }
    const compare=(to,s,caption)=>`<button class="switch" data-to="${to}" data-id="${s.id}">${html(caption)} · ${html(s.id)} →</button>`;
    const others=(layer==='old'?['1','2']:[layer==='1'?'2':'1']).map(to=>{
      const hits=intersect(r,to).filter(s=>overlap(r,s)>.2*Math.min((r.b[2]-r.b[0])*(r.b[3]-r.b[1]),(s.b[2]-s.b[0])*(s.b[3]-s.b[1])));
      return hits.length?`<h3>${labels[to]} at this spot</h3>${hits.map(s=>compare(to,s,s.visible)).join('')}`:`<p>No clear overlap in ${labels[to].toLowerCase()}.</p>`;
    }).join('');
    const old=layer==='old'?[r]:intersect(r,'old').filter(s=>overlap(r,s)>300);
    const entries=old.map(s=>`<a href="${source}#3/${s.id}">${html(s.id)} · ${html(s.target)} (${html(s.relation)})</a>`).join(' · ');
    const peers=links.map(([note,...spots])=>{
      const gs=spots.map(([line,x])=>data().find(a=>a.line===line&&a.b[0]<=x&&a.b[2]>x)).filter(Boolean);
      return gs.includes(r)&&gs.length>1?`<h3>Compare on this page</h3><p>${html(note)}</p><div class="compare">${gs.filter(s=>s!==r).map(s=>`<button data-to="${layer}" data-id="${s.id}">${sample(s)}${s.id} →</button>`).join('')}</div>`:'';
    }).join('');
    q('info').innerHTML=`${sample(r)}<p>${html(r.visible)}</p>${r.note&&r.note!=='-'?`<p class="meta">${html(r.note)}</p>`:''}
      ${sample(r,300,142,true)}<small>Original pixels · ${xy(r)}</small>
      ${others}${peers}<hr>${entries?`<p>Earlier comparisons · ${entries}</p>`:'<p class="meta">No earlier close selection linked here. The description records what is visible. Its meaning is open.</p>'}
      ${r.file?`<a class="meta" href="first-page/${r.file}">${r.file}, line ${r.row}</a>`:''}`;
    if(save)history.replaceState(null,'','#3/'+layer+'/'+r.id);
  }
  function switchTo(to,id){
    const target=layers[to].find(s=>s.id===id)||intersect(current,to)[0]||layers[to][0];
    layer=to;draw();filter();show(target);
  }
  q('layer').onchange=e=>switchTo(e.target.value);
  q('prev').onclick=()=>show(data()[data().indexOf(current)-1]);
  q('next').onclick=()=>show(data()[data().indexOf(current)+1]);
  q('rects').onclick=e=>{if(e.target.dataset.index!==undefined)show(data()[+e.target.dataset.index],false)};
  q('pick').onchange=e=>show(data()[+e.target.value]);
  q('jump').onchange=e=>{
    const v=e.target.value;
    if(v)show(data().find(r=>v==='MM'?r.line.startsWith('MM'):r.line===v));
    e.target.value='';
  };
  q('info').onclick=e=>{const b=e.target.closest('button[data-to]');if(b)switchTo(b.dataset.to,b.dataset.id)};
  q('boxes').onchange=e=>root.querySelector('.leaf').classList.toggle('off',!e.target.checked);
  q('size').onchange=e=>{q('sheet').className='sheet '+e.target.value;show(current,true,false)};
  q('leafQuery').oninput=filter;
  q('hit').onclick=()=>show(hits[(hits.indexOf(current)+1)%hits.length]);
  draw();filter();show(data().find(r=>r.id===key)||data().find(r=>map?r.zone&&!r.weak&&r.uv[2]-r.uv[0]>95:r.id==='B3.4')||data()[0],false,false);
}

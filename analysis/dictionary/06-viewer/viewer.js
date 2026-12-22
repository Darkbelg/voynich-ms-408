'use strict';
const $ = id => document.getElementById(id);
const data = window.dictionary;
const states = ['unexamined','inspected','unresolved','obscured','blank'];
const scans = new Map(data.scans.map(s => [s.scan,s]));
const records = new Map(data.occurrences.map(o => [o.id,o]));
const byScan = new Map(), relations = new Map(), links = new Map();
const frame = s => [0,0,s.width,s.height];
const number = n => String(n).padStart(3,'0');
const fmt = n => +n.toFixed(2);
const coords = b => '[' + b.map(fmt).join(', ') + ')';
const matches = (polygon, box) => area(clip(polygon,box)) > 1e-7;
const polygonText = p => p.map(pt => pt.join(',')).join(' ');
const turn = a => a == null ? 'unspecified' : a + '° CCW';

function add(map,key,value) {
  if (!map.has(key)) map.set(key,[]);
  map.get(key).push(value);
}
for (const o of records.values()) {
  if (scans.get(o.scan)?.image_id !== o.image_id) throw Error('Unknown source for ' + o.id);
  add(byScan,o.scan,o);
  for (const id of o.parents) add(relations,id,['Part',o.id]);
  for (const id of o.alternatives) add(relations,id,['Alternative',o.id]);
}
for (const e of data.comparisons) {
  add(links,e.query_id,{edge:e, incoming:false});
  add(links,e.id,{edge:e, incoming:true});
}

function el(tag, text, cls) {
  const n = document.createElement(tag);
  if (text != null) n.textContent = text;
  if (cls) n.className = cls;
  return n;
}
function svg(tag, attrs = {}) {
  const n = document.createElementNS('http://www.w3.org/2000/svg',tag);
  for (const [k,v] of Object.entries(attrs)) n.setAttribute(k,v);
  return n;
}
function rect([x,y,r,b],cls) {
  return svg('rect',{x,y,width:r-x,height:b-y,class:cls});
}
function anchor(text, href) {
  const a = el('a',text);
  a.href = href;
  return a;
}
function local(text,path) {
  const a = anchor(text,path);
  a.target = '_blank';
  a.rel = 'noopener';
  return a;
}
function badge(state) {
  const n = el('span',state);
  n.prepend(el('i',null,'key '+state));
  return n;
}
function href(scan,opts={}) {
  const params = new URLSearchParams({scan});
  for (const [k,v] of Object.entries(opts)) if (v != null) params.set(k,v);
  return '#' + params;
}
function recordURL(o,angle) {
  return href(o.scan,{id:o.id,turn:angle ?? (o.stored?.kind==='ring' ? 0 : o.angles[0])});
}
function navigate(changes) {
  const p = new URLSearchParams(location.hash.slice(1));
  p.set('scan',current.scan);
  for (const [k,v] of Object.entries(changes)) v == null ? p.delete(k) : p.set(k,v);
  location.hash = p.toString();
}

const patches = s => s[$('layer').value] || [];
function coverage(scan,polygon) {
  const totals = new Map([['unexamined',area(polygon)]]);
  for (const patch of patches(scan)) {
    if (patch.state === 'unexamined') continue;
    const pixels = area(clip(polygon,patch.box));
    totals.set(patch.state,(totals.get(patch.state) || 0)+pixels);
    totals.set('unexamined',totals.get('unexamined')-pixels);
  }
  return states.filter(k => totals.get(k)>1e-7).map(k => [k,totals.get(k)]);
}
function ringOutline(v, cls) {
  const {cx,cy,radius,halfheight,arc} = v;
  const start = arc?.start_deg ?? 0, end = arc?.end_deg ?? 360;
  const point = (r,a) => [cx+r*Math.sin(a*Math.PI/180),cy-r*Math.cos(a*Math.PI/180)].join(' ');
  function sweep(r,a,b) {
    const endAt = deg => ' A '+r+' '+r+' 0 0 '+Number(b>a)+' '+point(r,deg);
    return endAt((a+b)/2)+endAt(b);
  }
  const outer = radius+halfheight, inner = radius-halfheight;
  const d = 'M '+point(outer,start)+sweep(outer,start,end)+' L '+point(inner,end)+sweep(inner,end,start)+' Z';
  return svg('path',{d,class:cls});
}
function outline(o,cls) {
  return o.stored?.kind==='ring' ? ringOutline(o.stored,cls) : rect(o.box,cls);
}
function overlaps(poly,o) {
  return matches(poly,o.box) && (o.stored?.kind!=='ring' || ringHit(poly,o.stored));
}
function unresolvedRings(scan) {
  if ($('layer').value !== 'coverage') return [];
  return (byScan.get(scan.scan)||[]).filter(o => o.state==='unresolved' && o.stored?.kind==='ring');
}

function drawMap(group,scan,photo) {
  const layer = svg('g',{opacity:photo ? .2 : 1});
  layer.append(rect(frame(scan),'unexamined'));
  for (const p of patches(scan)) layer.append(rect(p.box,p.state));
  group.append(layer);
  const clipped = svg('svg',{width:scan.width,height:scan.height,overflow:'hidden'});
  if ($('layer').value==='closeCoverage') {
    for (const p of scan.coverage) if (p.state==='obscured') clipped.append(rect(p.box,'obscuredOutline'));
  }
  for (const o of unresolvedRings(scan)) clipped.append(outline(o,'ring-alert'));
  group.append(clipped);
  for (const p of scan.panels) group.append(rect(p.box,'panel'));
  group.append(rect(frame(scan),'frame'));
}
function makeTile(s) {
  const summary = coverage(s,corners(frame(s))).map(([state]) => state);
  if (unresolvedRings(s).length && !summary.includes('unresolved')) summary.push('unresolved');
  const a = anchor(number(s.scan),href(s.scan));
  a.className = 'tile';
  a.title = s.label + ' · ' + summary.join(', ');
  a.setAttribute('aria-label','Scan '+number(s.scan)+' · '+a.title);
  const miniature = svg('svg',{viewBox:frame(s).join(' '),'aria-hidden':true});
  drawMap(miniature,s,false);
  a.prepend(miniature);
  a.append(el('span',s.label));
  const names = [number(s.scan),s.label,s.image_id,...s.panels.map(p => p.panel),
    ...(byScan.get(s.scan)||[]).flatMap(o => o.site ? [o.id,o.site.feature,...o.site.observations.flatMap(r =>
      [r.description,r.alternative,r.state,r.contact])] : [o.id])].join(' ').toLowerCase();
  return {s,summary,a,names};
}
let catalogue = data.scans.map(makeTile);
let current, active, selected, angle, zoom, pointer, marker;
function filter() {
  const q = $('search').value.trim().toLowerCase();
  const key = q.match(/^(b|t02)-(s[0-9]+-[0-9]+)-/);
  const target = key && records.get(key[2]);
  const subset = catalogue.filter(({s,summary,names}) =>
    (!$('split').value || $('split').value === s.split) &&
    (!$('state').value || summary.includes($('state').value)) && (target ? s.scan===target.scan : names.includes(q)));
  for (const {s,a} of subset) {
    const exact = q && byScan.get(s.scan)?.find(o => o.id.toLowerCase() === q);
    a.href = target ? measurementURL(target,q,key[1]==='t02') : exact ? recordURL(exact) : href(s.scan);
  }
  $('count').textContent = subset.length + ' of ' + scans.size + ' scans';
  $('grid').replaceChildren(...subset.map(item => item.a));
  if (!subset.length) $('grid').append(el('p','No scans fit these filters.'));
  if (current) markCurrent(false);
}
function markCurrent(scroll) {
  for (const {s,a} of catalogue) {
    if (s === current) {
      a.setAttribute('aria-current','page');
      if (scroll && a.isConnected) {
        const grid = $('grid'), box = grid.getBoundingClientRect(), tile = a.getBoundingClientRect();
        if (tile.top < box.top) grid.scrollTop += tile.top-box.top;
        else if (tile.bottom > box.bottom) grid.scrollTop += tile.bottom-box.bottom;
      }
    } else a.removeAttribute('aria-current');
  }
}

function scene(scan,box,degrees,full) {
  const transform = view(box,degrees);
  const {width,height} = transform;
  const pad = Math.max(width,height)*(full ? .045 : .015);
  const root = svg('svg',{viewBox:[-pad,-pad,width+2*pad,height+2*pad].join(' '),
    'aria-label':scan.label+' · '+turn(degrees)});
  const group = svg('g',{transform:'matrix('+transform.matrix.join(' ')+')'});
  if (scan.preview) {
    const image = svg('image',{href:scan.preview,width:scan.width,height:scan.height,preserveAspectRatio:'none'});
    image.addEventListener('error',() => {
      if (root.isConnected) root.replaceWith(el('p','Local scan image unavailable.','note'));
    });
    group.append(image);
  }
  if (full && ($('overlay').checked || !scan.preview)) drawMap(group,scan,!!scan.preview);
  root.append(group);
  return {root,group,transform};
}
function eventPoint(e,root) {
  const p = new DOMPoint(e.clientX,e.clientY).matrixTransform(root.getScreenCTM().inverse());
  return [p.x,p.y];
}
function inScan([x,y]) {
  return x>=0 && y>=0 && x<current.width && y<current.height;
}
function cross(group) {
  const m = svg('path',{stroke:'#c62f15','stroke-width':2,visibility:'hidden'});
  group.append(m);
  return (p,length) => {
    m.setAttribute('visibility',p ? 'visible':'hidden');
    if (!p) return;
    const [x,y] = p;
    m.setAttribute('d','M'+(x-length)+' '+y+'h'+2*length+'M'+x+' '+(y-length)+'v'+2*length);
  };
}
function inspect(p) {
  const valid = p && inScan(p);
  $('pixel').textContent = valid ? 'Source pixel  '+p.map(Math.floor).join(', ') : 'Outside scan';
  marker(valid ? p : null);
}
function choose(polygon) {
  const clipped = clip(polygon,frame(current));
  if (area(clipped)>1e-7) navigate({pick:JSON.stringify(clipped),panel:null,interval:null,fit:zoom === '1' || active ? '1' : null});
}
function pointPick([x,y]) {
  if (inScan([x,y])) choose(corners([Math.floor(x),Math.floor(y),Math.floor(x)+1,Math.floor(y)+1]));
}
function surface() {
  let box = frame(current);
  if (zoom === '1' && selected) {
    const [l,t,r,b] = bounds(selected);
    const d = Math.max(12,(r-l)*.18,(b-t)*.18);
    box = [Math.max(0,l-d),Math.max(0,t-d),Math.min(current.width,r+d),Math.min(current.height,b+d)];
  } else if (active && zoom !== 'frame') {
    const params = new URLSearchParams(location.hash.slice(1));
    const key = params.get('span')?.replace(' ','+') || params.get('trace');
    const extent = panelEntries.get(key);
    box = extent?.parents.includes(active.id) ? extent.context : active.context;
  }
  const {root,group,transform} = scene(current,box,angle,true);
  $('surface').replaceChildren(root);
  if (active) {
    const clipped = svg('svg',{width:current.width,height:current.height,overflow:'hidden'});
    clipped.append(outline(active,'target'));
    group.append(clipped);
  }
  if (selected && (!active || new URLSearchParams(location.hash.slice(1)).has('pick'))) group.append(svg('polygon',{points:polygonText(selected),class:'pick'}));
  const draft = svg('polygon',{class:'pick'});
  group.append(draft);
  const sourceCross = cross(group);
  marker = p => {
    sourceCross(p,Math.max(transform.width,transform.height)*.018);
    if (pointer) pointer(p);
  };
  let start;
  const drag = end => corners(bounds([start,end])).map(p => transform.inverse(...p));
  root.onpointerdown = e => {
    if (e.button || !e.isPrimary) return;
    root.setPointerCapture(e.pointerId);
    start = eventPoint(e,root);
  };
  root.onpointermove = e => {
    const p = eventPoint(e,root);
    inspect(transform.inverse(...p));
    if (start && e.isPrimary) draft.setAttribute('points',polygonText(clip(drag(p),frame(current))));
  };
  root.onpointerup = e => {
    if (!start || !e.isPrimary) return;
    const end = eventPoint(e,root);
    if (Math.hypot(end[0]-start[0],end[1]-start[1]) < 2/root.getScreenCTM().a)
      pointPick(transform.inverse(...end));
    else choose(drag(end));
    start = null;
    draft.removeAttribute('points');
  };
  root.onpointercancel = () => { start = null; draft.removeAttribute('points'); };
}

function storedPanel(o) {
  const params = new URLSearchParams(location.hash.slice(1));
  const clipped = o.companion && params.has('companion') && o.companion;
  const full = o.stored.arc && params.has('revolution');
  const v = full ? {...o.stored,arc:null} : o.stored, arc = v.arc;
  const showSpiral = o.spiral && new URLSearchParams(location.hash.slice(1)).has('spiral');
  const mapping = clipped ? clippedMap(clipped) : showSpiral ? spiralMap(data.spiral) : storedView(v);
  const {path,width,height} = showSpiral ? data.spiral : clipped || arc || v;
  const wrap = el('article'), controls = el('div',null,'row');
  const heading = clipped ? 'Clipped projection' : showSpiral ? 'Spiral' : arc ? 'Continuous sector' : v.kind==='ring' ? 'Unrolled band' : 'Stored view';
  const size = el('button','Actual size');
  controls.append(el('h3',heading+' · '+o.id),size);
  if (o.companion || o.stored.arc) {
    const key = o.companion ? 'companion' : 'revolution';
    const toggle = el('button',o.companion ? (clipped ? 'Local turn' : 'Clipped projection') : (full ? 'Show sector' : 'Full revolution'));
    toggle.onclick = () => navigate({[key]:params.has(key) ? null : 1,span:null,trace:null,interval:null,spiral:null});
    controls.append(toggle);
  }
  if (o.spiral) {
    const toggle = el('button',showSpiral ? 'Show sector' : 'Show spiral');
    toggle.onclick = () => navigate({revolution:null,spiral:showSpiral ? null : 1,span:null,trace:null,interval:null});
    controls.append(toggle);
  }
  const strip = el('div',null,'strip');
  const root = svg('svg',{viewBox:[0,0,width,height].join(' '),width,height,'aria-label':heading});
  const image = svg('image',{href:path,width,height});
  image.onerror = () => root.replaceWith(el('p','Local transformed view unavailable.','note'));
  root.append(image);
  strip.append(root);
  size.onclick = () => {
    const native = strip.classList.toggle('native');
    size.textContent = native ? 'Fit strip' : 'Actual size';
    root.setAttribute('width',native ? width : '100%');
    root.setAttribute('height',native ? height : 'auto');
  };
  const locator = svg('g');
  root.append(locator);
  pointer = p => {
    locator.replaceChildren();
    if (!p) return;
    const q = mapping.forward(...p);
    for (const pt of showSpiral ? q : q ? [q] : []) cross(locator)(pt,8/(root.getScreenCTM()?.a || 1));
  };
  const sourcePoint = e => mapping.inverse(...eventPoint(e,root));
  root.onpointermove = e => inspect(sourcePoint(e));
  root.onpointerup = e => { if (!e.isPrimary || e.button) return; const p = sourcePoint(e); if (p) pointPick(p); };
  const description = clipped ? 'Uncertain projection · '+clipped.start+'–'+clipped.end+'° clockwise from north. White padding has no source. Check the local turn.' : showSpiral ? 'Follow the centre row only. A source pixel can have multiple samples. The interruption remains open.' :
    (v.ccw==null ? 'Facing unknown. The stored view uses zero for navigation.' : turn(v.ccw)+(v.kind==='ring' ? ' on the unrolled band.' : '.'))+
    (arc ? ' '+arc.start_deg+'–'+arc.end_deg+'° clockwise from north. Each flank adds 54 px of context.' :
      v.kind==='ring' ? ' The two ends repeat '+v.overlap+' px each.' : '');
  const files = el('div',null,'row');
  files.append(local('Open view',path));
  if (arc) files.append(local('Full band',v.path));
  files.append(el('p','Move over either view to trace a point. Click the strip to select a source pixel.'));
  wrap.append(controls,strip,el('p',description),files);
  return wrap;
}

function scope(polygon) {
  const box = $('coverage');
  box.replaceChildren(el('h3',$('layer').selectedOptions[0].textContent+' · area'));
  if ($('layer').value==='closeCoverage') box.append(el('p','Conservative paired rectangles only. Readers may disagree inside them.'));
  for (const [state,pixels] of coverage(current,polygon)) {
    const row = el('div',null,'row');
    const share = 100*pixels/area(polygon);
    const pct = share < .1 ? '<0.1' : share > 99.95 && share < 99.999999 ? '>99.9' : fmt(share);
    row.append(badge(state),el('span',pct+'% of area'));
    box.append(row);
  }
  if ($('layer').value==='closeCoverage') {
    const obscured = (byScan.get(current.scan)||[]).filter(o=>o.state==='obscured' && matches(polygon,o.box));
    if (obscured.length) {
      const note = el('p','Purple outlines mark obscured layout areas. Field totals above stay separate. ','note');
      for (const o of obscured) note.append(anchor(o.id,recordURL(o)),' ');
      box.append(note);
    }
  }
  sharedExposure(box,polygon);
  const rings = unresolvedRings(current).filter(o => overlaps(polygon,o));
  if (rings.length) {
    const note = el('p','Also unresolved in curved bands · ','note');
    for (const o of rings) note.append(anchor(o.id,recordURL(o)),' ');
    box.append(note);
  }
  const relevant = patches(current).filter(p => matches(polygon,p.box));
  if (relevant.length) {
    const details = el('details');
    details.append(el('summary','Assessment notes · '+relevant.length));
    for (const p of relevant) details.append(el('p',p.state+' · '+coords(p.box)+' · '+p.basis));
    box.append(details);
  }
}

function describe(o) {
  const article = el('article');
  article.append(anchor(o.id,recordURL(o)),el('p',o.scale+' · '+o.panel+' · '+coords(o.box)));
  article.onmouseenter = () => {
    if (o!==active) $('surface').querySelector('svg > g')?.append(outline(o,'hover'));
  };
  article.onmouseleave = () => $('surface').querySelector('.hover')?.remove();
  if (o.stored?.kind==='ring') {
    article.append(el('p','Band turn · '+turn(o.stored.ccw)+' · estimated radius '+o.stored.radius+' ± '+o.stored.halfheight+' px'));
  } else if (o.angles.length) {
    for (const a of o.angles) article.append(anchor(turn(a),recordURL(o,a)));
  } else article.append(el('p','Orientation unspecified'));
  article.append(el('p',o.basis));
  if (o.uncertainty.length) article.append(el('p',o.uncertainty.join(' · '),'note'));
  if (o.duplicate) article.append(el('p',o.duplicate,'note'));
  if (o.loss) article.append(el('p','Excluded · '+o.loss,'note'));
  if (o.site) {
    fieldNotes(article,o);
    const parent = records.get(o.site.parent_id);
    if (parent?.repeats.length) article.append(el('p','Parent has linked exposures. Check the original before counting.','note'));
  }
  if (o.boundary && o!==active) article.append(el('p',o.review ? 'No guide · review available' :
    'Unresolved · '+o.boundary.guides+' proposed guides'+(o.intervals ? ' · reader intervals available' : '')));
  if (o.notes) article.append(el('p',o.notes));
  if (o.repeats?.length) {
    const d = el('div',null,'note');
    d.append(el('strong','Linked exposure · do not count separately'));
    for (const r of o.repeats) d.append(anchor(r.id+' · '+(r.scope==='part'?'partial':'probable'),recordURL(records.get(r.id))),el('p',r.evidence));
    for (const a of d.querySelectorAll('a')) a.className = 'repeat';
    article.append(d);
  }
  if (o===active) visibilityEvidence(article,o);
  if (o===active && o.observations?.length) {
    const d = el('details');
    d.append(el('summary','Other layout observations · '+o.observations.length),
      el('p','Nearby proposals are linked by geometry. Their ink may differ.'));
    for (const r of o.observations) {
      d.append(el('p',r.second+' · '+r.kind+' '+r.coordinates+' · '+turn(r.ccw || null)+' · '+r.basis));
      if (r.delta) d.append(el('p','Turn difference '+r.delta+'°'));
      for (const id of [r.nearest,r.supplement]) if (id && id!==o.id)
        d.append(anchor('Compare layout '+id,recordURL(records.get(id))));
    }
    article.append(d);
  }
  return article;
}

function comparison({edge:e,incoming}) {
  const target = records.get(incoming ? e.query_id : e.id);
  const from = incoming ? e.angle : e.query_angle;
  const to = incoming ? e.query_angle : e.angle;
  const scan = scans.get(target.scan);
  const card = el('article');
  card.append(el('strong',e.status,'status'),
    el('p',(incoming ? 'Incoming comparison' : 'Outgoing comparison')+' · here '+turn(from)+' · there '+turn(to)),
    anchor(number(scan.scan)+' / '+target.panel+' · '+target.id,recordURL(target,to)));
  visibilityNote(card,target.id);
  if (target.site) card.append(el('p',target.site.feature+' · '+target.site.observations.map(r=>r.reader+' '+r.state).join(' / ')));
  if (target.support.some(id => active.support.includes(id))) {
    card.append(el('p','Shared ink · repeated exposure','note'));
  } else if (target.group && active.group === target.group) {
    card.append(el('p','Linked group · independence uncertain','note'));
  }
  if (scan.preview) {
    const {root,group} = scene(scan,target.context,to ?? 0,false);
    group.append(outline(target,'target'));
    const a = anchor('',recordURL(target,to));
    a.append(root);
    a.className = 'context';
    card.append(a);
  }
  card.append(el('p','Yale '+scan.image_id+' · '+coords(target.box)));
  if (target.uncertainty.length) card.append(el('p',target.uncertainty.join(' · ')));
  if (e.score != null) card.append(el('p','Retrieval score '+e.score));
  if (e.detail) card.append(el('p',e.detail));
  if (scan.original) card.append(local('Source file',scan.original));
  return card;
}
function list(parent,items,make) {
  let index = 0;
  const more = el('button');
  function page() {
    more.remove();
    const end = Math.min(index+20,items.length);
    while (index < end) parent.append(make(items[index++]));
    if (index < items.length) {
      more.textContent = 'Show more · '+(items.length-index)+' remaining';
      parent.append(more);
    }
  }
  more.onclick = page;
  page();
}
function evidence(polygon) {
  const section = $('evidence');
  section.replaceChildren();
  pointer = null;
  $('transformed').replaceChildren();
  if (active) {
    section.append(el('h3','Selected record · blue outline'),describe(active));
    if (active.stored) $('transformed').append(storedPanel(active));
    const related = new Map(relations.get(active.id)?.map(([kind,id]) => [id,kind]));
    for (const id of active.parents) related.set(id,'Parent');
    for (const id of active.alternatives) related.set(id,'Alternative');
    for (const [id,label] of related) {
      const o = records.get(id);
      section.append(o ? anchor(label+' · '+id,recordURL(o)) : el('p',label+' · '+id+' (unavailable)'));
    }
    const items = links.get(active.id) || [];
    section.append(el('h3',(active.site ? 'Directed field controls' : 'Comparisons for '+active.id)+' · '+items.length));
    if (items.length) {
      section.append(el('p','Each comparison uses the full named record and its recorded turn. Incoming links show the other query. Repeated views may show the same ink.'));
      list(section,items,comparison);
    } else section.append(el('p',active.site ? 'No directed absence controls for this site.' :
      current.retrieval ? 'Select a span or window for similar forms.' : 'No local comparison index for this scan yet.'));
  }
  const localRecords = (byScan.get(current.scan)||[]).filter(o => o !== active && overlaps(polygon,o))
    .sort((a,b) => Number(!!b.site)-Number(!!a.site));
  section.append(el('h3',(active ? 'Other locations' : 'Locations')+' in area · '+localRecords.length));
  if (localRecords.length) {
    section.append(el('p','Overlapping boxes and estimated bands. Views can share ink. Open a record to inspect its evidence.'));
    list(section,localRecords,describe);
  } else section.append(el('p',current.preview ? 'No further indexed regions here. This does not establish a blank surface.' :
    'No location or comparison data released for this scan. This says nothing about the presence of writing.'));
}

function readPick(params) {
  if (!params.has('pick')) return null;
  try {
    const p = JSON.parse(params.get('pick'));
    if (Array.isArray(p) && p.length>=3 && p.length<=8 &&
        p.every(pt => Array.isArray(pt) && pt.length===2 && pt.every(Number.isFinite))) {
      const clipped = clip(p,frame(current));
      if (area(clipped)>1e-7) return clipped;
    }
  } catch { /* Invalid local bookmark */ }
  return null;
}
function render() {
  const params = new URLSearchParams(location.hash.slice(1));
  current = scans.get(+params.get('scan')) || data.scans[0];
  active = records.get(params.get('id'));
  if (active?.scan !== current.scan) active = null;
  const index = data.scans.indexOf(current);
  for (const [key,offset] of [['prev',-1],['next',1]]) {
    const s = data.scans[index+offset];
    if (s) $(key).href = href(s.scan); else $(key).removeAttribute('href');
  }
  markCurrent(true);
  $('identity').textContent = 'Scan '+number(current.scan)+' / Yale '+current.image_id+' / '+current.split;
  $('heading').textContent = current.label;
  const panel = current.panels.find(p => p.panel === params.get('panel'));
  const picked = readPick(params);
  const invalid = (params.has('id') && !active) || (params.has('scan') && current.scan!==+params.get('scan')) ||
    (params.has('panel') && !panel) || (params.has('pick') && !picked);
  if (invalid) {
    $('notice').textContent = 'Location unavailable in this release. Check the displayed scan before using it.';
  } else if (!current.preview) {
    $('notice').textContent = 'Navigation outlines only. '+(current.split === 'reserve' ?
      'Reserve images are withheld from this build.' : 'Awaiting the development image release.');
  } else $('notice').textContent = '';
  $('survey').hidden = !current.method;
  $('survey').querySelector('p').textContent = [current.method,current.duplicate].filter(Boolean).join(' · ');
  $('notice').hidden = !$('notice').textContent;
  $('panel').replaceChildren(new Option('All panels',''));
  for (const p of current.panels) $('panel').add(new Option(p.panel,p.panel));
  $('panel').value = panel?.panel || '';
  selected = picked || (panel ? corners(panel.box) : active ? corners(active.box) : null);
  const polygon = selected || corners(frame(current));
  zoom = params.get('fit') ?? (panel ? '1' : null);
  angle = +(params.get('turn') ?? (active?.stored?.kind==='ring' ? 0 : active?.angles[0]) ?? 0);
  if (!Number.isFinite(angle)) angle = 0;
  $('angle').value = angle;
  $('overlay').disabled = !current.preview;

  $('focus').disabled = !selected;
  $('size').textContent = current.width+' × '+current.height+' px';
  $('pixel').textContent = 'Source pixels';
  $('source').replaceChildren();
  if (current.original) $('source').append(local('Open original TIFF',current.original));
  if (current.overlay) $('source').append(local('Labelled overview',current.overlay));
  if (active) $('source').append(anchor('Source context',recordURL(active,0)));
  $('source').append(anchor('Link to this view',location.hash || href(current.scan)));
  $('extent').textContent = coords(bounds(polygon));
  $('selection').replaceChildren(el('p',picked || panel ? 'Enclosing box · red selection' : active?.stored?.kind==='ring' ? 'Navigation box · estimated band in blue' : active ? 'Record box · blue outline' : 'Full frame'));
  if (selected) {
    const details = el('details');
    details.append(el('summary','Source vertices'),el('p',polygon.map(p => p.map(fmt).join(', ')).join('  ·  ')));
    $('selection').append(details,anchor('Clear selection',href(current.scan,{turn:angle})));
  }
  $('selection').append(el('p','Panels here · '+(current.panels.filter(p => matches(polygon,p.box)).map(p => p.panel).join(' / ') || 'outside navigation areas')));
  if (picked && active) $('selection').append(el('p','Red marks the new selection. Comparisons below still belong to the blue record.','note'));
  if (!active && !current.preview) $('selection').append(el('p','Orientation not released.'));
  scope(polygon);
  retrievalSummary();
  evidence(polygon);
  surface();
  showValidation(params,polygon);
  detailLayer(params,polygon);
  $('evidence').parentElement.scrollTop = 0;
}
$('stage').textContent = data.stage;
$('totals').textContent = scans.size+' scans   /   '+data.scans.reduce((n,s) => n+s.panels.length,0)+' areas   /   '+records.size+' records';
for (const state of states) {
  $('legend').append(badge(state));
  $('state').add(new Option(state,state));
}
$('search').oninput = $('state').onchange = $('split').onchange = filter;
$('reset').onclick = () => { $('search').value = $('state').value = $('split').value = ''; filter(); };
$('panel').onchange = () => { location.hash = href(current.scan,{panel:$('panel').value || null,turn:angle}); };
$('frame').onclick = () => navigate({fit:'frame'});
$('focus').onclick = () => navigate({fit:1});
$('angle').onchange = () => navigate({turn:$('angle').value || 0});
$('zero').onclick = () => navigate({turn:0});
$('layer').onchange = () => {
  catalogue = data.scans.map(makeTile);
  $('overlay').checked = true;
  filter();
  render();
};
$('overlay').onchange = () => {
  surface();
  detailLayer(new URLSearchParams(location.hash.slice(1)),selected || corners(frame(current)));
};
setupRetrieval();
setupValidation();
window.onhashchange = render;
filter();
render();

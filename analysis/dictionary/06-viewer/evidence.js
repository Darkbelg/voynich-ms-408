'use strict';
// Load local classic scripts one scan at a time. Each writes only to its
// own script element, so a late load cannot replace a different scan.
let previousScan, pendingDetails;
function loadDetails(scan) {
  if (scan===previousScan) return pendingDetails;
  previousScan = scan;
  pendingDetails = localPayload(scan,scan.details);
  return pendingDetails;
}
function localPayload(scan,path) {
  return new Promise((resolve,reject) => {
    const script = el('script');
    script.src = path;
    script.onload = () => {
      script.remove();
      if (script.payload?.scan === scan.scan) resolve(script.payload);
      else reject(Error('Unexpected scan in local detail file.'));
    };
    script.onerror = () => {
      script.remove();
      reject(Error('Could not open '+path));
    };
    document.head.append(script);
  });
}

function disclosure(title) {
  const d = el('details');
  d.append(el('summary',title));
  return d;
}
function visibilityNote(parent,id) {
  for (const w of data.visibilityWarnings?.[id] || []) {
    const o = records.get(w.obscured);
    const note = el('p','Box intersects obscured ink at '+coords(w.overlap)+'. Check the underlying strokes separately. ','note');
    note.append(anchor('Inspect '+o.id,href(o.scan,{id:o.id,pick:JSON.stringify(corners(w.overlap)),fit:1})));
    parent.append(note);
  }
}
function visibilityEvidence(parent,o) {
  const notes = o.visibilityNotes;
  if (!notes) return;
  const d = disclosure('Visibility review · two accounts');
  d.open = true;
  d.append(local('Source context '+coords(notes.box),notes.path),
    el('p','Coordinates below are local to this context. Add '+notes.box.slice(0,2).join(', ')+' to return to the scan. Separate from paired field coverage.'));
  for (const r of notes.readers) {
    d.append(local(r.reader,'../02-components/extension/'+r.reader+'.tsv'),el('p',r.description),el('p',r.limit));
  }
  parent.append(d);
}
function sharedExposure(host,polygon) {
  const seen = new Set();
  for (const f of data.exposures || []) {
    const key = f.physical_context;
    if (seen.has(key) || !(f.combined_references.includes(active?.id) || (current.scan===f.scan && matches(polygon,f.box)))) continue;
    seen.add(key);
    const d = disclosure(key+' · repeated exposure');
    d.append(el('p','The boxes include context. Count the shared strokes once.'),
      local('Comparison plate',f.plate), ' · ',local('Overlap review','../01-orientation/all/overlap.md'));
    for (const id of f.combined_references) d.append(' ',anchor(id,recordURL(records.get(id))));
    for (const r of data.exposures.filter(r=>r.physical_context===key)) {
      d.append(el('p',r.note),anchor(r.panel+' · '+r.local_role+' '+coords(r.box),
        href(r.scan,{pick:JSON.stringify(corners(r.box)),fit:1,turn:r.ccw})));
    }
    host.append(d);
  }
}
function fieldNotes(article,o) {
  visibilityNote(article,o.id);
  const site = o.site;
  const labels = site.observations.map(r => r.reader+' · '+r.state+' / '+r.contact);
  article.append(el('strong',site.feature),el('p',labels.join('   ·   ')));
  if (o!==active) return;
  article.append(local('Sheet '+site.sheet+' · slot '+site.slot,site.sheetPath));
  if (!o.parents.length) article.append(anchor('Return to frame',href(o.scan)));
  for (const r of site.observations) {
    const note = el('div',null,'field');
    note.append(el('strong',r.reader+' · '+r.state+' / '+r.contact),el('p',r.description),el('p',r.alternative));
    if (r.slants.length) note.append(el('p','Possible slant counts · '+r.slants.join(' or ')));
    if (r.gap_px) note.append(el('p','Estimated gap · '+r.gap_px.join('–')+' px'));
    if (Object.keys(r.points).length) note.append(el('p',JSON.stringify(r.points)));
    article.append(note);
  }
  if (site.measurements || site.diagnostics) {
    const d = disclosure('Measurement details');
    d.append(el('p','Contrast settings and cuts can change which traces connect. Filter responses alone do not establish contact.'),
      el('pre',JSON.stringify({probes:site.probes, measurements:site.measurements,diagnostics:site.diagnostics},null,1)));
    article.append(d);
  }
}

function measurementURL(o,id,trace=false) {
  return href(o.scan,{id:o.id,turn:o.stored.kind==='ring' ? 0 : o.angles[0],
    [trace?'trace':'span']:id,spiral:id.includes('-spiral-') ? 1 : null});
}
function focusBox(box,label) {
  const a = el('button',label);
  a.onclick = () => navigate({pick:JSON.stringify(corners(box)),fit:1});
  return a;
}
function unionBox(parts) {
  return bounds(parts.flatMap(p => corners(p.box)));
}
function sourceAndView(box,viewBox) {
  $('surface').querySelector('svg > g')?.append(rect(box,'glyphBox'));
  const root = $('transformed').querySelector('.strip svg');
  if (viewBox && root) root.append(rect(viewBox,'glyphBox'));
}
function picker(name,items,index,select) {
  const p = el('select');
  p.setAttribute('aria-label',name);
  items.forEach((text,i) => p.add(new Option(text,i)));
  p.selectedIndex = index;
  p.onchange = () => select(p.selectedIndex);
  return p;
}
function windowNotes(parent,rows,id) {
  if (!rows.length) return;
  const d = disclosure('Trace windows · '+rows.length);
  d.open = !!id;
  d.append(el('p','Enclosing boxes can include padding, adjacent ink or a drawing. Windows overlap across fits. No independent occurrence count.'));
  const selected = rows.findIndex(t => t.id===id);
  if (id && selected<0) d.append(el('p','Window unavailable for this parent.','note'));
  d.append(picker('Trace window',['Select a window',...rows.map(t => t.id+' · '+t.status+(data.visibilityWarnings?.[t.id]?' · obscured overlap':''))],selected+1,
    i => navigate({trace:i ? rows[i-1].id : null,span:null,spiral:null,interval:null,pick:null,fit:null,extra:null})));
  if (selected>=0) {
    const t = rows[selected];
    sourceAndView(t.box,t.view);
    visibilityNote(d,t.id);
    d.append(el('p',t.id+' · '+t.status+' · '+turn(t.ccw)),el('p','Source '+coords(t.box)+' · view '+coords(t.view)),
      focusBox(t.box,'Fit window'),el('p','Local contrast counts · at least 6 / 18 / 36 grey levels'),
      el('strong',[t.counts.weak,t.counts.middle,t.counts.strong].join(' / ')),
      el('p',Object.entries(t.counts).slice(3).map(([k,v])=>k.replaceAll('_',' ')+' '+v).join(' · ')),
      local('Filter definitions','../02-components/interface.md'));
  }
  parent.append(d);
}
function readerIntervals(parent,o) {
  if (!o.intervals) return;
  const d = disclosure('Reader intervals · '+o.intervals.length);
  d.append(el('p','Separate measurement bands. Edges in each reader’s plane, lengths in source pixels.'));
  if (current.split==='reserve') d.append(el('p','Post-scoring reader measurements. These do not change the validation results.'));
  for (const r of o.intervals) {
    const note = el('div',null,'field');
    note.append(local('Reader '+r.reader,r.readerPath),
      el('p',r.plane+' band '+coords(r.band)+' · edges '+coords(r.edges)),
      el('p',r.columns+' columns · '+r.source_arc+' px · '+coords(r.box)));
    if (r.uncertain_colour_edge) note.append(el('p','Uncertain colour edge · measured up to or through colour.','note'));
    const a = el('button','Locate interval');
    a.onclick = () => navigate({pick:JSON.stringify(corners(r.box)),fit:1,spiral:r.plane==='spiral'?1:null,
      interval:r.id,trace:null,span:null});
    note.append(a);
    d.append(note);
    if (new URLSearchParams(location.hash.slice(1)).get('interval')===r.id) {
      d.open = true;
      if (r.plane!=='source') sourceAndView(r.box,[r.edges[0],r.band[0],r.edges[1],r.band[1]]);
      note.classList.add('context');
    }
  }
  parent.append(d);
}

const profiles = ['high','low','thin','faint','wide','narrow'];
function profileDiagram(line,parts) {
  const d = disclosure('Core and six alternative profiles');
  d.open = true;
  const ranges = [line.body.map(p => p.u),...profiles.map(key => line.profiles[key])];
  // Use two local ranges at a closed seam, instead of squeezing the whole ring.
  const extent = line.path.at(-1)[0];
  const starts = parts.map(p=>p.u[0]);
  const wrap = starts.findIndex((v,i)=>i && v<starts[i-1]);
  const windows = wrap<0 ? [parts] : [parts.slice(0,wrap),parts.slice(wrap)];
  for (const group of windows) {
    const l = Math.max(line.path[0][0],group[0].u[0]-24);
    const r = Math.min(extent,group.at(-1).u[1]+24);
    const pos = u => 54+222*(u-l)/(r-l);
    const g = svg('svg',{viewBox:'0 0 280 88',class:'profile','aria-label':'Profile intervals at '+l+' to '+r});
    for (const p of group) g.append(svg('rect',{x:pos(p.u[0]),y:0,width:pos(p.u[1])-pos(p.u[0]),height:88,fill:'#f7d8a5'}));
    ranges.forEach((ranges,i) => {
      const label = svg('text',{x:3,y:i*12+10,'font-size':10,fill:'#283f42'});
      label.textContent = ['core',...profiles][i];
      g.append(label);
      for (const [a,b] of ranges) if (a<r && b>l)
        g.append(svg('rect',{x:pos(Math.max(l,a)),y:3+i*12,width:pos(Math.min(r,b))-pos(Math.max(l,a)),height:6,fill:'#086762'}));
    });
    d.append(el('p','Trimmed columns '+coords([l,r])+' · selected runs shaded'),g);
  }
  d.append(el('p','High and low use adjacent bands. Thin needs one core pixel. Faint lowers contrast. Wide and narrow change band height.'),
    local('Method and limits','../03-boundaries/interface.md'));
  return d;
}
function markRuns(r,l,parts) {
  const root = $('transformed').querySelector('.strip svg');
  if (!root) return;
  const points = l.path.map(([u,v])=>[u+r.u_trim,v]);
  root.append(svg('polyline',{points:polygonText(points),class:'guide'}));
  for (const part of parts) {
    sourceAndView(part.box);
    const [a,b] = part.u;
    const vertices = [a,...l.path.map(p=>p[0]).filter(u => u>a && u<b),b].map(u => {
      const i = l.path.findIndex(([x],j) => j>0 && x>=u);
      const [x,y] = l.path[i-1], [xx,yy] = l.path[i];
      return [u+r.u_trim,y+(yy-y)*(u-x)/(xx-x)];
    });
    const band = [...vertices.map(([x,y])=>[x,y-12]),...vertices.reverse().map(([x,y])=>[x,y+12])];
    root.append(svg('polygon',{points:polygonText(band),class:'glyphBox'}));
  }
}
function guideControls(parent,r,requested) {
  const lines = r.lines;
  const parsed = requested?.match(/^(.+)@(\d+)\+(\d+)$/);
  let line = lines.find(l=>l.id===(parsed?.[1] || requested));
  let start = parsed && line ? line.body.findIndex(p=>p.u[0]===Number(parsed[2])) : 0;
  let size = parsed ? Number(parsed[3]) : 1;
  if (requested && (!line || start<0 || size<1 || size>line.body.length ||
      ((!line.closed || size===line.body.length) && start+size>line.body.length))) {
    parent.append(el('p','That extent is unavailable on this guide.','note'));
    return;
  }
  const go = (l,i,n) => navigate({span:l.id+'@'+l.body[i].u[0]+'+'+n,trace:null,interval:null,pick:null,fit:null,extra:null});
  const options = ['Choose a proposed guide',...lines.map(l => l.id+' · '+l.body.length+' runs'+(l.closed?' · closed':''))];
  parent.append(picker('Proposed guide',options,lines.indexOf(line)+1,
    i=>i ? go(lines[i-1],0,1) : navigate({span:null})));
  if (!line) return;
  const n = line.body.length;
  const limit = line.closed ? (start===0 ? n : n-1) : n-start;
  const parts = Array.from({length:size},(_,i) => line.body[(start+i)%n]);
  const key = line.id+'@'+parts[0].u[0]+'+'+size;
  const info = el('div',null,'context');
  info.append(el('strong',key),el('p',line.closed?'Closed guide · one revolution':'Open guide · no wrap'),
    el('p','Guide anchors '+line.path[0].join(', ')+' → '+line.path.at(-1).join(', ')+' · trim '+r.u_trim+' · parent offset '+r.u_parent));
  info.append(picker('Starting run',line.body.map((p,i)=>(i+1)+' · '+coords(p.u)),start,i=>go(line,i,1)));
  const controls = el('div',null,'row');
  const input = el('input');
  input.type = 'number';
  input.min = 1; input.max = limit; input.value = size;
  input.setAttribute('aria-label','Number of consecutive runs');
  const apply = el('button','Group');
  apply.onclick = () => { if (input.reportValidity() && input.value) go(line,start,+input.value); };
  controls.append('Runs',input,apply,focusBox(unionBox(parts),'Fit source'));
  info.append(controls,el('p','Source '+coords(unionBox(parts))+' · core boxes only'));
  parent.append(info);
  markRuns(r,line,parts);
  const flags = new Set(parts.flatMap(p=>p.flags));
  if (r.duplicate || r.repeat_of || r.kind==='spiral') flags.add('alternate exposure or fit');
  if (r.interruption) flags.add('inspect surrounding ink');
  if (r.state==='obscured') flags.add('obscured · underlying contact unknown');
  else if (r.state!=='inspected') flags.add('orientation uncertain');
  if (flags.has('occlusion-risk')) {
    for (const [id,box] of Object.entries(r.obscured_sites)) {
      if (parts.some(p=>matches(corners(p.box),box))) parent.append(anchor('Inspect obscured area · '+id,recordURL(records.get(id))));
    }
  }
  if (r.id==='b-s020-006' && parts.some(p=>p.components.includes(2403))) flags.add('illustration · leaf crossing');
  for (const p of parts) {
    for (const id of p.overlaps) flags.add('overlaps '+id);
    for (const c of p.components) if (r.cross[c]) flags.add('component '+c+' spans '+r.cross[c].join(', '));
  }
  if (flags.size) parent.append(el('p',[...flags].join(' · '),'note'));
  const runs = el('div',null,'runs');
  parts.forEach((p,j) => {
    const i = (start+j)%n;
    runs.append(anchor('Separate '+coords(p.u),measurementURL(active,line.id+'@'+p.u[0]+'+1')),
      el('p','Mask IDs '+(p.components.join(', ')||'none')+' · '+coords(p.box)));
    const gap = line.between[i];
    if (!gap || (j===size-1 && size>1 && !(line.closed && size===n))) return;
    const next = line.body[(i+1)%n];
    if (gap.gap>45) runs.append(el('p','Long interval · inspect context','note'));
    const label = j===size-1 && size===1 ? 'Following gap' : 'Gap';
    runs.append(el('strong',label+' '+gap.gap+' px'+(i===n-1?' · seam':'')),
      el('p','Shared mask IDs '+(gap.shared.join(', ')||'none')+' · occupied columns '+profiles.map((k,j)=>k+' '+gap.cover[j]).join(', ')));
    if (size===1 && n>1) {
      if (limit>=2) runs.append(anchor('Join next',measurementURL(active,line.id+'@'+p.u[0]+'+2')));
      runs.append(anchor('Next alone',measurementURL(active,line.id+'@'+next.u[0]+'+1')));
    }
  });
  parent.append(runs,profileDiagram(line,parts),el('p','Projected openings and mask links leave the division open. Guide order is display order only.'));
}

function nearby(parent,chunk,poly) {
  if (chunk.index) return nearbyMeasurements(parent,chunk,poly);
  const rows = [];
  for (const r of Object.values(chunk.boundaries||{})) {
    if (!matches(poly,r.box)) continue;
    for (const line of r.lines) for (const part of line.body) {
      if (matches(poly,part.box)) rows.push([r.parent_ids[0],line.id+'@'+part.u[0]+'+1',false]);
    }
  }
  for (const [id,traces] of Object.entries(chunk.traces||{})) {
    if (matches(poly,records.get(id).box)) for (const t of traces)
      if (matches(poly,t.box)) rows.push([id,t.id,true]);
  }
  const d = disclosure('Nearby runs and windows · '+rows.length);
  d.append(el('p','Enclosing source boxes overlap your selection. Inspect the strip for precise membership. Includes alternate fits and repeats.'));
  list(d,rows,([id,key,t])=>anchor(key+(data.visibilityWarnings?.[key]?' · obscured overlap':''),measurementURL(records.get(id),key,t)));
  parent.append(d);
}
async function detailLayer(params,polygon) {
  const area = $('detail');
  area.replaceChildren();
  $('retrieval').replaceChildren();
  if (!current.details) return;
  if ((active?.companion && params.has('companion')) || (active?.stored?.arc && params.has('revolution'))) {
    area.append(el('p','Restore the primary view to inspect its guide coordinates.'));
    return;
  }
  const mount = el('div');
  area.append(mount);

  const showSpiral = active?.spiral && params.has('spiral');
  const summary = active?.boundary;
  if (!active && !selected) {
    const regions = (byScan.get(current.scan)||[]).filter(o=>o.boundary);
    mount.append(el('h3','Boundary work'),el('p',regions.length ?
      'Unresolved automatic guides within '+regions.length+' layout records. No systematic search outside those views.' :
      'No released passage. Boundary work unexamined.'),el('p','Select an area for runs and trace windows. Open a layout record to compare divisions.'));
    return;
  }
  try {
    const chunk = await loadDetails(current);
    if (!mount.isConnected) return;
    if (params.has('pick') || params.has('panel')) nearby(mount,chunk,polygon);
    if (chunk.index) retrievalDetails(chunk,params);
    if (!summary) return;
    const r = chunk.boundaries[showSpiral ? 'b-s158-022-spiral' : summary.record];
    if (r.reference_blocks) {
      mount.append(el('p','Shared ink · check all reference blocks, including the lower ends.','note'));
      for (const id of r.reference_blocks) mount.append(anchor(id,recordURL(records.get(id))),' ');
    }
    mount.append(el('h3','Possible divisions · '+summary.state),
      el('p',r.lines.length+' automatic guides · '+r.outside+' of '+r.dark_pixels+' strong mask samples outside the runs.'));
    if (r.repeat_of || r.duplicate || active.repeats.length) mount.append(el('p','Possible shared ink. Do not treat this view as independent.','note'));
    if (showSpiral) mount.append(el('p','Alternative spiral fit over the same ink.','note'));
    if (active.review) {
      const review = active.review;
      mount.append(el('strong','No qualifying guide'),el('p',review.note));
      if (review.probes.length) {
        mount.append(el('p','Exploratory view box '+coords(review.view_box)));
        for (const p of review.probes) mount.append(el('p','Minimum '+p.minimum+' · '+p.spans.map(coords).join(' ')+' · gaps '+p.gaps.join(', ')));
      }
    }
    readerIntervals(mount,active);
    if (r.lines.length) guideControls(mount,r,params.get('span')?.replace(' ','+'));
    if (!showSpiral) windowNotes(mount,chunk.traces[active.id]||[],params.get('trace'));
    mount.append(el('p','Overlapping guides and measurement windows are proposals. No systematic close review outside recorded sites and intervals.'));
  } catch (e) {
    mount.append(el('p','Evidence unavailable. '+e.message,'note'));
    console.error(e);
  }
}

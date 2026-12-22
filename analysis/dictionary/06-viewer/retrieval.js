'use strict';

const panelEntries = new Map(), savedQueries = new Map(), incomingHits = new Map();
const readerIntervalsByID = new Map(), localHits = new Map(), localIncoming = new Map();

function setupRetrieval() {
  if (!data.queries) return;
  for (const o of data.panels) panelEntries.set(o.id,o);
  for (const o of records.values()) {
    if (o.retrieval) panelEntries.set(o.id,o.retrieval);
    for (const item of o.intervals || []) readerIntervalsByID.set(item.id,item);
  }
  for (const q of data.queries) {
    add(savedQueries,q.query_id,q);
    for (const hit of q.hits) add(incomingHits,hit.id,{q,hit});
  }
  const highlights = $('examples');
  highlights.hidden = false;
  highlights.append(el('small','Reviewed comparisons'));
  for (const [label,id] of [['6v · tall pair','b-s014-001-0-116@58+3'],['28r · low bar','b-s055-001-0-268@35+3'],['4v · after scoring','b-s010-001-0-340@28+3']])
    highlights.append(anchor(label,indexURL(id)));
}

function indexURL(key,extra=0) {
  const close = readerIntervalsByID.get(key);
  if (close) return href(close.scan,{id:close.parent_ids[0],interval:key,spiral:close.plane==='spiral'?1:null,
    pick:JSON.stringify(corners(close.box)),fit:1});
  if (records.has(key)) return recordURL(records.get(key));
  const owner = records.get(key.match(/^(?:b|t02)-(s\d+-\d+)-/)[1]);
  return measurementURL(owner,key,key.startsWith('t02-'))+(extra ? '&extra='+extra : '');
}
function retrievalSummary() {
  if (!current.retrieval) return;
  const {coverage:c,losses:l} = current.retrieval;
  const d = disclosure('Scan index · '+l.ranked_pool.toLocaleString()+' eligible targets');
  d.className = 'ledger';
  d.append(el('p',c.total.toLocaleString()+' overlapping measurements, including excluded proposals. No count of distinct forms.'),
    el('p','Cells '+(c.scale_cell||0)+' · sites '+(c.scale_site||0)+' · single runs '+(c.scale_1||0)+' · pairs '+(c.scale_2||0)+' · triples '+(c.scale_3||0)));
  const reasons = Object.entries(c).filter(([k])=>!['scan','image_id','views','outside','guides','total','available'].includes(k) && !k.startsWith('scale_'));
  if (reasons.length) d.append(el('p','Initial exclusions · '+reasons.map(([k,v])=>k+' '+v).join(' · ')));
  if (Object.keys(l.padding).length) d.append(el('p','White margin exclusions by scale · '+Object.entries(l.padding).map(([k,v])=>k+' × '+v).join(' · ')));
  d.append(el('p','Drag over the page to find indexed extents, then open a record for comparisons.'));
  $('coverage').append(d);
}

function nearbyMeasurements(parent,chunk,poly) {
  const groups = new Map();
  for (const [key,r] of Object.entries(chunk.index)) {
    if (!matches(poly,r.box)) continue;
    const label = savedQueries.has(key) || incomingHits.has(key) ? 'Saved comparisons' :
      r.block ? 'Excluded targets' : ({1:'Single runs',2:'Pairs',3:'Triples',cell:'Trace windows'})[r.scale];
    add(groups,label,key);
  }
  const d = disclosure('Nearby runs and windows · '+[...groups.values()].reduce((v,g)=>v+g.length,0));
  d.classList.add('catalogueLinks');
  d.append(el('p','Overlapping source boxes. Choose an extent to compare its stored window. Core boxes need not include all the ink used.'));
  for (const label of ['Saved comparisons','Single runs','Pairs','Triples','Trace windows','Excluded targets']) {
    const ids = groups.get(label);
    if (!ids) continue;
    const sub = disclosure(label+' · '+ids.length);
    list(sub,ids,id=>anchor(id+(data.visibilityWarnings?.[id]?' · obscured overlap':'')+(chunk.index[id].block?' · '+chunk.index[id].block:''),indexURL(id)));
    d.append(sub);
  }
  parent.append(d);
}

function intersections(parent,chunk,id) {
  const refs = chunk.joins[id];
  if (!refs) return;
  const other = [...refs.evidence,...refs.cells,...refs.runs];
  const d = disclosure('Overlapping evidence · '+other.length);
  d.append(el('p','Source box intersections only. Check whether the same strokes are involved.'));
  list(d,other,k => anchor(k,indexURL(k)));
  parent.append(d);
}

function featureOutline(row) {
  if (row.scale==='site') return;
  const root = $('transformed').querySelector('.strip svg');
  if (!root) return;
  const [u,v,r,b] = row.rect;
  const width = root.viewBox.baseVal.width;
  root.append(rect([u,v,Math.min(width,r),b],'searchWindow'));
  if (r>width && active.stored.kind==='ring') {
    const restart = 2*active.stored.overlap;
    root.append(rect([restart,v,restart+r-width,b],'searchWindow'));
  }
}

function exactContext(target,extra=0) {
  // For a curved view the local tangent is metadata only. The actual
  // comparison used the unrolled strip. Leave the source crop unturned.
  const scan = scans.get(target.scan);
  const parent = records.get(target.parents[0]);
  const curved = target.scale!=='site' && parent?.stored?.kind==='ring';
  const display = curved ? 0 : (target.angles[0]??0)+extra;
  const {root,group} = scene(scan,target.context,display,false);
  group.append(rect(target.box,'target'));
  const a = anchor('',indexURL(target.id,extra));
  a.className = 'context';
  a.append(root);
  return a;
}
// The feature footprint differs from the original core box. Crop in
// the stored image plane and rotate that plane for an additional turn.
function comparisonPatch(parent,row,extra,spiral=false) {
  const viewData = spiral ? data.spiral : parent.stored.arc || parent.stored;
  const [u,v,r,b] = row.rect;
  if (r>viewData.width) return el('p','Window crosses the stored flank. Inspect its two ends on the strip.');
  const transform = view(row.rect,extra);
  const root = svg('svg',{viewBox:[0,0,transform.width,transform.height].join(' '),class:'footprint',
    'aria-label':'Comparison window with '+extra+'° extra turn'});
  const g = svg('g',{transform:'matrix('+transform.matrix.join(' ')+')'});
  const crop = svg('svg',{x:u,y:v,width:r-u,height:b-v,overflow:'hidden'});
  const image = svg('image',{href:viewData.path,x:-u,y:-v,width:viewData.width,height:viewData.height});
  image.onerror = () => root.replaceWith(el('p','Local view unavailable.','note'));
  crop.append(image);
  g.append(crop);
  root.append(g);
  return root;
}

function comparisonPhase(q) {
  return q.live ? 'Exploratory browser search · combined index' :
    q.phase==='post-scoring' ? 'Saved after scoring · combined index' : 'Frozen results · development index';
}
function resultCard(q,hit,incoming=false) {
  const other = incoming ? panelEntries.get(q.query_id) || q.endpoint : panelEntries.get(hit.id) || hit.endpoint;
  const card = el('article');
  const otherTurn = incoming ? q.turn : 0;
  if (incoming) card.append(el('p',comparisonPhase(q)));
  card.append(el('strong','#'+hit.rank+' · '+hit.status,'status'),el('p',hit.detail),
    anchor(number(other.scan)+' / '+other.panel+' · '+other.id,indexURL(other.id,otherTurn)),
    exactContext(other,otherTurn),el('p','Source '+coords(other.box)+' · Yale '+other.image_id),
    el('p','Score '+hit.score+' · cosine '+hit.cosine+' · '+turn(incoming ? q.query_angle : hit.angle)));
  visibilityNote(card,other.id);
  if (other.scale!=='site') card.append(comparisonPatch(records.get(other.parents[0]),other,otherTurn));
  if (other.uncertainty.length) card.append(el('p',other.uncertainty.join(' · ')));
  for (const path of hit.notes || []) {
    const reader = path.match(/reader-(.)/)[1].toUpperCase();
    card.append(local('Reader '+reader,'../04-families/all/'+path));
  }
  card.append(local('Original TIFF',scans.get(other.scan).original));
  const info = disclosure('Window and differences');
  info.append(el('p','Window '+coords(other.rect)+' · '+other.basis),el('p',other.orientation_alternative));
  if (other.gaps?.length) info.append(el('p','Gaps in source px · '+other.gaps.map(g=>g.gap).join(' / ')));
  if (!q.live) info.append(el('p','16 × 16 grid only · column, row, excess'),
    el('p','Query '+(hit.query_excess?.join(', ') || 'none')+' · target '+(hit.hit_excess?.join(', ') || 'none')));
  card.append(info);
  return card;
}
function printResults(parent,q) {
  parent.append(el('p',comparisonPhase(q)+' · '+turn(q.query_angle)+' · extra turn '+q.turn+'°','resultsLabel'));
  if (!q.live && q.query_id.startsWith('b-s010-001-0-340@28+')) {
    const note = el('div',null,'note');
    note.append(el('p','Selected after scoring. The shorter cuts and the three-run window lead to different neighbours. These local comparisons do not extend the validation test.'),
      anchor('Whole-area miss on 4v',href(10,{id:'s010-001',check:'853250'})),' · ',
      local('Context sheet','../04-families/all/context10.png'),' · ',local('Reader comparison','../04-families/after-observations.md'));
    parent.append(note);
  }
  if (q.status==='withheld') {
    parent.append(el('p','Withheld · No suggestions released for this field. Check the two reader accounts and orientation below.','note'));
    return;
  }
  if (q.exclusions?.length) {
    const d = disclosure('Group exclusions · '+q.exclusions.length);
    for (const item of q.exclusions) d.append(anchor(item.id,indexURL(item.id)),el('p',item.reason+' · against '+item.against));
    parent.append(d);
  }
  if (!q.hits.length) parent.append(el('p','No eligible target for this query.'));
  for (const hit of q.hits) parent.append(resultCard(q,hit));
}

function retrievalDetails(chunk,params) {
  const mount = $('retrieval');
  const key = params.get('interval') || (active?.site ? active.id : params.get('span')?.replace(' ','+') || params.get('trace'));
  if (!key) return;
  const row = chunk.index[key];
  if (!row) {
    if (readerIntervalsByID.has(key)) intersections(mount,chunk,key);
    else if (/@\d+\+\d+$/.test(key)) mount.append(el('p','No index entry. Only single runs, pairs and triples are indexed.'));
    return;
  }
  if (row.parent!==active?.id && active?.id!==key && !(active?.spiral && key.includes('-spiral-'))) return;
  const panel = panelEntries.get(key);
  const queries = savedQueries.get(key) || [];
  const incoming = [...(incomingHits.get(key)||[]),...(localIncoming.get(key)||[])];
  const extra = Number(params.get('extra') || 0);
  const out = el('div',null,'output');
  mount.append(el('h3','Visual comparisons'),el('div',key,'url'),
    el('p',(row.scale==='site'?'Turned site':'Purple window')+' '+coords(row.rect)+' · '+turn(row.ccw)),
    el('p','Source '+coords(row.box)+' · '+(row.scale==='site'?'field or detail':'core or cell bounds')));
  featureOutline(row);
  if (row.scale!=='site') {
    mount.append(comparisonPatch(active,row,extra,key.includes('-spiral-')));
    if (!panel) mount.append(focusBox(row.box,'Fit source extent'));
  }
  if (row.block) mount.append(el('p','Excluded as target · '+row.block+(row.padding!=null?' · '+row.padding+' white pixels in filter area':''),'note'));
  if (row.flags.length) mount.append(el('p',row.flags.join(' · ')));
  if (row.flags.includes('obscured-footprint')) {
    mount.append(el('p','The measured patch or its 12 px contrast margin samples a region of obscured ink. Excluded as a search target.','note'));
  }
  if (panel?.alternatives.length) {
    const alts = el('div','Other divisions · ');
    for (const id of panel.alternatives) alts.append(anchor(id.split('+').at(-1)+' runs',indexURL(id)));
    mount.append(alts);
  }
  if (panel?.gaps?.length) mount.append(el('p','Projected gaps · '+panel.gaps.map(g=>g.gap+' px'+(g.shared.length?' · shared mask '+g.shared.join(', '):'')).join(' / ')));
  intersections(mount,chunk,key);
  if (incoming.length) {
    const incomingList = disclosure('Incoming comparisons · '+incoming.length);
    incomingList.classList.add('directions');
    incomingList.open = !queries.length && !params.has('extra');
    incomingList.append(el('p','Scores apply only from each listed query to this location.'));
    list(incomingList,incoming,({q,hit}) => resultCard(q,hit,true));
    mount.append(incomingList);
  }
  if (!row.block || queries.length>1) {
    const controls = el('div',null,'row');
    controls.append(el('span','Extra turn'));
    for (const a of [0,90,180,270]) {
      const frozen = queries.find(q=>q.turn===a);
      if (row.block && !frozen) continue;
      const button = el('button',a+'°'+(frozen?' · saved':''));
      button.setAttribute('aria-pressed',String(extra===a));
      button.onclick = () => navigate({extra:a});
      controls.append(button);
    }
    mount.append(controls);
  }
  mount.append(out);
  const saved = queries.find(q=>q.turn===extra);
  const localQuery = localHits.get(key+'/'+extra);
  if (saved) printResults(out,saved);
  if (saved?.status==='withheld') return;
  if (localQuery) printResults(out,localQuery);
  else if (!row.block && [0,90,180,270].includes(extra)) {
    const live = el('div');
    const search = el('button','Compare across all scans');
    search.onclick = () => browse(live,current,key,row,extra);
    live.append(search,el('p','Eligible 16 × 16 grids only. The source group is excluded. One result per other linked group. Near ties can differ from the reference calculation.'));
    out.append(live);
  } else if (!saved && queries.length) out.append(anchor('Show released turn',indexURL(key)));
}

// Live browsing is separate from the released query table. Compare the
// existing grid only, without recropping, retraining or changing exclusions.
function gridBytes(payload) {
  const raw = atob(payload.bytes);
  const bytes = new Uint8Array(raw.length);
  for (let i=0;i<raw.length;i++) bytes[i] = raw.charCodeAt(i);
  if (bytes.length!==256*payload.entries.length) throw Error('Grid length mismatch.');
  return bytes;
}
function aspect([u,v,r,b]) { return Math.log2((r-u)/(b-v)); }
function queryVector(payload,key,extra) {
  const position = payload.entries.findIndex(([id])=>id===key);
  if (position<0) throw Error('No eligible source grid.');
  const bytes = gridBytes(payload);
  let vector = bytes.slice(256*position,256*position+256);
  for (let t=0;t<extra;t+=90) {
    const next = new Uint8Array(256);
    for (let y=0;y<16;y++) for (let x=0;x<16;x++) next[16*(15-x)+y]=vector[16*y+x];
    vector = next;
  }
  return vector;
}
function bestForGroup(scan,payload,query,norm,ratio,best) {
  const grid = gridBytes(payload);
  for (let i=0;i<payload.entries.length;i++) {
    let product=0, squared=0;
    for (let j=0;j<256;j++) {
      const value = grid[i*256+j];
      product += query[j]*value;
      squared += value*value;
    }
    const entry = payload.entries[i];
    const cosine = product/(norm*Math.sqrt(squared));
    const score = Math.round(1e6*(cosine-.09*Math.abs(aspect(entry[1])-ratio)))/1e6;
    if (!best || score>best.score || (score===best.score && entry[0]<best.entry[0]))
      best = {scan,entry,score,cosine:+cosine.toFixed(6)};
  }
  return best;
}
function endpoint(scan,[id,rect,box,ccw]) {
  const parent = records.get(id.match(/^(?:b|t02)-(s\d+-\d+)-/)[1]);
  const [x,y,r,b] = box;
  return {id,rect,box,scan:scan.scan,image_id:scan.image_id,angles:[ccw],parents:[parent.id],
    panel:parent.panel,basis:parent.basis,orientation_alternative:parent.notes,uncertainty:parent.uncertainty,
    context:[Math.max(0,x-210),Math.max(0,y-155),Math.min(scan.width,r+210),Math.min(scan.height,b+155)]};
}
async function browse(out,source,key,row,extra) {
  const progress = el('p','Reading local grids…');
  const stop = el('button','Stop');
  stop.onclick = render;
  out.replaceChildren(progress,stop);
  try {
    const query = queryVector(await localPayload(source,source.grid),key,extra);
    const norm = Math.sqrt(query.reduce((s,v)=>s+v*v,0));
    const ratio = aspect(row.rect)*(extra%180 ? -1 : 1);
    const pool = data.scans.filter(s => s.grid && s.group!==source.group);
    const best = new Map();
    for (let i=0;i<pool.length;i++) {
      if (!out.isConnected) return;
      const s = pool[i];
      progress.textContent = 'Comparing local grids · '+(i+1)+' / '+pool.length+' scans';
      const payload = await localPayload(s,s.grid);
      best.set(s.group,bestForGroup(s,payload,query,norm,ratio,best.get(s.group)));
    }
    if (!out.isConnected) return;
    const winners = [...best.values()].sort((a,b)=>b.score-a.score || (a.entry[0]<b.entry[0]?-1:1)).slice(0,5);
    const q = {live:true,query_id:key,query_angle:(row.ccw+extra)%360,turn:extra,
      endpoint:endpoint(source,[key,row.rect,row.box,row.ccw]),hits:[]};
    for (const {scan,entry,score,cosine} of winners) {
      const hit = {id:entry[0],endpoint:endpoint(scan,entry),angle:entry[3],rank:q.hits.length+1,score,cosine,
        status:'unreviewed',detail:'Exploratory browser comparison only.'};
      q.hits.push(hit);
      add(localIncoming,hit.id,{q,hit});
      if (!panelEntries.has(hit.id)) panelEntries.set(hit.id,{...hit.endpoint,alternatives:[]});
    }
    localHits.set(key+'/'+extra,q);
    out.replaceChildren();
    printResults(out,q);
  } catch (e) {
    out.replaceChildren(el('p','Search incomplete. '+e.message,'note'));
  }
}

'use strict';

const auditRoot = '../05-validation/private/';
const checkRows = new Map();
const checkGroups = [];
const roles = {first:'Rank 1',second:'Rank 2',third:'Rank 3',4:'Rank 4',5:'Rank 5',
  decoy:'Decoy',half:'Half turn',repeat:'Same ink'};
const checkOrder = ['first','second','third','4','5','decoy','half','repeat'];
function checkURL(row,right=false) {
  const box = right ? row.core : row.box;
  if (row.role==='repeat') return href(right ? row.target_scan : row.scan,
    {check:row.code,pick:JSON.stringify(corners(box)),fit:1,turn:right?row.target_ccw:row.ccw});
  if (!right) return href(row.scan,{id:row.query,check:row.code});
  return indexURL(row.target,row.extra_turn)+'&check='+row.code+'&fit=1&pick='+encodeURIComponent(JSON.stringify(corners(box)));
}
function setupValidation() {
  if (!window.validation || !data.physical) return;
  for (const rows of Object.values(validation.cases)) {
    for (const r of rows) checkRows.set(r.code,r);
    checkGroups.push(rows[0]);
  }
  const host = $('checks');
  host.hidden = false;
  host.append(el('small','Whole-area test'),
    el('p','Only one supported first result in 64 queries, a folio number. No verified script recurrence.'));
  for (const [label,code] of [['4r · number','422479'],['4v · miss','853250'],['Same ink','994361']])
    host.append(anchor(label,checkURL(checkRows.get(code))));
  host.append(picker('Validation query',['Browse 64 queries and 4 repeats',...checkGroups.map(r =>
    r.query+' · '+r.panel+' · '+r.stratum+' · '+r.rule)],0,i => {
      if (i) location.hash = checkURL(checkGroups[i-1]);
    }));
  const d = disclosure('Limits and source files');
  d.append(el('p','Whole areas were compared to small windows. Two model contexts judged each pair. The ten judges used the same underlying model. No independent human confirmation.'),
    el('p','The two supported ranks came from the same query. In each tie both the first return and the decoy failed. The five quarantined cases cannot count as independent evidence.'),
    el('p','The locked tool could not generate local query extents. All 320 cell, site and one-, two- and three-run tests were unavailable. Reliability on short passages is open.'));
  for (const [title,path] of [['Scoring','../scored.md'],['Audit','release-notes.md'],['Decisions','scores.csv'],
    ['All cards','cases.md'],['Abstentions','unsupported.csv'],['Repeats','repeats.csv'],['Overlap','overlap.md']])
    d.append(local(title,auditRoot+path));
  host.append(d);
}

function caseCard(r) {
  const article = el('article');
  article.append(el('h3',r.panel+' ↔ '+r.target_panel+' · '+roles[r.role]+' · '+r.result));
  if (r.result==='unreviewed') {
    article.append(el('p','Unreviewed suggestion. No masked comparison was made.'),
      comparisonPatch(records.get(r.query),{rect:r.query_rect},0),comparisonPatch(records.get(r.parent),r,0));
  } else {
    const file = auditRoot+'cards/'+r.code;
    const link = local('',file+'.jpg');
    const img = el('img');
    img.src = link.href;
    img.alt = 'Masked comparison '+r.code+' with context';
    link.append(img);
    article.append(link,local('Left patch',file+'A.png'),' · ',local('Right patch',file+'B.png'));
  }
  $('comparisonCard').append(article);
}

function caseNotes(r) {
  caseCard(r);
  const a = el('article');
  const group = [...validation.cases[r.query]].sort((x,y) => checkOrder.indexOf(x.role)-checkOrder.indexOf(y.role));
  a.append(el('strong','Validation · '+r.query+' · '+r.result),
    picker('Return or control',group.map(item=>roles[item.role]+' · '+item.target_panel+' · '+item.result),
      group.indexOf(r),i => { location.hash = checkURL(group[i]); }),
    el('p',r.stratum+' · '+r.rule+' · '+r.group+(r.score ? ' · score '+r.score : '')),
    anchor('Query · '+r.panel,checkURL(r)),anchor('Target · '+r.target_panel,checkURL(r,true)),
    el('p','Left source '+coords(r.box)+' · '+turn(r.ccw)),
    el('p',r.target+' · right core '+coords(r.core)+' · '+turn(r.target_ccw)));
  if (r.query==='s010-001') a.append(anchor('Later local comparison · outside validation',indexURL('b-s010-001-0-340@28+3')));
  if (r.quarantine) a.append(el('p',r.quarantine,'note'));
  if (r.role==='repeat') {
    a.append(el('p','Direct consistency check. The same ink was exposed more than once. Outside retrieval.','note'));
    for (const f of validation.repeats.filter(f=>f.repeat===r.target)) {
      const box = [f.x0,f.y0,f.x1,f.y1].map(Number);
      a.append(anchor(f.panel+' · '+f.role,href(f.scan,{pick:JSON.stringify(corners(box)),turn:f.ccw,fit:1})),el('p',f.check));
    }
    const ids = {R1:['s157-005','s168-009','s170-001','s172-007'],R2:['s169-006','s168-006','s168-007','s168-008'],
      R3:['s171-001','s170-008','s170-009']}[r.target];
    a.append(el('p',r.target==='R1' ? 'Scoring used 170 as reference. The combined map links all three to 157.' :
      'The upper block anchors the link. Inspect lower ends across the other blocks.'));
    for (const id of ids) a.append(anchor(id,recordURL(records.get(id))));
    a.append(local('Context review',auditRoot+'overlap.md'));
  } else {
    a.append(el('p','Measured patches in stored views · left '+coords(r.query_rect)+' · right '+coords(r.rect)+
      ' · target scale '+r.target_scale+'. The core can be smaller than the patch.'),
      el('p','Local query tests unavailable at five scales. A score is not a probability.'));
    if (r.role==='half') a.append(el('p','Control · the first patch on the right was turned an extra 180° without a new search. The source locator stays in the original axes.'));
    if (r.role==='decoy') a.append(el('p','Control · aspect-matched alternative at the first return’s scale.'));
    if (r.vs_decoy) a.append(el('p','Compared with decoy · '+r.vs_decoy+(r.vs_decoy==='tie'?' (both failed)':'')));
    if (r.query==='s009-001') a.append(el('p','Ranks 1 and 3 repeat the folio number on 4r. One query, no script identification.','note'));
  }
  if (r.judge1) {
    a.append(el('p','Masked comparison '+r.code+' · model readers'));
    for (const i of [1,2]) {
      const reader = r['judge'+i];
      a.append(local(reader+' · '+r['vote'+i],auditRoot+'judgments/'+reader+'.tsv'),el('p',r['reason'+i]));
    }
  } else a.append(el('p','Unreviewed. Ranks 4 and 5 were recorded only.','note'));
  $('validation').append(a);
}

function showValidation(params,polygon) {
  const host = $('validation');
  host.replaceChildren();
  $('comparisonCard').replaceChildren();
  if (!checkRows.size) return;
  const key = params.get('span')?.replace(' ','+') || params.get('trace');
  const row = checkRows.get(params.get('check'));
  const related = [];
  for (const r of checkRows.values()) {
    const direct = r.role==='repeat';
    const left = current.scan===r.scan && (direct ? matches(polygon,r.box) : active ? active.id===r.query : matches(polygon,r.box));
    const right = current.scan===r.target_scan && (direct ? matches(polygon,r.core) : key ? key===r.target : matches(polygon,r.core));
    if (r===row && (left || right)) caseNotes(r);
    else if ((left && (direct || r.role==='first') && row?.query!==r.query) || right) related.push(r);
  }
  $('checks').querySelector('select').selectedIndex = row ? checkGroups.findIndex(g=>g.query===row.query)+1 : 0;
  if (related.length) {
    const d = disclosure('Validation comparisons here · '+related.length);
    d.open = !!key || !!active || !!selected;
    for (const r of related) d.append(anchor(r.query+' · '+roles[r.role]+' · '+r.result,checkURL(r)));
    host.append(d);
  }
  if (current.split==='reserve') {
    if (active?.stored && !validation.cases[active.id]) host.append(el('p','Outside the 64 whole-area queries.'));
    if (active && (key || active.site)) host.append(el('p','Local measurement work on this scan followed scoring.'));
    const d = disclosure('Layout inspection tiles');
    for (const t of current.footprints) if (matches(polygon,t.box))
      d.append(local(t.readers.join(' / ')+' · '+coords(t.box),t.path));
    $('coverage').append(d);
  }
}

'use strict';
const $ = id => document.getElementById(id);
const byInk = new Map(records.map(r => [r.n, r]));
const labels = {I:'Tip or short spur at upper left', L:'Curve extending to upper left', '?':'Upper left unclear'};
const bends = new Set([20002020,41002005,48001020,60008014,68009007,91001022,106003004,115011003,
  115026022,115037013,115037015,143039029,146006010,158041003,158077004,183022041,186037019,189009017,
  195048043,199034019,199037018,202011025,202017018,204006010,205011043,205044016,205044022,205047030]);
const doubtful = new Set([26002019,52005037,119004025,119030037,124009063,124028031,167008007,196002049,204032034]);
const shape = n => bends.has(n) ? 'bend' : doubtful.has(n) ? 'maybe' : 'rest';
const comparisons = [
  ['Four forms on f113r','In the first two details both uprights reach the low bar. In the last two the right upright turns left higher up. Each pair shows a plain tip and a left loop.',
    [[199035045,'35 · Plain tip'],[199040026,'40 · Left loop'],[199034019,'34 · Plain tip'],[199037018,'37 · Left loop']]],
  ['Two adjacent lines on f58r','The same four combinations occur here. A fine stroke from the row above meets the dark top in the last detail.',
    [[115036011,'36 · Plain tip'],[115036018,'36 · Left loop'],[115037013,'37 · Plain tip'],[115037015,'37 · Left loop']]],
  ['The upper left','The first is the dictionary reference. In the next three, look for a gap, a small enclosed triangle and a solid patch of ink.',
    [[131222,'Short tip'],[159005003,'Open curve'],[5005004,'Triangular loop'],[7001014,'Filled wedge']]],
  ['Height and spacing','These details share one scale. Compare the distance between the bars and the width of the space between uprights.',
    [[5002005,'Widely spaced bars'],[116029032,'Narrow uprights'],[5007001,'Short uprights'],[18015007,'Filled right end']]],
  ['The higher turn','Follow the right side down and back to the left. The middle stroke can extend well past the left upright. How it relates to the curves below remains open.',
    [[199034019,'Plain tip above'],[20002020,'Long fine stroke'],[205044022,'Short stroke and a gap'],[205044016,'Broad middle bar']]],
  ['The lower bar','Compare a rounded end with an extra bend, a raised hook and a line falling well below the right end. Some of these strokes could belong to a neighbour.',
    [[84001004,'Round right end'],[83024014,'Dark bend underneath'],[154109002,'Hook above the bar'],[25009017,'Right side falls away']]],
  ['Where the outline is uncertain','These four are in the group. The first has a thin descending stroke on the left. In the last, only one short upright is clear.',
    [[179003017,'Fine descent at left'],[5005006,'Oval against the foot'],[186012019,'Small upper opening'],[193045003,'Only one clear upright']]],
  ['The original three comparisons on f87r','The first three details correspond to the earlier board entries 4, 5 and 6. The fourth is a nearby comparison from the same passage.',
    [[159014006,'4 · Wide open curve'],[159005003,'5 · Rounded curve'],[159013005,'6 · Projecting tip'],[159005007,'Nearby plain tip']]],
  ['What the guides count','The first pair has two internal rectangles each. The last pair has three each. Both pairs show the same contrast at upper left. Open a detail to toggle its guides.',
    [[159005009,'Two guides'],[159005011,'Two guides'],[152019024,'Three guides'],[152019003,'Three guides']]]
];
const box = $('detail'), pageSize = 60;
let section = 'compare', matches = [], page = 0, current = 0, marked = false, drawing = 0;
const fit = new ResizeObserver(items => {
  for (const {target,contentRect:{width,height}} of items) {
    const cut = target.firstElementChild;
    if (!cut || !width) continue;
    const r = byInk.get(+cut.dataset.ink);
    const a = r.angle * Math.PI / 180, c = Math.abs(Math.cos(a)), s = Math.abs(Math.sin(a));
    // The selected height examples share one scale so tall forms retain their height.
    const fixed = target.closest('.height');
    const k = fixed ? Math.min((width-8)/125, (height-8)/156) :
      Math.min((width-8)/(c*r.w+s*r.h), (height-8)/(s*r.w+c*r.h), target.id ? 4 : 2.5);
    cut.style.transform = 'rotate('+(-r.angle)+'deg) scale('+k+')';
  }
});
function display(stage,r,show=false) {
  fit.unobserve(stage);
  const el = document.createElement('span'), g = sheets[r.page];
  el.className = 'cut';
  el.dataset.ink = r.n;
  el.style.width = r.w+'px';
  el.style.height = r.h+'px';
  el.style.backgroundImage = 'url(sheets/'+r.page+'.png)';
  el.style.backgroundPosition = (-g.w*(r.order%10))+'px '+(-g.h*Math.floor(r.order/10))+'px';
  if (show) for (const [x,y,a,b] of r.parts) {
    const guide = document.createElement('em');
    Object.assign(guide.style,{left:(x-r.left)+'px',top:(y-r.topEdge)+'px',width:(a-x)+'px',height:(b-y)+'px'});
    el.append(guide);
  }
  stage.replaceChildren(el);
  fit.observe(stage);
}
function tile(r,index,title) {
  const b = document.createElement('button'), folio = sources[r.scan][0];
  b.className = 'tile';
  b.innerHTML = '<span class="stage"></span>'+(title?'<strong>'+title+'</strong>':'')+
    '<small><span>'+ (folio.length>18?'Scan '+r.scan:folio)+'</span><i>'+r.n+'</i></small>';
  b.title = folio+' · '+r.box.join(', ')+' · '+(r.held?'Held aside':labels[r.top]);
  display(b.firstElementChild,r);
  b.onclick = () => openDetail(index);
  return b;
}
function makeComparisons() {
  let i=0;
  for (const [name,text,examples] of comparisons) {
    const row = document.createElement('div');
    row.className=name==='Height and spacing'?'row height':'row';
    row.innerHTML='<h2>'+name+'</h2><p>'+text+'</p><div class="grid"></div>';
    for (const [id,label] of examples) row.lastChild.append(tile(byInk.get(id),i++,label));
    $('compare').append(row);
  }
}
function select(next) {
  section=next;
  document.querySelectorAll('nav button').forEach(b=>b.setAttribute('aria-current',b.dataset.set===next));
  $('browse').hidden=next==='compare';
  $('compare').hidden=next!=='compare';
  $('upperLabel').hidden=$('lowerLabel').hidden=next==='held';
  if (next==='compare') matches=comparisons.flatMap(row=>row[2].map(pair=>byInk.get(pair[0])));
  else {
    $('explanation').textContent=next==='held'?'These 74 unresolved locations explicitly cite the Group 4 reference. Some are clipped or faded. They are separate from the 1,921 assignments.':
      'The filters describe the visible outlines. A left curve may be closed, open or filled. The higher turns are a visual selection. Other locations include hard-to-read feet. Angled details are turned for comparison.';
    reset();
  }
}
function reset() {
  document.querySelectorAll('.filters input,.filters select').forEach(el=>el.value='');
  filter();
}
function filter() {
  const q=$('find').value.trim().toLowerCase().replace(/^#/,''), u=$('upper').value, l=$('lower').value;
  const g=$('guides').value, p=$('place').value;
  matches=records.filter(r=>{
    if ((section==='held')!==r.held || (u && u!==r.top) || (l && l!==shape(r.n))) return false;
    if (g && r.parts.length!==Number(g)) return false;
    if ((p==='inside' && r.edge)||(p==='edge' && !r.edge)||(p==='turned'&&!r.angle)) return false;
    const f=sources[r.scan][0].toLowerCase();
    return !q || (q.match(/^f?\d+[rv]$/) ? f.match(/\d+[rv]/g)?.includes(q.replace(/^f/,'')) :
      f.includes(q)||String(r.n).includes(q)||String(r.word)===q||'scan '+r.scan===q);
  });
  showPage(0);
}
function showPage(n) {
  page=n;
  const start=n*pageSize, end=Math.min(start+pageSize,matches.length);
  $('summary').textContent=matches.length ? (start+1)+'–'+end+' of '+matches.length.toLocaleString('en-US') : 'No matches. Try resetting the filters.';
  document.querySelectorAll('.prev').forEach(b=>b.disabled=!page);
  document.querySelectorAll('.next').forEach(b=>b.disabled=end===matches.length);
  $('end').hidden=matches.length<=pageSize;
  $('results').querySelectorAll('.stage').forEach(el=>fit.unobserve(el));
  $('results').replaceChildren(...matches.slice(start,end).map((r,i)=>tile(r,start+i)));
}
function context(r) {
  const token=++drawing, img=new Image(), canvas=document.querySelector('canvas'), ctx=canvas.getContext('2d');
  const [x,y,a,b]=r.box, w=canvas.width, h=canvas.height;
  ctx.clearRect(0,0,w,h);
  $('outline').hidden=true;
  $('notice').textContent='Opening the page…';
  img.onerror=()=>{if(token===drawing) $('notice').textContent='Open the local TIFF to inspect the full line.'};
  img.onload=()=>{
    if(token!==drawing) return;
    const dx=Math.round(Math.max(0,Math.min(img.width-w,(x+a-w)/2)));
    const dy=Math.round(Math.max(0,Math.min(img.height-h,(y+b-h)/2)));
    ctx.drawImage(img,dx,dy,w,h,0,0,w,h);
    $('notice').textContent='';
    Object.assign($('outline').style,{left:(x-dx)*100/w+'%',top:(y-dy)*100/h+'%',width:(a-x)*100/w+'%',height:(b-y)*100/h+'%'});
    $('outline').hidden=!$('frame').checked;
  };
  img.src='../../../../parallel/plates/'+String(r.scan).padStart(3,'0')+'.jpg';
}
function openDetail(i) {
  if(i<0||i>=matches.length) return;
  current=i;
  const r=matches[i], [f,path,url]=sources[r.scan], [x,y,a,b]=r.box;
  $('name').textContent=(f.length>20?'Scan '+r.scan:f)+' · '+r.n;
  $('description').textContent=r.held?'Held aside · possible Group 4':labels[r.top]+(bends.has(r.n)?' · high turn':doubtful.has(r.n)?' · possible high turn':'');
  $('meta').textContent=f+' · segment '+r.segment+' · run '+r.word;
  $('coord').textContent='Scan '+r.scan+' · x '+x+'–'+a+' · y '+y+'–'+b+' px';
  $('remark').textContent=(r.edge?'Beyond the page outline. ':'')+(r.angle?'Detail turned '+Math.abs(r.angle)+'° '+(r.angle>0?'counterclockwise.':'clockwise.'):'');
  $('parts').hidden=!r.parts.length;
  $('previous').disabled=i===0;
  $('next').disabled=i===matches.length-1;
  $('local').href='../../../../../'+path;
  $('yale').href=url;
  $('page').href='../../../../parallel/index.html#'+r.scan;
  $('record').href='../../corpus/sources.csv#L'+(r.scan+1);
  if(!box.open) box.showModal();
  refreshGuides();
  context(r);
}
function refreshGuides() {
  const r=matches[current];
  $('parts').textContent=(marked?'Hide ':'Show ')+r.parts.length+' internal guides';
  $('parts').setAttribute('aria-pressed',marked);
  display($('enlarge'),r,marked);
}
$('parts').onclick=()=>{marked=!marked;refreshGuides()};
$('frame').onchange=()=>{$('outline').hidden=!$('frame').checked};
$('previous').onclick=()=>openDetail(current-1);
$('next').onclick=()=>openDetail(current+1);
$('close').onclick=()=>box.close();
box.onkeydown=e=>{
  if(e.key==='ArrowLeft'||e.key==='ArrowRight') {
    e.preventDefault();
    openDetail(current+(e.key==='ArrowLeft'?-1:1));
  }
};
box.onclose=()=>{
  if(section!=='compare' && Math.floor(current/pageSize)!==page) {
    showPage(Math.floor(current/pageSize));
    $('results').children[current%pageSize].focus();
  }
};
document.querySelectorAll('.filters input,.filters select').forEach(el=>el.oninput=filter);
$('clear').onclick=reset;
$('back').onclick=()=>document.querySelector('nav').scrollIntoView();
document.querySelectorAll('.prev,.next').forEach(b=>b.onclick=()=>{
  showPage(page+(b.classList.contains('next')?1:-1));$('back').click();
});
function readTab() {
  const name=location.hash.slice(1);
  select(['held','all'].includes(name) ? name : 'compare');
}
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{
  if(section!==b.dataset.set) {
    history.pushState(null,'','#'+b.dataset.set);
    select(b.dataset.set);
  }
});
window.addEventListener('hashchange',()=>{box.close();readTab()});
makeComparisons();
readTab();

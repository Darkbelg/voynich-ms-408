'use strict';
const {jars, plants, recipes, folios, tests} = data;
const $ = s => document.querySelector(s);
const html = value => String(value ?? '').replaceAll('&','&amp;').replaceAll('<','&lt;')
  .replaceAll('>','&gt;').replaceAll('"','&quot;');
const normal = value => String(value).toLowerCase().normalize('NFD').replace(/\p{M}/gu,'');
const a = (url, name) => '<a href="'+html(url)+'">'+html(name)+'</a>';
const links = obj => Object.entries(obj).map(([name,url])=>a(url,name)).join(' ');
const join = terms => terms.map(html).join(' <b class="plus">+</b> ');
const modeLabels = {lead:'Lead names',both:'Either candidate',loose:'Broader names'};
const countLabels = {all:'All ingredients',plants:'Botanical only',roots:'Named roots',any:'Any count'};
const ids = Object.keys(jars);
const recipeList = Object.values(recipes);
const viewer = $('#viewer');
let jarID = '14', variant = 'main', mode = 'lead', count = 'all', wanted = '', query = '';
let jar, group, scores, selected, matches;
function select(id,label,opts,value){
  return '<label>'+html(label)+'<select id="'+id+'">'+Object.entries(opts).map(([k,name])=>
    '<option value="'+html(k)+'"'+(value===k?' selected':'')+'>'+html(name)+'</option>').join('')+'</select></label>';
}
function hash(id='',c=count,m=mode,v=variant) {
  return '#J'+jarID+'/'+(id || '-')+'/'+m+'/'+c+'/'+v;
}
function sources(r) {
  return '<nav>'+links({'Local copy':r.local||r.original,'Source ↗':r.url,...r.links})+'</nav>';
}
function equation(n,nums){
  return 'J'+n+' = '+(nums.length?nums.map(id=>'#'+id).join(' + '):'?');
}
function selectJar(){
  const items = Object.fromEntries(ids.map(n=>[n,'J'+n+' · '+jars[n].folio+' · '+(jars[n].groups.main.length||'?')]));
  return '<div class="choose">'+a('#J'+(+jarID===1?45:+jarID-1),'←')+select('jar','Canister',items,jarID)
    +a('#J'+(+jarID===45?1:+jarID+1),'→')+'</div>';
}
function tile(n, vessel=false){
  const pic = vessel?jars[n]:plants[n];
  const title = vessel?'J'+n:'#'+n;
  const names = vessel?'<em>'+html(pic.folio)+'</em>':
    '<span>'+html(pic.names[1].label)+'?</span><em>or '+html(pic.names[2].label)+'?</em>';
  return '<button class="tile" data-zoom="'+(vessel?'J':'P')+n+'"><img src="'+pic.image+'" alt="'+title+'"><b>'+title+'</b>'+names+'</button>';
}
function strip(id,nums){
  return '<div class="tiles" style="--columns:'+Math.min(8,nums.length+1)+'">'+tile(id,true)+nums.map(n=>tile(n)).join('')+'</div>';
}
function workbench() {
  const options = Object.fromEntries(Object.entries(jar.groups).map(([key,v])=>
    [key,(key==='main'?'Main':key.replaceAll('-',' '))+' · '+(v.length||'?')]));
  const controls = '<div class="controls">'+selectJar()+
    (Object.keys(options).length>1?select('variant','Grouping', options,variant):'')+
    '<button data-zoom="page">See whole page</button>'+a('#f99r','J20 and J21 together')+
    (jarID==='14'&&jar.roots?.['roots-04']?a('#J14/roots-04/loose/roots/main','Compare five roots'):'')+'</div>';
  const callout = variant==='main'?jar.status:'alternative grouping';
  viewer.innerHTML = controls+'<div class="title"><h2>'+equation(jarID,group)+'</h2><b class="flag">'+html(callout)+'</b></div>'+
    '<p class="hint">'+html(jar.note)+' Names are guesses. Open a drawing for the visual evidence.</p>'+
    strip(jarID,group)+'<section id="comparison"></section>';
  $('#jar').onchange = e => location.hash = 'J'+e.target.value;
  if($('#variant')) $('#variant').onchange=e=>location.hash=hash('',count,mode,e.target.value);
  const target=$('#comparison');
  if (!group.length) {
    target.innerHTML='<h2>Unassigned</h2><p>No count follows from this grouping. Choose an alternative above to test a specific set of drawings.</p>';
    return;
  }
  const choices={...countLabels};
  if(variant!=='main'||!jar.roots) delete choices.roots;
  target.innerHTML='<div class="controls"><h2>Historical lists</h2>'+select('count','Count',choices,count)+
    select('mode','Test',modeLabels,mode)+'<label>Search<input type="search" id="search" placeholder="Plant, source or purpose" value="'+html(query)+'"></label></div>'+
    '<p id="guide" class="hint"></p><div class="results"><aside><div id="summary"></div><div id="list"></div></aside><div id="detail"></div></div>';
  $('#count').onchange=e=>location.hash=hash('',e.target.value);
  $('#mode').onchange=e=>location.hash=hash(wanted,count,e.target.value);
  $('#search').oninput=e=>{query=e.target.value;wanted='';results()};
  results();
}
const texts = Object.fromEntries(recipeList.map(r=>[r.id,normal([r.work,r.date,r.id,r.location,r.names,r.purpose,...r.english,...r.botanical].join(' '))]));
function sameCount(r) {
  if(count==='roots')return !!jar.roots?.[r.id];
  return count==='any'||(count==='all'?r.n_all:r.n_botanical)===group.length;
}
function results(){
  const terms=normal(query.trim()).split(/\s+/);
  const score=r=>scores[r.id]?.matched??-1;
  matches=recipeList.filter(r=>sameCount(r)&&terms.every(t=>texts[r.id].includes(t)));
  matches.sort((x,y)=>score(y)-score(x)||
    Number(scores[y.id]?.complete==='yes')-Number(scores[x.id]?.complete==='yes')||
    Math.abs(group.length-x.n_botanical)-Math.abs(group.length-y.n_botanical)||x.id.localeCompare(y.id));
  const n=matches.length;
  selected=matches.find(r=>r.id===wanted)||matches[0];
  const criterion=count==='any'?'Any ingredient count':group.length+
    (count==='all'?' named ingredients':count==='plants'?' botanical ingredients':' named roots. Scores below cover all botanical names');
  const scope={lead:'First choices only',both:'One of two names per drawing',loose:'Both choices plus broader or doubtful terms'};
  $('#guide').textContent=criterion+' · '+scope[mode]+'. Sorted by shared names. Counts include uncertain lists.';
  $('#summary').textContent=n+' lists · '+matches.filter(r=>score(r)>0).length+' with overlap';
  $('#list').innerHTML=matches.map(r=>{
    const v=scores[r.id];
    return '<a href="'+html(hash(r.id))+'" '+(r===selected?'aria-current="true"':'')+'><span><b>'+html(r.id)+'</b>'+
      (v&&v.complete!=='yes'?' · check list':'')+'<small>'+html(r.purpose||r.work)+'</small></span><strong>'+
      (v?v.matched+' / '+r.n_botanical:'–')+'</strong></a>';
  }).join('');
  const active=$('#list [aria-current]');
  if(active) $('#list').scrollTop=active.offsetTop;
  $('#detail').innerHTML=selected?detail(selected):
    '<p>No list meets these filters. Try another count or clear the search.</p>';
  const numbers=new Set((scores[selected?.id]?.assigned||[]).map(x=>'P'+x.drawing));
  document.querySelectorAll('.tile').forEach(el=>el.classList.toggle('shared',numbers.has(el.dataset.zoom)));
}
const parts = {unspecified:'part unspecified',seen:'root or leaf recorded',absent:'part not recorded',unknown:'part unresolved'};
function evidence(r,v){
  if(!v) return '<p>No recorded comparison for this selection.</p>';
  const rows=(v.assigned||[]).map(pair=>{
    const n=pair.drawing, name=plants[n].names[pair.rank];
    return '<tr class="overlap"><td>'+html(pair.term)+'</td><td><button data-zoom="P'+n+'">#'+n+
      ' · '+html(name.label)+'?</button> '+(pair.rank===2?'alternative':'lead')+' · '+
      (pair.organ==='seen'&&pair.term.includes('root bark')?'root recorded, bark unverified':html(parts[pair.organ]))+'</td></tr>';
  }).join('');
  const missing=(v.missing||r.botanical).map(name=>'<tr><td>'+html(name)+'</td><td>No name overlap</td></tr>').join('');
  const unused=(v.unused||group).map(n=>'#'+n).join(', ');
  return '<div class="verdict"><strong>'+v.matched+' of '+r.n_botanical+' botanical names paired</strong>'+
    (v.full_match?' · All entries paired by name':v.botanical_match?' · Botanical names only':'')+
    (v.complete==='yes'?'':' · List completeness uncertain')+'</div>'+
    (rows||missing?'<table><thead><tr><th>Botanical entry</th><th>Drawing hypothesis</th></tr></thead><tbody>'+rows+missing+'</tbody></table>':'')+
    (unused?'<p class="hint">Unpaired drawings · '+unused+'</p>':'');
}
function detail(r){
  const roots=variant==='main'&&jar.roots?.[r.id];
  const rootTest=roots?'<div class="roots"><strong>Separate root check · '+html(roots.n)+' named roots</strong>'+
    '<p>Broader names pair '+html(roots.wider)+' of '+html(roots.n)+' roots with drawings'+
    (roots.hits_wider?' ('+html(roots.hits_wider)+')':'')+'.</p>'+
    (roots.missing_wider?'<p>Missing · '+html(roots.missing_wider)+'</p>':'')+
    '<p class="hint">A pictured root alone cannot establish the use of bark. '+a('root-test/README.md','Root test')+'</p></div>':'';
  return '<div class="kicker">'+html(r.id)+' · '+html(r.date)+'</div><h2>'+html(r.work)+'</h2>'+
    '<p class="hint">'+html(r.location)+'</p><p><b>Period context</b> · '+html(r.purpose)+'</p>'+
    rootTest+
    '<h3>'+r.n_all+' named · '+r.n_botanical+' botanical</h3><div class="terms">'+join(r.english)+'</div>'+
    evidence(r,scores[r.id])+'<p class="notes">'+html(r.notes)+'</p><details><summary>Recorded ingredient wording</summary>'+
    '<p>'+html(r.names)+'</p></details>'+sources(r)+'<p>'+a(hash(r.id),'Link to this comparison')+'</p>';
}
function register(){
  viewer.innerHTML='<h2>All 45 proposed formulas</h2><p>Choose an equation to compare its proposed ingredients. A question mark leaves the count open.</p>'+
    '<div class="register">'+ids.map(n=>{
      const j=jars[n];
      return '<a href="#J'+n+'"><img loading="lazy" src="'+j.image+'" alt=""><div><small>'+j.folio+' · '+j.status+' · '+
        (j.groups.main.length||'?')+' drawings</small><span>'+equation(n,j.groups.main)+'</span></div></a>';
    }).join('')+'</div>';
}
function pair(){
  viewer.innerHTML='<h2>Two groups on f99r</h2><p>Each name is a hypothesis. Open a drawing to examine its alternatives. '+a('pairs/README.md','Paired list test')+'</p>'+
    ['20','21'].map(n=>'<section><h2>'+a('#J'+n,equation(n,jars[n].groups.main))+'</h2>'+
      strip(n,jars[n].groups.main)+a('#J'+n+'/english-059/both/plants/main','Compare J'+n+' with Lylye, p. 14 →')+'</section>').join('');
}
function catalogue(){
  viewer.innerHTML='<div class="controls"><h2>'+recipeList.length+' historical lists</h2><label>Search<input type="search" id="find" placeholder="Plant, source or purpose"></label></div>'+
    '<p>Choose a list to compare with J'+jarID+'. The list may have a different count.</p><div id="catalog"></div>';
  function show(){
    const terms=normal($('#find').value.trim()).split(/\s+/);
    $('#catalog').innerHTML=recipeList.filter(r=>terms.every(t=>texts[r.id].includes(t))).map(r=>
      '<section><h3>'+html(r.id)+' · '+r.n_all+' named · '+r.n_botanical+' botanical</h3>'+
      '<h2>'+a(hash(r.id,'any'),r.work)+'</h2><small>'+html(r.location)+' · '+html(r.date)+'</small>'+
      '<p>'+join(r.english)+'</p><p>'+html(r.purpose)+'</p>'+sources(r)+'</section>').join('') || '<p>No matching lists.</p>';
  }
  $('#find').oninput=show;show();
}
function gallery(id){
  const first=['simples-2','simples-1',...Object.keys(folios).filter(key=>key.startsWith('theriac-')&&/\b15\b/.test(folios[key].folio)),'tacuinum-1','simples-3'];
  const order=k=>first.includes(k)?first.indexOf(k):k.startsWith('tacuinum-')?99:50;
  const pages=Object.values(folios).sort((a,b)=>order(a.id)-order(b.id));
  const f=folios[id]||pages[0];
  if(!f){viewer.textContent='No illustrated pages available.';return}
  const i=pages.indexOf(f);
  viewer.innerHTML='<div class="controls"><h2>Illustrated sources</h2>'+select('folio','Choose a page',
    Object.fromEntries(pages.map(row=>[row.id,row.work+' · '+row.folio])),f.id)+
    a('#folios/'+pages[(i+pages.length-1)%pages.length].id,'← Previous')+
    a('#folios/'+pages[(i+1)%pages.length].id,'Next →')+'</div>'+
    '<section class="folio"><button data-zoom="F'+html(f.id)+'"><img alt="Open illustrated detail" src="'+f.figure+'"></button>'+
    '<div><div class="kicker">'+html(f.date)+'</div><h2>'+html(f.work)+'</h2><p>'+html(f.shelfmark)+' · '+html(f.folio)+'</p>'+
    '<h3>In the picture</h3><p>'+html(f.what_shown)+'</p><h3>In the text</h3><p>'+html(f.what_text_says)+'</p>'+
    '<h3>Limits</h3><p>'+html(f.limits)+'</p>'+sources(f)+'</div></section>'+
    '<div class="pages">'+pages.map(row=>'<a href="#folios/'+row.id+'"'+(f===row?' aria-current="true"':'')+'><img loading="lazy" src="'+row.figure+
      '" alt=""><strong>'+html(row.folio)+'</strong><small>'+html(row.work)+'</small></a>').join('')+'</div>';
  $('#folio').onchange=e=>location.hash='folios/'+e.target.value;
}
function render(){
  const [route,sub,m,c,v]=location.hash.slice(1).split('/');
  const newJar=route.match(/^J(\d+)$/)?.[1];
  const tab=['formulas','folios','recipes','f99r'].includes(route)?route:'compare';
  const keepScroll=jarID===newJar&&$('#comparison')&&variant===(v||'main');
  if(!keepScroll)query='';
  if(jars[newJar]){
    jarID=newJar;
    variant=Object.hasOwn(jars[jarID].groups,v)?v:'main';
    count=Object.hasOwn(countLabels,c)?c:'all';
    mode=Object.hasOwn(modeLabels,m)?m:'lead';
    wanted=recipes[sub]?sub:'';
  }
  jar=jars[jarID]; group=jar.groups[variant];
  if(count==='roots'&&(!jar.roots||variant!=='main'))count='all';
  if(wanted&&!sameCount(recipes[wanted])) count='any';
  if(wanted&&query&&!normal(query).split(/\s+/).every(t=>texts[wanted].includes(t)))query='';
  scores=tests[jarID+'/'+variant+'/'+mode]||{};
  $('#tabs').innerHTML=Object.entries({compare:'Compare',formulas:'45 formulas',recipes:'Recipes',folios:'Manuscripts'}).map(([k,label])=>
    '<a href="#'+(k==='compare'?hash(wanted).slice(1):k)+'"'+(tab===k?' aria-current="page"':'')+'>'+label+'</a>').join('');
  if(tab==='formulas') register();
  else if(tab==='folios') gallery(sub);
  else if(tab==='recipes')catalogue();
  else if(tab==='f99r')pair();
  else workbench();
  if(!keepScroll)window.scrollTo(0,0);
}
const dlg=$('dialog');
function zoom(key){
  const n=key.slice(1),page=key==='page',folio=key[0]==='F',plant=key[0]==='P';
  const p=page?jar:folio?folios[n]:plant?plants[n]:jars[n];
  const title=folio?p.work+' · '+p.folio:(page?'J'+jarID:plant?'#'+n:key)+' · '+p.folio;
  $('#zoom-title').textContent=title;
  $('#photo img').src=page?p.page:folio?p.figure:p.image;
  $('#photo img').alt=title;
  $('#photo i').hidden=!page;
  if(page){
    const [x,y,x2,y2]=jar.box;
    Object.assign($('#photo i').style,{left:100*x/jar.width+'%',top:100*y/jar.height+'%',width:100*(x2-x)/jar.width+'%',height:100*(y2-y)/jar.height+'%'});
  }
  let text='';
  if(plant) {
    text='<h3>Atlas description</h3><p>'+html(p.features)+'</p><small>'+html(p.parts)+' · '+html(p.confidence)+'</small>';
    for(const [rank,name] of Object.entries(p.names)){
      text+='<h3>'+(rank==='1'?'Lead':'Alternative')+' · '+html(name.label)+'?</h3><i>'+html(name.taxon)+'</i><p>'+html(name.why)+'</p>';
    }
  }
  if(folio)text=html(p.shelfmark)+sources(p);
  else {
    const [x,y,x2,y2]=p.box;
    text+='<p>Yale scan '+p.scan+' · x'+x+'–'+x2+' y'+y+'–'+y2+'</p><nav>'+
      links({'Local TIFF':p.tiff,'Yale ↗':p.yale})+'</nav>';
  }
  $('#caption').innerHTML=text+'<p>'+a($('#photo img').getAttribute('src'),'Open image file')+'</p>';
  $('#size').textContent='Actual size';$('#window').classList.remove('actual');dlg.showModal();
}
$('#size').onclick=()=>{$('#size').textContent=$('#window').classList.toggle('actual')?'Fit image':'Actual size'};
$('#close').onclick=()=>dlg.close();
viewer.onclick=e=>{const el=e.target.closest('[data-zoom]');if(el)zoom(el.dataset.zoom)};
$('#methods').innerHTML=links(data.links);
window.addEventListener('hashchange',render);
render();

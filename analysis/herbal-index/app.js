'use strict';
const $=q=>document.querySelector(q);
const db=herbals, main=$('main');
const lookup=rows=>new Map(rows.map(row=>[row.id,row]));
const vs=lookup(db.voy), refs=lookup(db.plants), names=lookup(db.names);
const studies=Object.keys(db.studies);
const shelf=lookup(db.locations);
const shelfRows=db.locations.map(entry=>refs.get(entry.id));
const volumes=new Map(db.shelf.map(b=>[b.book,b]));
const collected=r=>volumes.get(r.book);
const additions=db.shelf.filter(b=>b.batch==='Latest 29');
const shelfTitle=r=>collected(r)?.shelfmark||r.book;
const shelfReview=b=>'<a href="inputs/shelf/reviews/'+b.shelf+'.md">Review notes</a>';
const shelfPage=(s,scan)=>'<a href="../manuscript-shelf/books/'+s.shelf+'.html#'+s.view+'/'+scan+'">Whole page beside MS 408</a>'+
 (s.opening&&s.opening!==s.view?'<a href="../manuscript-shelf/books/'+s.shelf+'.html#'+s.opening+'/'+scan+'">Read entry on next page</a>':'');
const totalOf=(rows,key)=>number(rows.reduce((n,r)=>n+Number(r[key]),0));
const outside=p=>p.author!=='Project';
const tests=p=>p.source==='Reading tests';
const prior=db.names.filter(outside);
const number=n=>n.toLocaleString('en-US');
const esc=s=>String(s??'').replace(/[<>"'&]/g,k=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[k]));
const plain=s=>String(s??'').normalize('NFKD').toLowerCase().replace(/[\u0300-\u036f]/g,'').replace(/æ/g,'ae').replace(/œ/g,'oe').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
const search=(text,q)=>plain(q).split(' ').every(word=>text.includes(word));
const show=s=>String(s??'').split('|').map(t=>'<bdi>'+esc(t)+'</bdi>').join(' · ');
const name=r=>r.common||r.label||r.taxon||'Unnamed';
const title=r=>show(name(r).split('|')[0]);
const label=v=>esc(v.folio+(v.position==='whole'?'':' · '+v.position));
const current=bool=>bool?' aria-current="page"':'';
const opt=(val,txt,sel)=>'<option value="'+esc(val)+'"'+(val===sel?' selected':'')+'>'+esc(txt)+'</option>';
const options=(items,sel)=>items.map(([id,text])=>opt(id,text,sel)).join('');
const books=(sel,extra=[])=>options([['','All manuscripts'],...extra,...db.books.map(b=>[b.book,b.title+' ('+b.entries+')'])],sel);
const ext=(url,text)=>url&&/^https?:\/\//.test(url)?'<a href="'+esc(url)+'" target="_blank" rel="noopener">'+esc(text)+' ↗</a>':'';
function file(path,text){
 if(!path)return '';
 const [base,frag]=path.split('#');
 const suffix=/^L\d+$/.test(frag)?' · '+frag:'';
 return '<a href="../../'+esc(base.split('/').map(encodeURIComponent).join('/'))+(frag?'#'+esc(frag):'')+'" target="_blank" rel="noopener">'+esc(text+suffix)+'</a>';
}
const source=p=>file(p.local,'Local source')+ext(p.url,'Online');
const notes=path=>path.split('#')[0].replace(/\.tsv$/,'/README.md');
const pic=(r,size='thumbs')=>r.image?'<img '+(size==='thumbs'?'loading="lazy" ':'')+'src="'+size+'/'+r.id+'.jpg" alt="'+esc(r.folio||r.location)+'">':'<small>Image unavailable</small>';
const byVoy=new Map(), byRef=new Map(), choices=new Map(), indexText=new Map();
for(const v of vs.values()){byVoy.set(v.id,[]);choices.set(v.id,[])}
for(const r of refs.values())byRef.set(r.id,[]);
for(const p of db.names)for(const id of p.targets.split('|'))if(id)choices.get(id).push(p);
for(const p of db.pairs){byVoy.get(p[0]).push(p);byRef.get(p[1]).push(p)}
const keys=new Map();
for(const k of db.keys){const key=plain(k.label);keys.set(key,(keys.get(key)||'')+' '+k.taxon)}
for(const r of db.plants){
 const gloss=r.taxon?'':[r.common,r.label].join('|').split(/[|;,/]/).map(s=>keys.get(plain(s))||keys.get(plain(s).replace(/^de /,''))).join(' ');
 indexText.set(r.id,plain([r.id,r.book,r.title,r.date,r.location,r.label,r.common,r.taxon,gloss,shelf.get(r.id)?.label,shelf.get(r.id)?'view '+shelf.get(r.id).view:'',collected(r)?.title,collected(r)?.shelf].join(' ')));
}
for(const v of vs.values())indexText.set(v.id,plain([v.id,v.folio,v.position,'scan '+v.scan,v.features,...choices.get(v.id).map(p=>p.common+' '+p.taxon+' '+p.author)].join(' ')));
for(const p of prior)indexText.set(p.id,plain(Object.values(p).join(' ')));
const lead=v=>choices.get(v.id)[0];
const isReview=p=>!!p[4], hasName=p=>!!p[5].length;
const hasOutside=p=>p[5].some(([id])=>outside(names.get(id)));
const hasImage=p=>!!refs.get(p[1]).image;
const kind={binomial:'Binomial',wording:'Wording',genus:'Genus'};
const level={binomial:0,wording:1,genus:2};
function strength(p,filter=''){
 if(p[4]&&!filter)return studies.indexOf(p[4]);
 if(!hasImage(p))return 500;
 let score=400;
 for(const [id,m] of p[5]){
  const n=names.get(id);
  if(filter&&filter!==id)continue;
  score=Math.min(score,50+(n.scope!=='exact'?50:0)+level[m]*10+(tests(n)?0:outside(n)?5:1));
 }
 return score;
}
for(const arr of byVoy.values())
 arr.sort((a,b)=>strength(a)-strength(b)||(a[2]||99999)-(b[2]||99999));
for(const arr of byRef.values())arr.sort((a,b)=>strength(a)-strength(b)||(a[3]||99999)-(b[3]||99999));
let vid='H004',rid='cotton-054-01',reverse=false,mode='',book='',choice='',rail='',group='',railScroll=0,limit=32;
let filters={q:'',book:'',status:''},research={q:'',author:'',source:'',scope:''};
const href=(v,r='',rev=false)=>'#'+(rev?'ref/'+r+(v?'/'+v:''):'compare/'+v+(r?'/'+r:''));
const isPair=p=>p[0]===vid&&p[1]===rid;
const here=()=>byVoy.get(vid).find(isPair);
const code=p=>p[4]?'Reviewed':p[5].length?kind[p[5].reduce((a,b)=>level[a[1]]<=level[b[1]]?a:b)[1]]:'Shape';
function railList(reveal=false){
 const list=$('#list');
 const rows=db.voy.filter(v=>search(indexText.get(v.id),rail)&&(
 !group||v.id.startsWith(group)||group==='tests'&&tests(lead(v))||group==='reviewed'&&byVoy.get(v.id).some(isReview)));
 $('#total').textContent=rows.length+' / '+vs.size;
 list.innerHTML=rows.map(v=>'<a class="item" href="'+href(v.id,reverse?rid:'',reverse)+'"'+current(vid===v.id)+'>'+pic(v)+'<span><b>'+label(v)+'</b> <small>'+v.id+'</small><em>'+title(lead(v))+'</em><small>'+(tests(lead(v))?'Reading test':'Atlas candidate')+'</small></span></a>').join('')||'<p class="empty">No drawings found</p>';
 const active=list.querySelector('[aria-current]');
 const horizontal=matchMedia('(max-width:790px)').matches;
 const scroll=horizontal?'scrollLeft':'scrollTop';
 list[scroll]=railScroll;
 if(reveal&&active){
  const a=active.getBoundingClientRect(), l=list.getBoundingClientRect();
  const start=horizontal?'left':'top',end=horizontal?'right':'bottom';
  if(a[start]<l[start]||a[end]>l[end])list[scroll]+=a[start]-l[start]-15;
 }
 list.onscroll=()=>{railScroll=list[scroll]};
}
function plate(row){
 return row.image?'<button class="plate" data-zoom="'+row.id+'" aria-label="Enlarge '+esc(row.id)+'">'+pic(row,'views')+'</button>':'<div class="blank">Catalogue entry without an image</div>';
}
function tile(row,link,kicker,heading,detail,active=false){
 return '<a class="tile" href="'+link+'"'+current(active)+'><div class="pic">'+pic(row)+'</div><span class="kicker">'+esc(kicker)+'</span><b>'+heading+'</b><small>'+detail+'</small></a>';
}
function reason([id,method,term,a,b]){
 const p=names.get(id);
 const attribution=outside(p)?p.author:p.source;
 const mappings=[...new Set([a,b].filter(Boolean))].map(n=>{
  const k=db.keys[n-2];
  return '<div class="small">'+esc(k.label)+' → <i>'+esc(k.taxon)+'</i> · '+file(k.local,'Key source')+' · '+esc(k.note)+'</div>';
 }).join('');
 return '<div class="entry"><b>'+kind[method]+'</b> · '+esc(term)+'<div>'+esc(attribution)+' · '+show(name(p))+(p.scope==='folio'?' <span class="tag">Folio only</span>':'')+'</div><div class="links">'+source(p)+'</div>'+mappings+'</div>';
}
function rationale(v,r,p){
 const s=p&&db.studies[p[4]];
 const heading=s?s.title:p&&hasName(p)?'Shared names':p?'Similar page shapes':'Manual comparison';
 let body='';
 const selected=names.get(choice);
 const selection=selected?'<div class="chosen"><strong>'+esc(outside(selected)?selected.author:selected.source)+' · '+show(name(selected))+'</strong> '+(selected.scope==='folio'?'(folio only) ':'')+(p&&p[5].some(x=>x[0]===choice)?'':' — No link to this entry. ')+source(selected)+'</div>':'';
 const other=byVoy.get(v.id).filter(row=>row[4]&&!isPair(row));
 const compareLinks=other.length?'<div class="links">Also reviewed '+other.map(row=>'<a href="'+href(v.id,row[1])+'">'+title(refs.get(row[1]))+' · '+esc(refs.get(row[1]).book)+'</a>').join('')+'</div>':'';
 if(s)body='<p>'+esc(s.text)+'</p><div class="links">'+file(s.source,'Comparison notes')+(s.source.includes('herbal-index')?'<a href="look-a.md">Reader A</a><a href="look-b.md">Reader B</a>':'')+'</div>';
 else if(p&&hasName(p)){
  const [id,m,term,a,b]=p[5].find(x=>x[0]===choice)||p[5][0], n=names.get(id);
  body='<p>'+esc(outside(n)?n.author:n.source)+' · '+show(name(n))+' → '+kind[m].toLowerCase()+' <strong>'+esc(term)+'</strong>'+(a||b?' via a spelling key':'')+'. '+(n.scope==='folio'?'The proposal covers the folio. Its exact position is unresolved. ':'')+(m==='genus'?'This link can include several species. ':'')+'</p>';
 }else body='<p>'+(p?'Ink distribution, edges and colour led to this pairing. Check where the leaves, stems and roots connect.':'There is no recorded link between these two entries.')+'</p>';
 return selection+'<section class="study"><h3>'+esc(heading)+'</h3>'+body+'<div class="links">'+(p&&hasName(p)?'<a href="#evidence" data-jump="evidence">Name links ('+p[5].length+')</a>':'')+'<a href="#proposals" data-jump="proposals">Proposals for '+label(v)+' ('+choices.get(v.id).filter(outside).length+')</a></div>'+compareLinks+'</section>';
}
function candidates(){
 const list=reverse?byRef.get(rid):byVoy.get(vid);
 let rows=list.filter(p=>inVolume(refs.get(p[1]),book)&&(!choice||p[5].some(x=>x[0]===choice))&&(
  !mode||mode==='review'&&isReview(p)||mode==='names'&&hasName(p)||mode==='prior'&&hasOutside(p)||mode==='shape'&&p[reverse?3:2]));
 if(mode==='shape')rows.sort((a,b)=>a[reverse?3:2]-b[reverse?3:2]);
 if(choice)rows.sort((a,b)=>strength(a,choice)-strength(b,choice));
 return rows;
}
function matches(){
 const rows=candidates(), bar=$('#matches');
 const available=choices.get(vid).map(n=>[n.id,(outside(n)?n.author:n.source)+' · '+name(n)+(n.scope==='folio'?' (folio)':'')]);
 bar.innerHTML='<div class="heading"><h3>'+(reverse?'MS 408 drawings':'Other comparisons')+' <small>('+rows.length+')</small></h3><div class="links">'+
  '<a href="'+href(vid,rid,!reverse)+'">'+(reverse?'Browse other herbals':'Keep this herbal fixed')+'</a>'+
  '<button id="prev" aria-label="Previous pair">←</button><button id="next" aria-label="Next pair">→</button></div></div>'+
  '<div class="bar"><select id="mode" aria-label="Comparison method">'+options([['','All comparisons'],['review','Reviewed pictures'],['names','Shared names'],['prior','Earlier proposals'],['shape','Shape and colour']],mode)+'</select>'+
  (reverse?'':'<select id="book" aria-label="Reference book">'+books(book,shelfFilters)+'</select><select id="choice" aria-label="Proposed name">'+options([['','All proposed names'],...available],choice)+'</select>')+'</div>'+
  '<div class="scroll"></div>';
 const scroller=$('.scroll');
 const pos=rows.findIndex(isPair);
 let start=0,end=0;
 function add(){
  const more=scroller.querySelector('button');
  if(more)more.remove();
  end=Math.min(rows.length,Math.max(end+36,pos+8));
  scroller.insertAdjacentHTML('beforeend',rows.slice(start,end).map(p=>{
   const v=vs.get(p[0]),r=refs.get(p[1]);
   const rank=p[reverse?3:2];
   const category=mode==='shape'?'Shape #'+rank:code(p);
   return tile(reverse?v:r,href(v.id,r.id,reverse),category+' · '+(reverse?v.id:shelfTitle(r)),reverse?label(v):title(r),reverse?title(lead(v)):esc(r.location),isPair(p));
  }).join(''));
  start=end;
  if(end<rows.length){scroller.insertAdjacentHTML('beforeend','<button>More →</button>');scroller.querySelector('button').onclick=add}
 }
 add();
 if(!rows.length)scroller.innerHTML='<div class="empty">No pictures for these filters. <button id="clear">Clear filters</button></div>';
 if($('#clear'))$('#clear').onclick=()=>{mode=book=choice='';matches()};
 const selected=scroller.querySelector('[aria-current]');
 if(selected)scroller.scrollLeft=selected.offsetLeft-scroller.offsetLeft-160;
 function turn(delta){
  if(!rows.length)return;
  const row=rows[pos<0?(delta===1?0:rows.length-1):(pos+delta+rows.length)%rows.length];
  navigate(href(row[0],row[1],reverse));
 }
 $('#prev').onclick=()=>turn(-1);$('#next').onclick=()=>turn(1);
 $('#prev').disabled=$('#next').disabled=!rows.length;
 function change(){
  const row=candidates()[0];
  if(row&&!isPair(row))navigate(href(row[0],row[1],reverse));
  else{
   const position=$('#matches').getBoundingClientRect().top;
   compare();
   window.scrollBy(0,$('#matches').getBoundingClientRect().top-position);
  }
 }
 $('#mode').onchange=e=>{mode=e.target.value;if(mode!=='names')choice='';change()};
 if(!reverse){
  $('#book').onchange=e=>{book=e.target.value;change()};
  $('#choice').onchange=e=>{choice=e.target.value;if(choice)mode='names';change()};
 }
}

function proposal(n){
 const count=byVoy.get(vid).filter(p=>p[5].some(x=>x[0]===n.id)).length;
 return '<div class="entry"><div class="small">'+esc(outside(n)?[n.author,n.date,n.source].filter(Boolean).join(' · '):n.source+(n.order?' · Rank '+n.order:''))+(n.scope==='folio'?' <span class="tag">Folio only</span>':'')+'</div><b>'+show(name(n))+'</b> '+(n.taxon&&n.taxon!==name(n)?'<i>'+show(n.taxon)+'</i>':'')+'<p>'+esc(n.note)+'</p><div class="links">'+
 (count?'<a href="#proposal/'+vid+'/'+esc(n.id)+'">Compare '+count+' entries</a>':'No name link')+source(n)+'</div></div>';
}
function shelfEvidence(r){
 const s=shelf.get(r.id);
 if(!s)return '';
 const alternative=s.label&&s.label!==r.label?'<p><span class="small">Reading in the shelf review</span><br>'+show(s.label)+'</p>':'';
 return alternative+'<div class="links">'+shelfReview(collected(r))+file(s.record,'Plate notes')+'</div>';
}
function evidence(v,r,p){
 const ns=choices.get(v.id);
 const ranks=p?[p[2]?'Herbal rank '+number(p[2])+' of '+number(db.counts.images):'',p[3]?'MS 408 rank '+p[3]+' of '+db.voy.length:''].filter(Boolean):[];
 return '<section class="evidence" id="evidence"><div><h3>MS 408 · '+label(v)+'</h3><p>'+esc(v.features)+'</p><p>'+esc(v.detail)+'</p><p class="small">Scan '+v.scan+' · '+esc(v.box)+' px</p>'+
 '<h3>Project candidates</h3>'+ns.filter(n=>!outside(n)).map(proposal).join('')+
 '<h3 id="proposals">Earlier proposals</h3>'+(ns.filter(outside).map(proposal).join('')||'<p>No proposal is placed here in the source register.</p>')+
 '</div><div><h3>'+esc(r.title)+'</h3><div>'+[r.date,r.location].filter(Boolean).map(esc).join(' · ')+'</div>'+
 [['Recorded names',r.label],['Common names',r.common],['Taxon',r.taxon]].filter(x=>x[1]).map(([title,t])=>'<p><span class="small">'+title+'</span><br>'+show(t)+'</p>').join('')+
 '<p>'+esc(r.note)+'</p><p class="small">'+esc(r.id)+' · '+esc(r.status)+(r.image?' · '+(r.box?esc(r.box)+' px':'Full view'):'')+'</p>'+
 '<div class="links">'+file(r.input,'Record')+file(notes(r.input),'Coverage')+file(r.register,'Source register')+(r.image&&r.image!==r.original?file(r.image,'Full page'):'')+'</div>'+
 shelfEvidence(r)+'<h3>Name links</h3>'+(p&&hasName(p)?p[5].map(reason).join(''):'<p>No shared name recorded.</p>')+
 (ranks.length?'<h3>Shape and colour</h3><p>'+ranks.join(' · ')+'</p><a href="pictures.md">How ranks are calculated</a>':'')+'</div></section>';
}
function compare(){
 const v=vs.get(vid),r=refs.get(rid),n=lead(v),p=here();
 main.innerHTML='<div class="spread"><aside><div class="railhead"><div class="heading"><h2>MS 408</h2><a class="small" href="#drawings">Overview</a><small id="total"></small></div>'+
 '<input type="search" aria-label="Find a Voynich drawing" placeholder="Folio, name, feature…" id="rail" value="'+esc(rail)+'"><select id="group" aria-label="MS 408 set">'+options([['','All drawings'],['H','Large plants'],['F','Fragments'],['tests','Reading tests'],['reviewed','Reviewed pictures']],group)+'</select></div><div id="list"></div></aside>'+
 '<div class="work"><section class="facing"><article class="portrait"><div><div class="kicker">Voynich · '+v.id+' · '+label(v)+'</div><h2>'+title(n)+'</h2>'+
 '<div class="meta"><span>'+show(n.taxon)+'</span><span class="tag">'+(tests(n)?'Reading test':'Atlas candidate')+'</span></div></div>'+
 plate(v)+'<div class="links">'+file(v.image,'Yale TIFF')+ext(v.url,'Yale')+'<a href="../reading-book/index.html#'+v.scan+'">Read page</a></div></article>'+
 '<article class="portrait"><div><div class="kicker">'+esc(shelfTitle(r))+' · '+esc(r.location)+'</div><h2>'+title(r)+'</h2><div class="meta">'+esc(r.title)+(shelf.has(r.id)?' · '+esc(r.date):'')+'</div></div>'+
 plate(r)+'<div class="links">'+(shelf.has(r.id)?shelfPage(shelf.get(r.id),v.scan):'')+file(r.original,'Local original')+ext(r.url,'Online')+'<a href="#ref/'+r.id+'">Find MS 408 parallels</a></div></article></section>'+
 rationale(v,r,p)+'<section class="matches" id="matches"></section>'+evidence(v,r,p)+'</div></div>';
 railList(true);matches();
 $('#rail').oninput=e=>{rail=e.target.value;railScroll=0;railList()};
 $('#group').onchange=e=>{group=e.target.value;railScroll=0;railList()};
 $('#comparison').href=href(vid,rid,reverse);
 document.title=v.folio+' · '+name(r)+' · Herbal comparisons';
}
function controls(obj,handler){
 for(const key in obj){
  const el=$('#'+key);
  el[el.tagName==='INPUT'?'oninput':'onchange']=()=>{obj[key]=el.value;limit=32;handler()};
 }
}
function results(rows,make){
 $('#count').textContent=number(rows.length)+(rows.length===1?' record':' records');
 $('#items').innerHTML=rows.slice(0,limit).map(make).join('')||'<p>No records found. Try a shorter name or clear the filters.</p>';
 $('#more').hidden=rows.length<=limit;
 $('#more').onclick=()=>{limit+=48;results(rows,make)};
}
const resultBox=cls=>'<div class="meta"><p id="count" aria-live="polite"></p><button id="reset">Clear filters</button></div><div class="'+cls+'" id="items"></div><button class="more" id="more">Show more</button>';
const shelfFilters=[['shelf','All shelf manuscripts'],['latest','Latest 29 manuscripts']];
function inVolume(r,book){
 if(book==='latest')return collected(r)?.batch==='Latest 29';
 if(book==='shelf')return shelf.has(r.id);
 return !book||r.book===book;
}
function catalogue(){
 main.innerHTML='<div class="page"><div class="kicker">Manuscript illustrations</div><h1>Plant index</h1><p>Choose an entry to see its MS 408 parallels. To pair it with another drawing, select that drawing in the sidebar. Some comparisons date from the sixteenth century.</p>'+
 '<div class="links"><a href="#index/latest">Latest 29 manuscripts · '+totalOf(additions,'pictures')+' pictures</a><a href="#index/shelf">All shelf manuscripts · '+number(shelf.size)+' pictures</a><a href="#shelf">Coverage of all '+db.shelf.length+' shelfmarks</a></div>'+
 '<div class="bar"><input id="q" aria-label="Search plant index" type="search" placeholder="Plant, spelling, shelfmark, folio…" value="'+esc(filters.q)+'"><select id="book" aria-label="Manuscript">'+books(filters.book,shelfFilters)+'</select><select id="status" aria-label="Picture status">'+
 options([['','All entries'],['links','With name links'],['none','Without name links'],['image','With image'],['missing','No local picture'],['unnamed','Unnamed'],['group','Groups'],['uncertain','Uncertain subjects']],filters.status)+'</select></div>'+resultBox('grid')+'</div>';
 function draw(){
  const {q,book,status}=filters;
  const list=(volumes.has(book)||book==='latest'||book==='shelf')?shelfRows:db.plants;
  const rows=list.filter(r=>inVolume(r,book)&&(!status||status===r.status||status==='links'&&byRef.get(r.id).some(hasName)||status==='none'&&!byRef.get(r.id).some(hasName)||status==='image'&&r.image)&&search(indexText.get(r.id),q));
  results(rows,r=>{
   const linked=byRef.get(r.id).filter(hasName).length;
   const tag=r.status==='uncertain'?'Uncertain · ':r.status==='group'?'Group · ':'';
   return tile(r,'#ref/'+r.id,shelfTitle(r)+' · '+tag+(linked?linked+' linked':'No name link'),title(r),
    esc(r.location)+(shelf.has(r.id)?'<br>'+esc(r.date):'')+(r.taxon&&r.taxon!==name(r)?'<br><i>'+show(r.taxon)+'</i>':''));
  });
 }
 controls(filters,draw);draw();
 $('#reset').onclick=()=>{filters={q:'',book:'',status:''};limit=32;catalogue()};
}
function researchers(){
 const menu=(key,label)=>'<select aria-label="'+label+'" id="'+key+'">'+options([['',label],...[...new Set(prior.map(p=>p[key]))].sort().map(x=>[x,x])],research[key])+'</select>';
 main.innerHTML='<div class="page"><div class="kicker">Names proposed for MS 408</div><h1>Earlier research</h1><p>'+prior.length+' records from notebooks, catalogues, studies and correspondence. Sources often repeat earlier suggestions. “Folio only” leaves the choice of drawing open. <a href="proposals/README.md">Source history</a></p>'+
 '<div class="bar"><input type="search" id="q" aria-label="Search proposals" placeholder="Plant, folio, author…" value="'+esc(research.q)+'">'+menu('author','All contributors')+menu('source','All sources')+
 '<select id="scope" aria-label="Placement">'+options([['','All placements'],['exact','One drawing'],['folio','Folio only'],['unplaced','Unplaced']],research.scope)+'</select></div>'+resultBox('listing')+'</div>';
 function draw(){
  const rows=prior.filter(p=>(!research.source||p.source===research.source)&&(!research.scope||p.scope===research.scope)&&(!research.author||p.author===research.author)&&search(indexText.get(p.id),research.q));
  results(rows,p=>'<div class="line"><div><b>'+show(name(p))+'</b>'+(p.taxon&&p.taxon!==name(p)?'<div><i>'+show(p.taxon)+'</i></div>':'')+'<div class="links">'+esc(p.folio)+' '+(p.scope==='exact'?'':'<span class="tag">'+(p.scope==='folio'?'Folio only':'Unplaced')+'</span>')+'</div><div class="links">'+
  p.targets.split('|').filter(Boolean).map(v=>'<a href="#proposal/'+v+'/'+esc(p.id)+'">'+v+' →</a>').join('')+'</div></div><div>'+esc(p.author)+' '+esc(p.date)+'<div class="small">'+esc(p.source)+'</div><div class="links">'+source(p)+'</div></div><div class="small">'+esc(p.note)+'</div></div>');
 }
 controls(research,draw);draw();
 $('#reset').onclick=()=>{research={q:'',source:'',author:'',scope:''};limit=32;researchers()};
}
function coverage(){
 const filter={q:'',batch:'',result:''};
 main.innerHTML='<div class="page"><div class="kicker">Manuscript shelf</div><h1>Illustration coverage</h1>'+
 '<p>'+totalOf(db.shelf,'views')+' views screened across '+db.shelf.length+' manuscripts. '+totalOf(db.shelf,'added')+' pictures added and '+totalOf(db.shelf,'existing')+' previously indexed pictures retained. Each entry links to the review, including books where no plant picture was found.</p>'+
 '<div class="links"><a href="#index/shelf">Browse pictures</a><a href="../manuscript-shelf/index.html">Open manuscript shelf</a><a href="inputs/shelf/coverage.tsv">Coverage table</a></div>'+
 '<div class="bar"><input id="q" type="search" aria-label="Search reviewed manuscripts" placeholder="Shelfmark, title, place…">'+
 '<select id="batch" aria-label="Acquisition group">'+options([['','All groups'],...Array.from(new Set(db.shelf.map(b=>b.batch)),k=>[k,k])],'')+'</select>'+
 '<select id="result" aria-label="Review outcome">'+options([['','All outcomes'],['plates','Illustrations found'],['none','No qualifying pictures']],'')+'</select></div>'+resultBox('listing')+'</div>';
 function draw(){
  const rows=db.shelf.filter(b=>(!filter.batch||filter.batch===b.batch)&&(!filter.result||(filter.result==='plates')===(+b.pictures>0))&&search(plain([b.shelf,b.book,b.shelfmark,b.title,b.origin].join(' ')),filter.q));
  results(rows,b=>'<div class="line"><div><b>'+esc(b.shelfmark)+'</b> · '+esc(b.title)+'<div class="small">'+esc(b.origin)+'</div></div><div>'+b.views+' views · '+(+b.pictures?'<a href="#index/'+b.book+'">'+b.pictures+' picture'+(+b.pictures===1?'':'s')+'</a>':'No qualifying pictures')+'<div class="small">'+esc(b.batch)+'</div></div><div class="links"><a href="../manuscript-shelf/books/'+b.shelf+'.html#grid">All views</a>'+shelfReview(b)+'</div></div>');
 }
 limit=db.shelf.length;
 controls(filter,()=>{limit=db.shelf.length;draw()});draw();
 $('#reset').onclick=coverage;
}
function sources(){
 const c=db.counts;
 main.innerHTML='<div class="page"><div class="kicker">Offline collection</div><h1>Sources and coverage</h1>'+
 '<p>'+number(c.entries)+' entries across '+c.books+' collections, including '+number(c.images)+' pictures and '+(c.entries-c.images)+' missing images. A collection may be represented by a single plate. Names include uncertain readings and later catalogue identifications.</p>'+
 '<p>We compared every available picture with 134 large drawings and 238 fragments in MS 408. '+number(c.linked)+' entries share a name, spelling or genus with at least one proposal. Image rankings use shape and colour. Only pairs marked “Reviewed” have comparison notes.</p>'+
 '<div class="bar">'+[['#shelf','Shelf coverage'],['README.md','Methods'],['plants.tsv','Plant index'],['drawings.tsv','Drawing summary'],['voynich.tsv','MS 408'],['choices.tsv','All names'],['proposals/proposals.tsv','Earlier research'],['names/keys.tsv','Spelling keys'],['cross-reference.tsv','All links'],['books.tsv','Book list'],['sources.tsv','File checksums']].map(([path,name])=>'<a class="action" href="'+path+'">'+name+'</a>').join('')+'</div>'+
 '<div class="listing">'+db.books.map(b=>'<div class="line"><div><a href="#index/'+b.book+'"><b>'+esc(b.title)+'</b></a><div class="small">'+esc(b.date)+'</div></div><div>'+b.entries+' entries · '+b.pictures+' pictures<div class="small">'+b.named+' with names · '+b.linked+' with name links</div></div><div class="links">'+b.registers.split('|').map(path=>file(notes(path),path.split('/').pop().slice(0,-4)+' notes')+file(path,'Rows')).join('')+'</div></div>').join('')+'</div></div>';
}
function navigate(hash){if(location.hash===hash)route();else location.hash=hash}
function route(){
 const oldY=window.scrollY,oldVid=vid,oldRid=rid;
 const reselect=$('.work')&&oldY>0;
 const [tab,a,b]=location.hash.slice(1).split('/');
 const view=['index','research','sources','drawings','shelf'].includes(tab)?tab:'compare';
 for(const el of document.querySelectorAll('nav a')){
  if(el.id==='comparison'?view==='compare':el.hash==='#'+(view==='shelf'?'sources':view))el.setAttribute('aria-current','page');
  else el.removeAttribute('aria-current');
 }
 document.title='Herbal comparisons · Voynich MS 408';
 if(view==='shelf')coverage();
 else if(view==='index'){filters={q:'',book:a||'',status:''};limit=32;catalogue()}
 else if(view==='drawings')overview();
 else if(view==='research')researchers();
 else if(view==='sources')sources();
 else{
  const prev=vid,wasReverse=reverse;
  reverse=tab==='ref'&&refs.has(a);
  if(reverse){
   rid=a;vid=vs.has(b)?b:byRef.get(a)[0]?.[0]||vid;
  }else if(vs.has(a)){
   vid=a;rid=refs.has(b)?b:byVoy.get(vid)[0][1];
  }
  if(reverse!==wasReverse||(!reverse&&prev!==vid)||!b||tab==='proposal')mode=book=choice='';
  if(tab==='proposal'){rail='';group=''}
  if(tab==='proposal'&&choices.get(vid).some(n=>n.id===b)){
   choice=b;mode='names';book='';
   const row=candidates()[0];
   if(row)rid=row[1];
  }
  if(!candidates().some(isPair)&&tab!=='proposal')mode=book=choice='';
  compare();
 }
 const sameGallery=reselect&&view==='compare'&&tab!=='proposal'&&
  (reverse?rid===oldRid:vid===oldVid);
 window.scrollTo(0,sameGallery?Math.min(oldY,Math.max(0,$('.facing').getBoundingClientRect().height-210)):0);
}
const dlg=$('#zoom'),pan=$('.pan'),image=$('.pan img');
let factor=1,drag=null;
function scale(n){
 const x=(pan.scrollLeft+pan.clientWidth/2)/pan.scrollWidth,y=(pan.scrollTop+pan.clientHeight/2)/pan.scrollHeight;
 factor=Math.max(1,Math.min(6,n));
 image.style.width=image.style.height=(factor*100)+'%';
 pan.scrollTo(x*pan.scrollWidth-pan.clientWidth/2,y*pan.scrollHeight-pan.clientHeight/2);
}
$('#close').onclick=()=>dlg.close();
$('#plus').onclick=()=>scale(factor*1.5);
$('#minus').onclick=()=>scale(factor/1.5);
pan.onpointerdown=e=>{
 if(e.pointerType==='touch')return;
 e.preventDefault();drag=[e.clientX+pan.scrollLeft,e.clientY+pan.scrollTop];pan.setPointerCapture(e.pointerId);
};
pan.onpointermove=e=>{if(drag)pan.scrollTo(drag[0]-e.clientX,drag[1]-e.clientY)};
pan.onpointerup=pan.onpointercancel=()=>{drag=null};
document.addEventListener('click',e=>{
 const link=e.target.closest('a');
 if(link&&link.getAttribute('href')===location.hash&&link.closest('nav')){e.preventDefault();route()}
 const button=e.target.closest('[data-zoom]'),jump=e.target.closest('[data-jump]');
 if(jump){e.preventDefault();const node=$('#'+jump.dataset.jump);window.scrollBy(0,node.getBoundingClientRect().top-90)}
 if(button){
  const id=button.dataset.zoom,r=vs.get(id)||refs.get(id);
  image.src='views/'+id+'.jpg';
  image.alt=$('.tools strong').textContent=(r.folio||r.title)+' · '+(r.location||r.id);
  dlg.showModal();scale(1);
 }
});
window.addEventListener('hashchange',route);
route();

// One view of each drawing, with attributed suggestions and the project's choices apart.
function overview(){
 const c=db.counts;
 const held=db.voy.filter(v=>tests(lead(v)));
 const groups=[...new Set(held.map(v=>lead(v).common))];
 main.innerHTML='<div class="page"><div class="kicker">Voynich MS 408</div><h1>'+c.tests+' plants used in reading tests</h1><div class="held">'+groups.map(name=>{
  const rows=held.filter(v=>lead(v).common===name);
  return '<article><a href="'+href(rows[0].id)+'">'+pic(rows[0])+'</a><div><h3>'+esc(name)+'</h3><div class="small"><i>'+esc(lead(rows[0]).taxon)+'</i></div><div class="links">'+rows.map(v=>'<a href="'+href(v.id)+'">'+label(v)+'</a>').join('')+'</div></div></article>';
 }).join('')+'</div>'+
 '<h2>All '+vs.size+' drawings</h2><p>The atlas ranks candidates for every drawing. Earlier research points to '+c.with_prior+' possible locations, including folio-wide suggestions. '+c.reviewed_drawings+' drawings have side-by-side review notes. <a href="drawings.tsv">Download the table</a></p>'+
 '<div class="bar"><input type="search" aria-label="Find a drawing" placeholder="Folio, name, feature or researcher…" id="dq"><select id="subset" aria-label="Drawings">'+options([['','All drawings'],['H','Large plants'],['F','Fragments'],['review','Reviewed pairs'],['prior','Earlier research'],['none','No earlier proposal']],'')+'</select></div>'+resultBox('listing')+'</div>';
 function draw(){
  const q=$('#dq').value,s=$('#subset').value;
  const rows=db.voy.filter(v=>search(indexText.get(v.id),q)&&(!s||v.id.startsWith(s)||s==='review'&&byVoy.get(v.id).some(isReview)||s==='prior'&&choices.get(v.id).some(outside)||s==='none'&&!choices.get(v.id).some(outside)));
  results(rows,v=>{
   const ns=choices.get(v.id), proposals=ns.filter(outside), links=byVoy.get(v.id);
   return '<div class="line"><div class="row"><a href="'+href(v.id)+'">'+pic(v)+'</a><div><a href="'+href(v.id)+'"><b>'+label(v)+'</b> · '+v.id+'</a><div class="small">'+links.filter(hasName).length+' name links</div>'+(links.some(isReview)?'<span class="tag">Reviewed pictures</span>':'')+'</div></div>'+
   '<div>'+(tests(lead(v))?'<b>Reading test · '+title(lead(v))+'</b>':'')+'<div class="small">Atlas candidates in rank order</div>'+ns.filter(n=>n.order).map(n=>title(n)).join(' · ')+'</div>'+
   '<div><div class="small">Earlier proposals ('+proposals.length+')</div>'+proposals.map(p=>'<a href="#proposal/'+v.id+'/'+p.id+'" title="'+esc(p.author)+'">'+title(p)+'</a>'+(p.scope==='folio'?' (folio only)':'')).join(' · ')+'</div></div>';
  });
 }
 $('#dq').oninput=$('#subset').onchange=()=>{limit=32;draw()};
 $('#reset').onclick=()=>{limit=32;overview()};draw();
}

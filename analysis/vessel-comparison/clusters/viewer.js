const areas = [
  ["edged","f99 and f102r","Decorated cylinders","All 14 have writing inside the outline. Roots stand out in 56 of 60 plant drawings. Compare the fringes and low rings on 22 and 36.",[20,21,22,36],20],
  ["plain","f100–101","Plain tubes","None of the nine has clear writing inside. Leaves stand out in 73 of 86 plant drawings. Many still have small roots.",[27,29,32,33],33],
  ["stack","f102v","Stacked cylinders","Two of four have writing inside. Leaves dominate one panel and roots the other. The broad collar on 43 replaces the thin shaft seen on 42.",[42,43,44,45],45],
  ["ornate","f88–89","Ornate vessels","Knobs, stems and spreading feet recur. Two readers saw both roots and leaves in the same 59 of 66 plant drawings.",[1,8,13,18],1]
];
const profiles=[
  ["column","Single column","An oval top and no narrow connecting stem. Three have projecting feet. Compare the ornament of 23 with the plain sides of 27."],
  ["steps","Broad tiers and feet","A projecting ledge or shoulder, with a broad lower part extending to the feet. This group is the least uniform."],
  ["stem","Main body on a stem","The body draws in to a much narrower support. No. 1 could also count as two linked bodies."],
  ["linked","Two bodies on a narrow link","Both sides of the constriction have substantial height. A lower cylinder could also be a pedestal. Compare 42 with 1."]
];
const get=id=>document.getElementById(id);
const entry=n=>items[n-1];
const gallery=get("gallery"), detail=get("detail");
const by=(field,value)=>items.filter(b=>b[field]===value);
const runs=b=>b.internal_runs===0?"No internal line recorded":b.internal_runs===1?"One internal line":b.internal_runs+" internal lines";
function tile(b,full=false){
 return '<button class="item" data-id="'+b.id+'" title="Open '+b.panel+' · '+runs(b)+'"><img src="'+b.detail+'" alt="Canister '+b.id+'"><b>'+b.id+'</b>'+(full?'<small>'+b.panel+' · '+b.internal_runs+(b.internal_runs===1?' line':' lines')+'</small>':'')+'</button>';
}
function crop(b){
 const [x,y,r,d]=b.context_box,w=r-x,h=d-y;
 return '<span class="window" style="aspect-ratio:'+w+'/'+h+'"><img alt="'+b.context+'" src="'+b.page+'" style="width:'+100*b.width/w+'%;left:'+(-100*x/w)+'%;top:'+(-100*y/h)+'%"></span>';
}
function section(title,caption,list){
 return '<section class="set"><h2>'+title+' · '+list.length+'</h2><p>'+caption+'</p><div class="all">'+list.map(b=>tile(b,true)).join('')+'</div></section>';
}
function show(mode){
 document.querySelectorAll('nav button').forEach(t=>t.setAttribute('aria-pressed',String(t.dataset.sort===mode)));
 if(mode==='areas')gallery.innerHTML=areas.map(([k,place,title,caption,ids,n])=>{
  const members=by('area',k), b=entry(n);
  return '<section class="area"><div class="desc"><span class="loc">'+place+' · '+members.length+' drawings</span><h2>'+title+'</h2><p>'+caption+'</p>'+
   (members.length>4?'<button class="expand" data-area="'+k+'" aria-expanded="false">Show all '+members.length+'</button>':'')+
   '</div><div class="line">'+ids.map(i=>tile(entry(i))).join('')+'</div><button class="frame" data-id="'+n+'">'+crop(b)+b.panel+' · beside no. '+n+'</button></section>';
 }).join('');
 else if(mode==='profile')gallery.innerHTML=profiles.map(([key,title,caption])=>section(title,caption,by('profile',key))).join('');
 else if(mode==='ink')gallery.innerHTML=section('Writing inside','A candidate line may fall in the top oval, on the body or on the base. This does not identify what it names.',items.filter(b=>b.internal_runs))+section('No internal line recorded','Nearby writing may refer to a vessel. Its position alone cannot decide.',items.filter(b=>!b.internal_runs));
 else gallery.innerHTML=Array.from(new Set(items.map(b=>b.scan)),s=>section('Scan '+s,Array.from(new Set(by('scan',s).map(b=>b.panel))).join(' · '),by('scan',s))).join('');
}
let pos=0,order=[];
function choose(n){
 const b=entry(n);
 pos=order.indexOf(n);
 const [l,t,r,d]=b.box;
 get('sheet').innerHTML='<h2 id="selected">'+b.panel+' · Canister '+b.id+'</h2><div class="detail-grid"><a href="'+b.detail+'"><img class="original" alt="Canister '+n+'" src="'+b.detail+'"></a><div><a href="'+b.page+'">'+crop(b)+'</a><p>'+b.context+'</p><div class="inside"><b>'+runs(b)+'</b>'+
 b.inside.map(([start,end,x,y,r,bottom])=>'<br>Ink '+start+'–'+end+' · x'+x+'–'+r+' y'+y+'–'+bottom).join('')+
 '<p>Scan '+b.scan+' · x'+l+'–'+r+' y'+t+'–'+d+' · original pixels</p><p><a href="'+b.page+'">Whole scan</a> · <a href="'+b.tiff+'">Local TIFF</a> · <a href="'+b.yale+'">Yale original</a></p></div></div></div>';
 get('prev').disabled=pos<=0;
 get('next').disabled=pos>=order.length-1;
 if(!detail.open)detail.showModal();
 detail.scrollTop=0;
}
document.querySelector('nav').onclick=e=>{if(e.target.dataset.sort)show(e.target.dataset.sort)};
gallery.onclick=e=>{
 const btn=e.target.closest("button");if(!btn)return;
 if(btn.dataset.area){
  const key=btn.dataset.area, a=btn.closest('.area'), group=by('area',key), expanded=btn.getAttribute('aria-expanded')==='true';
  if(expanded)a.querySelector('.all').remove();
  else a.insertAdjacentHTML('beforeend','<div class="all">'+group.map(b=>tile(b,true)).join('')+'</div>');
  btn.textContent=expanded?'Show all '+group.length:'Hide full group';
  btn.setAttribute('aria-expanded',String(!expanded));return;
 }
 if(btn.dataset.id){
  order=Array.from((btn.closest('.area')?areas.flatMap(([k])=>by('area',k).map(b=>b.id)):Array.from(gallery.querySelectorAll('.item'),q=>+q.dataset.id)));
  choose(+btn.dataset.id);
 }
};
get('close').onclick=()=>detail.close();
get('prev').onclick=()=>choose(order[pos-1]);
get('next').onclick=()=>choose(order[pos+1]);
detail.onkeydown=e=>{
 if(e.key==='ArrowLeft')get('prev').click();
 if(e.key==='ArrowRight')get('next').click();
};
if(location.search==='?plate')document.body.classList.add('plate');
show('areas');

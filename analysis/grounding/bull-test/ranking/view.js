'use strict';
const $=s=>document.querySelector(s), root=$('main');
const lookup=Object.fromEntries(data.windows.map(r=>[r.run,r]));
const single=(k,g)=>data.singles.find(r=>r.slot===k && r.term===g);
const pair=(a,b)=>data.pairs.find(r=>r.A===a && r.B===b);
const noun=g=>g||'unassigned';
function label(k,g){return '<span class="ink'+k+'">'+k+' · '+noun(g)+'</span>'}
function choose(a,b){$('#a').value=a;$('#b').value=b;render()}
function item(k,g){
 if(!g)return '<div class="box"><h3>'+k+' unassigned</h3>This position makes no prediction.</div>';
 const r=single(k,g);
 const result=r.predicted==='0'?'No prediction beyond the bulls':r.hits+' of '+r.predicted+' predicted subjects found';
 return '<div class="box"><h3>'+label(k,g)+'</h3><div>'+result+'</div><div>Missing — '+(r.missing||'none')+'</div><div>Extra — '+(r.extra||'none')+'</div><p class="small">'+r.note+'</p></div>'
}
function evidence(a,b){
 if(!a||!b)return '';
 const m=pair(a,b);
 const lines=[],seen=new Set();
 for(const [ids,title] of [[m.in_order,'Same order'],[m.with_intervening,'Another selected term intervenes'],[m.warning_or_neutral,'Warning or neutral statement'],[m.context_only,'Context needed'],[m.reverse_parallel,'Reversed'],[m.reverse_intervening,'Reversed with intervening term'],[m.reverse_warning,'Reversed warning'],[m.controls,'Control only']]){
  for(const id of ids.split(' ').filter(Boolean)){
   if(seen.has(id))continue;
   seen.add(id);
   const s=data.sources.find(r=>r.id===id);
   lines.push('<div><b>'+title+' · '+id+'</b> &nbsp; '+s.order.split(' ').join(' → ')+'<br>'+s.relation+' <span class="small"><a href="'+s.offline+'">'+s.locator+'</a> · <a href="'+s.online+'">Original</a></span></div>')
  }
 }
 return lines.join('')||'<div>No statement in the selected comparison table links these meanings in either order. The table covers a limited sample.</div>';
}
const key=['13003501','13007703','12500406','5500301','2900201','4800208','8800302','8801205'];
function passages(a,b){
 const scope=$('#scope').value;
 const displayed=scope==='key'?key.map(k=>lookup[k]):data.windows.filter(r=>scope==='A'||scope==='B'?r.slot===scope:scope==='firm'?r.slot==='B'&&r.firm==='1':scope==='plant'?r.slot==='B'&&r.section==='plant':!!r.band);
 $('#examples').innerHTML=displayed.map(r=>{
  const line=r.codes.split(' ').map(k=>k==='-'?'|':k==='?'?'·':label(k,k==='A'?a:b)).join(' ');
  return '<figure class="ex"><h3>'+r.panel+' · '+r.slot+' <span class="small">'+r.run+' / '+r.before+' · '+r.after+'</span></h3>'+
  '<a href="'+r.photo+'"><img loading="lazy" width="330" height="156" src="'+r.photo+'" alt="Yale colour detail of '+r.panel+', run '+r.run+'"></a>'+
  '<div class="glyph small">'+r.context+'</div><div class="words">'+line+'</div><figcaption>'+
  'Ink '+[...new Set(r.ink.split(' '))].join(', ')+'<br>Box '+r.box+' · <a href="'+r.link+'">Visual book</a> · <a href="'+r.local+'">Local scan</a> · <a href="'+r.yale+'">Yale</a></figcaption></figure>'
 }).join('')
}
function render(){
 const a=$('#a').value,b=$('#b').value;
 $('#reading').innerHTML=label('A',a)+label('B',b);
 $('#score').innerHTML=item('A',a)+item('B',b);
 const p=pair(a,b);
 $('#standing').textContent=p?p.errors+' mismatches out of 18 comparisons. '+data.pairs.filter(q=>q.errors===p.errors).length+' assignments have this score. '+(p.same_label==='1'?'This control gives two different groups the same meaning. ':'')+(p.joint_prediction?'Both terms would also be expected on '+p.joint_prediction+'.':'There is no predicted repeat of both terms on a different subject.'):'Single positions are scored separately below.';
 $('#source').innerHTML=evidence(a,b);
 for(const btn of document.querySelectorAll('#matrix button')){
  const on=btn.dataset.a===a && btn.dataset.b===b;
  btn.classList.toggle('chosen',on);btn.setAttribute('aria-pressed',String(on))
 }
 for(const btn of document.querySelectorAll('#single button'))btn.closest('tr').classList.toggle('picked',btn.dataset.b===b);
 passages(a,b)
}
for(const s of [$('#a'),$('#b')]){
 for(const t of ['',...data.terms])s.add(new Option(noun(t),t));
 s.onchange=render;
}
$('#mainPair').innerHTML=key.slice(0,3).map((w,i)=>{
 const r=lookup[w];
 return '<figure><b>'+['Pale bull','Red bull','Star diagram'][i]+' · '+r.panel+'</b><a href="'+r.detail+'"><img src="'+r.detail+'" alt="A then B on '+r.panel+'"></a><figcaption><a href="'+r.local+'">Local scan</a> · <a href="'+r.yale+'">Yale</a></figcaption></figure>'
}).join('');
$('#single tbody').innerHTML=data.singles.filter(r=>r.slot==='B').map(r=>'<tr><td><button data-b="'+r.term+'">'+r.term+'</button></td><td>'+(r.missing||'none')+'</td><td>'+r.hits+'</td><td>'+r.errors+'</td><td>'+single('A',r.term).errors+'</td></tr>').join('');
$('#matrix').innerHTML='<thead><tr><th>A ↓ B →</th>'+data.terms.map(t=>'<th scope="col">'+t+'</th>').join('')+'</tr></thead><tbody>'+data.terms.map(a=>'<tr><th scope="row">'+a+'</th>'+data.terms.map(b=>{
 const d=pair(a,b);
 return '<td><button class="'+(d.errors<=2?'best':d.errors<=5?'mid':'')+'" data-a="'+a+'" data-b="'+b+'" aria-label="A '+a+', B '+b+', '+d.errors+' mismatches'+(d.in_order?', historical parallel':'')+'">'+d.errors+(d.in_order?'<i>●</i>':'')+'</button></td>'
}).join('')+'</tr>').join('')+'</tbody>';
for(const el of document.querySelectorAll('button[data-b]'))el.onclick=()=>{
 choose(el.dataset.a||'',el.dataset.b);$('#trial').scrollIntoView()
};
$('#scope').onchange=render;
$('#reverse').onclick=()=>choose($('#b').value,$('#a').value);
$('#solo').onclick=()=>choose('',$('#b').value);
choose('favourable','planting');

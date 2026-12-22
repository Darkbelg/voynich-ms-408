'use strict';
const $=id=>document.getElementById(id);
const labels={N:'Bare',R:'Returning loop',P:'Projection','?':'Unclear','-':'Disagreement'};
const prefs=['▲','◇▲'];
const labelsOf=code=>[...code].map(c=>labels[c]).join(' / ');
const toOpt=(el,val,label)=>$(el).add(new Option(label,val));
const size=8;
let offset=0;
for(const value of new Set(entries.map(r=>r.next)))toOpt('after',value,value==='|'?'End of group':value);
for(const value of new Set(entries.map(r=>r.panel)))toOpt('folio',value,value);
function include(r){
 const s=$('sample').value;
 if(s==='main'&&r.sample==='supplement')return false;
 if(s!=='main'&&s!=='all'&&(!r.exact.endsWith(s.slice(-1))||(s.startsWith('extra')&&r.sample!=='supplement')))return false;
 if($('after').value&&r.next!==$('after').value)return false;
 if($('folio').value&&r.panel!==$('folio').value)return false;
 if($('firm').checked&&r.firm!=='1')return false;
 return !$('right').checked||r.right==='R';
}
function selectPhoto(r){
 const p=$('prefix').value;
 const ok=p==='all'||(p==='two'?prefs.includes(r.prefix):p==='other'?!prefs.includes(r.prefix):r.prefix===p);
 const t=$('tip').value;
 return ok&&(!t||(t==='other'?!['R','N'].includes(r.left):t===r.left));
}
function summary(list,p){
 const group=list.filter(r=>r.prefix===p);
 const a=group.filter(r=>r.left==='R').length,b=group.filter(r=>r.left==='N').length;
 const pc=a+b?100*a/(a+b):0;
 return `<div><div class="line"><strong>${p==='▲'?'Oval':'Drop and oval'} · ${p}</strong><span>${a+b?a+' / '+(a+b)+' · '+pc.toFixed(1)+'%':'No definite cases'}</span></div>
 <div class="bar" aria-hidden="true">${a+b?'<b style="width:'+pc+'%"></b><i style="flex:1"></i>':''}</div>
 <span class="inkR">${a} looped</span> · <span class="inkN">${b} bare</span> · ${group.length-a-b} other</div>`;
}
function card(r){
 const glyphs=r.signs.slice(0,+r.at)+'<u>■</u>'+r.signs.slice(+r.at+1);
 return `<article class="item"><div class="line"><b>${r.panel} · ${r.segment}</b><strong class="ink${r.left}">${labels[r.left]}</strong></div>
 <a href="${r.photo}"><img width="580" style="height:auto;aspect-ratio:580/242" src="${r.photo}" alt="Yale ${r.panel}, ink ${r.ink}. Left tip ${labels[r.left]}"></a>
 <div class="line"><span class="symbol">${glyphs}</span><small>Ink ${r.ink}</small></div>
 <details><summary>Readers and source</summary>
 <p>Left / right<br>A · ${labelsOf(r.a)}<br>B · ${labelsOf(r.b)}</p>
 <p class="small">Box ${r.box} px · ${r.firm==='1'?'Firm edges':'Possible boundary'}</p>
 <div class="line"><a href="${r.platefile}">Sheet ${r.batch}.${r.plate}, tile ${r.tile}</a><a href="${r.file}">Local scan</a><a href="${r.yale}">Yale</a></div>
 </details></article>`;
}
function draw(){
 const chosen=entries.filter(include);
 $('counts').innerHTML=prefs.map(p=>summary(chosen,p)).join('');
 $('basis').textContent='Fraction with a left loop among agreed bare or looped forms. '+($('sample').value==='all'?'The combined set oversamples the two bull endings.':'Photo filters below do not change these comparisons.');
 const group=chosen.filter(selectPhoto);
 const stop=Math.min(offset+size,group.length);
 $('status').textContent=group.length?(offset+1)+'–'+stop+' of '+group.length:'No photographs for this selection';
 $('prev').disabled=offset===0;
 $('next').disabled=stop===group.length;
 $('cards').innerHTML=group.slice(offset,stop).map(card).join('');
}
for(const el of document.querySelectorAll('#browse select,#browse input'))el.onchange=()=>{offset=0;draw()};
$('reset').onclick=()=>{for(const el of document.querySelectorAll('#browse select'))el.selectedIndex=0;$('right').checked=true;$('firm').checked=false;offset=0;draw()};
$('prev').onclick=()=>{offset-=size;draw()};
$('next').onclick=()=>{offset+=size;draw()};
const aa=pairs.filter(r=>r.groups==='A A');
for(const row of aa)toOpt('jump',row.id,row.id+' · '+row.panel+' · segment '+row.segment);
function show(){
 const row=aa[$('jump').selectedIndex];
 const photo='pairs/'+row.id.padStart(2,'0')+'.png';
 const ref=entries.find(r=>r.ink===row.one);
 $('pairbox').innerHTML=`<a href="${photo}"><img alt="${row.panel} · two groups on segment ${row.segment}" src="${photo}"></a>
 <div class="line"><strong>Left tips · ${labelsOf(row.left)}</strong><span>Right tips · ${labelsOf(row.right)}</span></div>
 <p class="small">Ink ${row.one} and ${row.two}. ${row.firm==='11'?'Both have firm edges.':'At least one edge is tentative.'}</p>
 <div class="line"><a href="${ref.file}">Local scan</a><a href="${ref.yale}">Yale</a><a href="pairs/a.md">Reader A</a><a href="pairs/b.md">Reader B</a></div>`;
}
$('jump').value='10';$('jump').onchange=show;
$('again').onclick=()=>{$('jump').selectedIndex=($('jump').selectedIndex+1)%aa.length;show()};
draw();show();

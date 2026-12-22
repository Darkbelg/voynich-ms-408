'use strict'
const $=id=>document.getElementById(id)
const e=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const links=(a,b)=>'<a href="'+e(a)+'">Local source</a> · <a href="'+e(b)+'">Original</a>'
function ink(s){
 const r=spokes[s-1], src='plates/'+r.crop, ids=r.ink.split(' '), forms=r.forms.split(' ')
 return '<div class="ink"><h3>Spoke '+s+'</h3><a href="'+src+'"><svg viewBox="-145 -65 290 130" role="img" aria-label="Spoke '+s+' rotated for reading"><image href="'+src+'" width="560" height="560" x="'+(-r.x)+'" y="'+(-r.y)+'" transform="rotate('+(-r.angle)+')"/></svg></a>'+
 '<span class="forms" title="'+r.forms+'">'+forms.map(c=>atlas.key[c]).join('')+'</span><small>'+r.forms+
 '<br><a href="../../reading-book/index.html#126/'+ids[0]+'/0">'+ids[0]+'–'+ids.at(-1).slice(-3)+'</a> · <a href="'+src+'">Unrotated</a> · '+r.angle+'° CCW</small></div>'
}
function evidence(key,t){
 const r=ledgers[key][t-1]
 let body='',ref=''
 if(key==='Kankaf'){
  const ids={12:['Bath and bloodletting',23],14:['Bathing',28],27:['Bloodletting',51]}
  if(ids[t]){
   const [label,num]=ids[t], w=ledgers.KankafWindows.find(x=>x.detail==='views/'+num+'.jpg')
   body='<strong>'+label+'</strong><br><em lang="es">'+e(w.castilian)+'</em>'
   ref='<a href="../stations-d/'+w.detail+'">f. '+w.folio+w.column+'</a> · '+links('../stations-d/'+w.local,w.original_viewer)
  }else{
   const notes=ledgers.KankafWindows.filter(x=>+x.station===t).map(w=>w.note)
   body=e(notes.join(' ')||r.other)
   ref=links('../stations-d/'+r.local,r.original_viewer)
  }
 }else if(key==='Stars'){
  body='<strong>'+e(r.name)+'</strong><br>'+e(r.feature)+'<br>Stars '+e(r.stars)+' · Weather period '+e(r.naw_first)+' '+e(r.naw_unit)
  ref=links('../stations-c/'+r.local,r.original_url)
 }else if(key==='Agrippa'){
  body='<strong>'+e(r.name)+'</strong><br>'+e(r.english)
  ref='<a href="../stations-b/README.md">Source guide</a> · <a href="../stations-b/readings.tsv">Latin</a>'
 }else{
  body='<strong>'+e(r.name)+'</strong> · '+e(r.section)+'<br>'+e(r.glosses||r.note)
  ref=links('../stations-a/'+r.local,r.original)
 }
 return '<div class="source">'+(key==='Stars'?'Ibn Qutayba':key==='Kankaf'||key==='Agrippa'?key:key==='India'?'Picatrix I.iv':'Picatrix IV.ix')+' · Station '+t+'</div><p>'+body+'</p><p class="sub">'+ref+'</p>'
}
function pair(s,t,k){return '<article>'+ink(s)+evidence(k,t)+'</article>'}
$('sample').innerHTML=[[2,14],[28,12],[15,27]].map(([s,t])=>pair(s,t,'Kankaf')).join('')
$('start').innerHTML=spokes.map(x=>'<option>'+x.slot+'</option>').join('')
const wrap=i=>(i+56)%28+1
function render(){
 const k=$('source').value,a=+$('start').value,d=+$('step').value,h=$('scope').value
 const stations={Kankaf:[14,12,27],Pliny:[9,19,10],India:[22,23,27],Stars:[20,21,22],Agrippa:[14,23,27]}
 const choose=h==='all'?spokes.map(x=>+x.slot):h==='repeats'?[3,4,20,14,21,25,5,8,10,18]:stations[k].map(t=>wrap((t-a)*d))
 $('detail').innerHTML='Spoke 1 faces station '+a+'. The next spoke faces '+wrap(a-1+d)+'. '+
 '<a href="../stations-'+({Kankaf:'d',Pliny:'a',India:'a',Stars:'c',Agrippa:'b'})[k]+'/README.md">Historical notes and limits</a>'
 $('results').innerHTML=choose.map(s=>pair(s,wrap(a-1+(s-1)*d),k)).join('')
}
function pick(p){
 const [k,a,d]=p.split(' ')
 $('source').value=k;$('start').value=a;$('step').value=d;$('scope').value=k==='Stars'?'repeats':'test';render()
}
document.querySelectorAll('select').forEach(n=>n.addEventListener('change',render))
document.querySelectorAll('[data-pick]').forEach(n=>n.addEventListener('click',()=>pick(n.dataset.pick)))
pick('Kankaf 23 1')

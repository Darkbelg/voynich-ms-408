'use strict'
const $=id=>document.getElementById(id)
const source=matches.find(h=>h.marks[0][0]===178110001)
const scopes=['Within a line','Whole group','Firm edges','Across lines']
const options=['Exact','Position 1','Position 2','Position 3','Position 4','Position 5','Position 6','Any one']
const num=x=>String(x)
function position(h,strict){
 if(!strict)return h.position
 const diff=h.marks.map((m,i)=>(m[2]||m[1])===source.marks[i][1]?0:i+1).filter(Boolean)
 return diff.length>1?-1:diff[0]||0
}
function keep(h,scope,pos,strict=false,extra=false){
 const p=position(h,strict)
 if(p<0||(!p&&extra)||(p&&pos!==7&&p!==pos))return false
 return [h.layout!=='line break',h.layout==='whole',!!h.firm,true][scope]
}
function card(h,strict){
 const p=position(h,strict)
 const d=p?'Position '+p+' · '+(h.marks[p-1][2]||h.marks[p-1][1]):'Exact'
 const line=h.kind+' '+h.row+(h.row===h.end_row?'':'–'+h.end_row)
 const label=h.folio+' · '+line
 const pics=h.plates.map(([path,l,t,w,b])=>'<a href="'+path+'"><img loading="lazy" src="'+path+'" width="'+w+'" height="'+b+'" alt="Yale detail of '+label+'"></a>').join('')
 const type=h.layout==='whole'?h.firm?'Whole · firm edges':'Whole · doubtful space':h.layout==='inside'?'Inside a longer group':h.layout==='spans groups'?'Spans groups':'Crosses lines'
 const warning=h.tentative?'Tentative sign '+h.tentative:h.marks[0][0]===123063001?'Extra cup disputed':h.marks[0][0]===126072001?'Ring uncertain':''
 return '<article><div class="line"><h3>'+label+'</h3><span class="accent">'+d+'</span></div>'+
 '<span class="forms" title="'+h.recorded+'">'+h.glyphs+'</span>'+pics+'<small>'+type+(warning?' · <strong>'+warning+'</strong>':'')+'</small>'+
 '<div class="links"><a href="'+h.visual+'">Ink '+h.marks[0][0]+'</a> · <a href="'+h.reader+'">Reading book</a> · <a href="'+h.local+'">Local TIFF</a> · <a href="'+h.yale+'">Yale</a></div>'+
 '<details><summary>Location and gaps</summary><small>Scan '+h.scan+' · '+h.boxes+'<br>Ink '+h.ink+(h.aliases?' · Aliases '+h.aliases:'')+
 '<br>Runs '+h.runs+'<br>Left '+h.before+' · Right '+h.after+(h.internal?'<br>Breaks after '+h.internal:'')+'</small></details></article>'
}
function draw(){
 const s=+$('scope').value, p=+$('pos').value, scan=+$('scan').value, section=$('section').value
 const strict=$('strict').checked
 $('extra').disabled=!p
 const rows=matches.filter(h=>keep(h,s,p,strict,p&&$('extra').checked)&&
  (!scan||scan===h.scan)&&(section==='all'||h.section===section)&&(!$('sure').checked||!h.tentative))
 const whole=rows.filter(h=>h.layout==='whole').length
 $('counts').textContent=rows.length+' matches · '+new Set(rows.map(h=>h.scan)).size+' scans · '+whole+' whole groups'
 $('results').innerHTML=rows.map(h=>card(h,strict)).join('')
 for(const el of document.querySelectorAll('td button'))el.setAttribute('aria-pressed',el.dataset.cell===s+'-'+p&&!scan&&section==='all'&&!strict&&!$('extra').checked&&!$('sure').checked?'true':'false')
}
function reset(s=0,p=7,scan=0){
 $('scope').value=num(s);$('pos').value=num(p);$('scan').value=num(scan);$('section').value='all'
 for(const k of ['strict','extra','sure'])$(k).checked=false
 draw()
}
function mount(){
 $('target').textContent=source.glyphs
 scopes.forEach((v,i)=>$('scope').add(new Option(v,i)))
 options.forEach((v,i)=>$('pos').add(new Option(v,i)))
 $('scan').add(new Option('All scans',0))
 for(const n of new Set(matches.map(h=>h.scan))){
  const names=new Set(matches.filter(h=>h.scan===n).map(h=>h.folio))
  $('scan').add(new Option(n+' · '+[...names].join(', '),n))
 }
 $('matrix').innerHTML=scopes.map((label,s)=>'<tr><th>'+label+'</th>'+options.map((name,p)=>
  '<td><button data-cell="'+s+'-'+p+'" title="'+label+' · '+name+'">'+matches.filter(h=>keep(h,s,p)).length+'</button></td>').join('')+'</tr>').join('')
 for(const cell of document.querySelectorAll('td button'))cell.onclick=()=>{
  reset(...cell.dataset.cell.split('-').map(Number))
  $('list').scrollIntoView()
 }
 for(const el of document.querySelectorAll('select,input'))el.onchange=draw
 for(const el of document.querySelectorAll('[data-preset]'))el.onclick=()=>{
  const n=+el.dataset.preset
  reset(n===181?1:0,n===181?3:7,n)
 }
 $('reset').onclick=()=>reset()
 reset()
}
if(typeof document!=='undefined')mount()

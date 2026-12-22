'use strict'
const $=id=>document.getElementById(id)
const book=(s,p,i)=>'../../parallel/index.html#'+s+'/'+p+'/'+i
const photo={
 label68:['No. 68 · f. 99r',175,0,175102001,'005'],
 label76:['No. 76 · f. 99r',175,0,175111001,'005'],
 '3v':['f. 3v',8,0,8010021,'025'],
 label132:['No. 132 · f. 100v',178,1,178102001,'004'],
 earlier3r:['f. 3r · line 16',7,0,7017006,'009'],
 last3r:['f. 3r · line 20',7,0,7024012,'015'],
 '5v':['f. 5v',12,0,12001019,'022'],
 '115r':['f. 115r',203,0,203045018,'021'],
 label140:['No. 140 · f. 100v',178,1,178110001,'006'],
 '44v':['f. 44v · line 5',88,0,88005024,'029'],
 '93r':['f. 93r',167,0,167016009,'014'],
 '30v':['f. 30v',60,0,60010009,'014'],
 '68r2':['f. 68r2 · beside a star',123,2,123063001,'006'],
 '69v':['f. 69v · diagram',126,1,126072001,'007'],
 '105r':['f. 105r',187,0,187010010,'015'],
 label222:['No. 222 · f. 102v2',181,0,181110001,'005'],
 '94r':['f. 94r',169,0,169007010,'014'],
 label81:['No. 81 · f. 99r',175,0,175117001,'005'],
 '44v2':['f. 44v · line 7',88,0,88007016,'020'],
 '101r-triple':['f. 101r',178,2,178014041,'048'],
 '47r-triple':['f. 47r',93,0,93003001,'008'],
 '100r-long':['f. 100r',177,0,177003010,'027'],
 '96r-long':['f. 96r',173,0,173002015,'032'],
 '3r':['f. 3r',7,0,7019012,'025'],
 '102r1':['f. 102r1',180,2,180018018,'031']
}
const source=new Map(bookData.sources.map(([n,path,url])=>[n,[path,url]]))
for (const el of document.querySelectorAll('[data-photos]')){
 el.innerHTML=el.dataset.photos.split(',').map(name=>{
  const [cap,n,p,i,end]=photo[name], [path,url]=source.get(n)
  return '<figure><a href="'+name+'.png"><img alt="'+cap+'" src="'+name+'.png"></a><figcaption>'+cap+' · <a href="'+book(n,p,i)+'">'+i+'–'+end+'</a><small><a href="'+path+'">Local TIFF</a> · <a href="'+url+'">Yale</a></small></figcaption></figure>'
 }).join('')
}
const section=new Map(bookData.pages.map(([f,n,p,s])=>[f,s]))
for (const [f,n,p,s] of bookData.pages) $(s==='H'?'plant':'ingredient').add(new Option(f,f))
const controls=['plant','ingredient','labels','mode','gaps']
let view=[],offset=0
const clip=(a,n=3)=>a.slice(0,n).join(', ')+(a.length>n?' +'+(a.length-n):'')
function collect(){
 const [plant,ingredient,labels,mode,gaps]=controls.map(id=>$(id).value)
 view=[]
 for (const [base,list] of bookData.words){
  const split=new Map()
  for (const r of list){
   const key=mode==='pooled'?base:r[mode==='literal'?6:7]
   if(!split.has(key))split.set(key,[])
   split.get(key).push(r)
  }
  for(const [key,all] of split){
   const picked=all.filter(r=>!gaps||r[4])
   const ii=picked.filter(r=>section.get(r[0])==='I'&&(!ingredient||r[0]===ingredient)&&(!labels||r[5]))
   const hh=picked.filter(r=>section.get(r[0])==='H'&&(!plant||r[0]===plant))
   if (ii.length&&hh.length)view.push({form:mode==='pooled'?base:all[0][6],details:mode==='detail'?key:'',ii,hh,all,other:all.filter(r=>!ii.includes(r)&&!hh.includes(r))})
  }
 }
 view.sort((a,b)=>a.all.length-b.all.length||b.form.length-a.form.length)
 const sum=k=>view.reduce((t,v)=>t+v[k].length,0)
 $('counts').textContent=view.length+' shared forms  ·  '+sum('ii')+' ingredient occurrences  ·  '+sum('hh')+' full-plant occurrences'
 $('list').replaceChildren()
 offset=0
 display()
}
function renderLinks(title,runs){
 if (!runs.length)return ''
 return '<p><b>'+title+'</b><br>'+runs.map(([f,s,p,i,firm,id])=>'<a href="'+book(s,p,i)+'">'+(id?'#'+id+' · ':'')+f+' · '+i+(firm?'':' ?')+'</a>').join(' ')+'</p>'
}
function display(){
 const end=Math.min(offset+30,view.length)
 for(;offset<end;offset++){
  const {form,details,ii,hh,all,other}=view[offset]
  const row=document.createElement('details')
  const labels=[...new Set(ii.map(x=>x[5]).filter(Boolean))].map(id=>'#'+id)
  const panels=arr=>clip([...new Set(arr.map(x=>x[0]))])
  const heading='<summary><span class="form">'+form+'</span><span>'+(labels.length?clip(labels):panels(ii))+'</span><span>'+panels(hh)+'</span><span class="muted">'+all.length+' in book &nbsp; +</span></summary>'
  row.innerHTML=heading
  row.addEventListener('toggle',()=>{
   if(!row.open||row.childElementCount>1)return
   row.insertAdjacentHTML('beforeend',(details?'<p>'+details+'</p>':'')+renderLinks('Ingredients',ii)+renderLinks('Full plants',hh)+renderLinks('Elsewhere or outside the current filter',other))
  })
  $('list').append(row)
 }
 $('more').hidden=offset===view.length
}
$('more').onclick=display
for(const id of controls) $(id).onchange=collect
$('reset').onclick=()=>{for(const id of controls)$(id).selectedIndex=0;collect()}
const params=new URLSearchParams(location.search)
for (const id of controls) if(params.has(id)&&[...$(id).options].some(o=>o.value===params.get(id)))$(id).value=params.get(id)
collect()

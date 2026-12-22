'use strict'
const get=id=>document.getElementById(id)
function el(tag,css='',value=''){
  const e=document.createElement(tag)
  e.className=css
  e.textContent=value
  return e
}
function link(text,href,css=''){
  const node=el('a',css,text)
  node.href=href
  return node
}
const labels={
  inspect:'Both suggest a change',different:'Readers differ',tentative:'Tentative reading',
  support:'Both support the book',single:'One reading', '':'Awaiting readers',
  strong:'Strong image flag',check:'Other image flag',no_flag:'No image flag'
}
function describe(code){
  if(code==='NONE')return 'Part of a neighbour'
  if(!code || code==='?')return 'Unresolved'
  return code.split('+').map(c=>(signNames[c]||'')+' '+c).join('  ')
}
const patterns=survey.map(row=>row[2].filter(m=>m[4]).map(m=>m[3].replace('?','')).join('+'))
for(const [n,[f]] of Object.entries(refs))get('scan').add(new Option(n+' · '+f,n))
for(const codes of [...new Set(patterns)].sort((a,b)=>a.length-b.length || a.localeCompare(b)))
  get('shape').add(new Option(describe(codes),codes))
function card(i){
  const [s,line,marks,kind,flags,joint,each,share,cx,cy,angle,status,notes,decision]=survey[i]
  const [folio,local,yale]=refs[s], number=String(1+Math.floor(i/24)).padStart(4,'0')
  const box=el('article'), head=el('div','line'), ink=el('div','ink'), rect=el('div','highlight')
  box.dataset.site=i+1
  head.append(el('h2','',folio+(line?' · line '+line:'')),link('Site '+(i+1),'#site/'+(i+1)))
  const img=el('img')
  img.alt='Colour scan '+s+', centre '+cx+', '+cy
  img.src='plates/'+number+'.png'
  img.style.left=-(i%4)*100+'%'
  img.style.top=-Math.floor((i%24)/4)*100+'%'
  rect.hidden=true
  ink.append(img,rect)
  const signs=el('div','symbols')
  for(const [id,p,sign,code,target,x,y,w,h] of marks){
    const a=link(sign,'../parallel/index.html?lines#'+s+'/0/'+id+'/'+p,target?'chosen':'')
    a.title='Ink '+id+' · part '+p+' · '+code
    a.append(el('small','',code))
    function highlight(){
      rect.hidden=false
      Object.assign(rect.style,{left:(x-w/2)/214*100+'%',top:(y-h/2)/118*100+'%',width:w/214*100+'%',height:h/118*100+'%'})
    }
    a.onfocus=a.onmouseenter=highlight
    a.onblur=a.onmouseleave=()=>{rect.hidden=true}
    signs.append(a)
  }
  const numbers=marks.filter(m=>m[4]).map(m=>m[0]+(m[1]>1?'.'+m[1]:''))
  box.append(head,ink,signs,el('div','note','Ink '+numbers.join(' · ')))
  if(decision){
    const changed=decision[0]==='revised'
    const phrase=changed?'Now in the book':'Open · '+describe(notes[0][0])+' proposed'
    const out=el('div',changed?'case now':'case focus',phrase)
    if(changed)for(const [id,p,sign,code] of decision[4]){
      const target=link(sign+' '+code,'../parallel/index.html?lines#'+s+'/0/'+id+'/'+p)
      target.title='Ink '+id+' · part '+p
      out.append(target)
    }
    box.append(out)
  }
  const text=status==='inspect'||status==='tentative'?' · '+describe(notes[0][0]):''
  if(!decision)box.append(el('div',status==='inspect'?'case focus':'case',labels[status]+text))
  const detail=el('details')
  detail.append(el('summary','',(status?'Readings · ':'')+labels[kind]))
  if(decision)detail.append(el('p','',decision[1]),link('Enlargement · tile '+decision[3],decision[2]))
  notes.forEach((v,j)=>{
    if(!v)return
    const p=el('p')
    p.append(el('b','',(j?'B':'A')+' · '+describe(v[0])+' · '+v[1]),el('br'),v[2])
    detail.append(p)
  })
  detail.append(el('p','note','Image comparison of the whole stretch · '+describe(joint)+'\nIndividual boxes · '+describe(each)+(share?'\nLargest alternative vote · '+Math.round(share*100)+'%':'')+(flags?'\n'+flags.replaceAll('_',' '):'')))
  detail.lastChild.style.whiteSpace='pre-line'
  detail.append(el('p','note','Scan '+s+' · centre ('+cx+', '+cy+') · '+angle+'° · tile '+(i%24+1)))
  const links=el('div','links')
  links.append(link('Local TIFF',local),link('Yale',yale),link('Sheet '+number,img.src))
  detail.append(links)
  box.append(detail)
  return box
}
const keys=['filter','scan','shape','search']
function change(page=1){
  const [f,s,c,q]=keys.map(k=>get(k).value.trim())
  const query=[s,encodeURIComponent(c),encodeURIComponent(q)].join('/').replace(/\/+$/,'')
  const url='#'+f+(query||page!==1?'/'+page:'')+(query?'/'+query:'')
  history.replaceState(null,'',url)
  render()
}
function render(){
  const [filter='all',p,scan='',shape='',search='']=location.hash.slice(1).split('/')
  const single=filter==='site'
  const f=single?'all':filter||'all'
  keys.forEach((k,i)=>{get(k).value=[f,scan,decodeURIComponent(shape),decodeURIComponent(search)][i]})
  const q=get('search').value
  const indices=[]
  survey.forEach(([s,,marks,flag,,,,,,,angle,status,,decision],i)=>{
    if(single && i+1!==Number(p))return
    if(f==='revised'?decision?.[0]!=='revised':f==='open'?!decision || decision[0]==='revised':f==='paired'?!status||status==='single':f==='angle'?!angle:f!=='all' && f!==flag && f!==status)return
    if(scan && String(s)!==scan || shape && patterns[i]!==get('shape').value)return
    if(q && !marks.some(m=>m[4] && m[0].includes(q)))return
    indices.push(i)
  })
  const n=indices.length, page=single?1:Math.max(1,Math.min(+p||1,Math.ceil(n/6))), start=6*(page-1)
  get('cards').replaceChildren(...indices.slice(start,start+6).map(card))
  get('summary').textContent=n?(start+1)+'–'+Math.min(start+6,n)+' of '+n+' locations':'No matching locations'
  get('prev').disabled=page===1
  get('next').disabled=start+6>=n
  get('prev').onclick=()=>change(page-1)
  get('next').onclick=()=>change(page+1)
}
for(const k of keys)get(k).oninput=()=>change()
get('clear').onclick=()=>{history.replaceState(null,'','#all');render()}
window.addEventListener('hashchange',render)
render()

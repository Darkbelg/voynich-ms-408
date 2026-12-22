'use strict'
const $=id=>document.getElementById(id)
const {pages,key,variants}=manuscript
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const num=n=>n.toLocaleString('en-US')
const base=code=>code.replace(/[a-z]$/,'')
const isFlag=code=>code==='?'||code==='!'
const shape=code=>isFlag(code)?code:variants[code]?.symbol || key[base(code)] || '?'
const books=new URL('../parallel/index.html#',document.baseURI).href
const sourceLink=m=>books+m.p.scan+'/0/'+m.ink+(m.part?'/'+m.part:'')
const title=p=>p.label.replaceAll(' (part)','').replace(' (part of 85-86 foldout)','').replace('85r 86v','85r and 86v')
const folio=p=>/^\d/.test(p.label)?'f'+title(p):title(p)
const names={line:'Line',ring:'Ring',turned:'Row',label:'Segment'}
const kindTitles={line:'Straight lines',ring:'Circular writing',turned:'Turned writing',label:'Detached groups'}
const where=r=>names[r.kind]+' '+r.n
const icon=id=>'<svg aria-hidden="true"><use href="#'+id+'"/></svg>'
const groupText=marks=>marks.map(m=>m.glyph).join('')
const boundaryGlyph={space:'·',stop:'¶',none:''}
const earlierTrial=()=>$('spacing').value==='earlier'
const visibleBoundary=m=>earlierTrial()?m.earlierProposal:m.boundary
const unresolved=m=>m.grade==='open' && !m.boundaryEdited
const gradeLabel={strong:'Strong',tentative:'Tentative',open:'Open',joined:'Joined'}
const proposalLabel=m=>gradeLabel[m.grade]+(m.proposal==='none'?'':m.proposal==='space'?' · word space':' · sentence end')
const reasons={
 wide:'Wide gap between indexed groups.',join:'Writing resumes after an interruption.',
 clear:'Clear recorded gap', possible:'Doubtful recorded gap',
 layout:'Entry boundary from the page layout. See the page notes.',
 inside:'Physical ending inside an indexed row. Check the original photograph.',
 star:'At least 15% left blank before a star-aligned start',
 reviewed:'Star-aligned start on the next line, reviewed against the photograph',
 upper:'Short last line above the flower',lower:'Short last line below the flower'
}
const codes=marks=>marks.map(m=>m.variant||m.code)
const basis=marks=>marks.map(m=>isFlag(m.code)?m.code:key[m.code]).join('')
const textPages=[]
const perPage=6
let page, query=[], focus=null, results=[], offset=0, size=0, fitSize=0, timer
let drag=null, anchor=null
const pageArea=$('page')
let pinned=null, inspected=null, activeBox=null, photo=null
const plateURL=p=>'../parallel/plates/'+String(p.scan).padStart(3,'0')+'.jpg'
function bounds(marks,pad=14){
 const p=marks[0].p
 const boxes=marks.map(m=>m.box)
 return [Math.max(0,Math.min(...boxes.map(b=>b[0]))-pad),
         Math.max(0,Math.min(...boxes.map(b=>b[1]))-pad),
         Math.min(p.width,Math.max(...boxes.map(b=>b[2]))+pad),
         Math.min(p.height,Math.max(...boxes.map(b=>b[3]))+pad)]
}
// All views use one unrotated source in original photograph pixels.
function cropStyle([l,t,r,b]){
 const w=r-l,h=b-t
 return 'aspect-ratio:'+w+'/'+h+';background-size:'+(100*page.width/w)+'% '+(100*page.height/h)+
  '%;background-position:'+(100*l/(page.width-w||1))+'% '+(100*t/(page.height-h||1))+'%'
}
function boxStyle([l,t,r,b],[x,y,u,v]){
 return 'left:'+100*(l-x)/(u-x)+'%;top:'+100*(t-y)/(v-y)+'%;width:'+100*(r-l)/(u-x)+'%;height:'+100*(b-t)/(v-y)+'%'
}
function stripHTML(row){
 const box=row.crop=bounds(row.marks)
 const w=box[2]-box[0],h=box[3]-box[1]
 const max=Math.min(w*.74,360*w/h)
 return '<div class="photo strip" role="img" aria-label="Original '+where(row).toLowerCase()+
   '" style="width:min(var(--room),'+max+'px);'+cropStyle(box)+'"><i class="outline" hidden></i></div>'
}
function showPhoto(){
 const scan=page
 page.whole=[0,0,page.width,page.height]
 $('originalTitle').textContent=folio(page)+' · Original'
 $('localTiff').href=new URL('../../'+page.source,document.baseURI).href
 $('yale').href=page.yale
 $('full').className='photo'
 $('full').style.cssText=cropStyle(page.whole)
 $('full').innerHTML='<i class="outline" hidden></i>'
 $('missing').hidden=true
 document.body.classList.remove('unavailable')
 document.body.style.removeProperty('--plate')
 const eventImage=photo=new Image()
 eventImage.onload=()=>{
  if(page!==scan || photo!==eventImage)return
  if(photo.naturalWidth!==page.width || photo.naturalHeight!==page.height){photo.onerror();return}
  document.body.style.setProperty('--plate','url("'+plateURL(page)+'")')
 }
 photo.onerror=()=>{
  if(page!==scan || photo!==eventImage)return
  $('missing').hidden=false
  document.body.classList.add('unavailable')
 }
 photo.src=plateURL(page)
 pinned=inspected=activeBox=null
 $('inspectInk').hidden=!page.all.length
 $('backText').disabled=!page.all.length
 inspect(page.all[0])
}
function inspect(m){
 if(!m || m===inspected)return
 if(inspected)inspected.el.classList.remove('linked')
 if(activeBox)activeBox.hidden=true
 inspected=m
 m.el.classList.add('linked')
 activeBox=m.row.strip.querySelector('.outline')
 activeBox.style.cssText=boxStyle(m.box,m.row.crop)
 activeBox.hidden=false
 const full=$('full').firstElementChild
 full.style.cssText=boxStyle(m.box,page.whole)
 full.hidden=false
 const [l,t,r,b]=m.box
 const w=Math.max(150,r-l+36,(b-t+26)*1.85),h=w/1.85
 const x=Math.max(0,Math.min(page.width-w,(l+r-w)/2)),y=Math.max(0,Math.min(page.height-h,(t+b-h)/2))
 const crop=[x,y,x+w,y+h]
 $('inkLine').textContent=folio(page)+' · '+where(m.row)
 $('inkCode').textContent=(m.variant||m.code)+(m.tentative?' · tentative':'')
 $('detail').className='photo'
 $('detail').style.cssText=cropStyle(crop)
 $('detail').innerHTML='<i class="outline" style="'+boxStyle(m.box,crop)+'"></i>'
 $('detail').href=$('inkLink').href=sourceLink(m)
 $('inkLink').textContent='Ink '+[m.ink,...m.aliases].join(' + ')+(m.part?' · part '+m.part:'')+' ↗'
 $('inkLink').title=describe(m)
}
function inkAt(e){
 const el=e.target.closest('.strip,#full')
 if(!el)return
 const row=el.closest('.row')
 const line=row && page.rows[+row.dataset.row]
 const [l,t,r,b]=line?line.crop:page.whole
 const rect=el.getBoundingClientRect()
 const x=l+(e.clientX-rect.left)*(r-l)/rect.width,y=t+(e.clientY-rect.top)*(b-t)/rect.height
 let best,area=Infinity
 for(const m of line?line.marks:page.all){
  const [a,c,d,f]=m.box
  if(x>=a&&x<=d&&y>=c&&y<=f&&(d-a)*(f-c)<area){best=m;area=(d-a)*(f-c)}
 }
 return best
}
function compareEvents(){
 $('photos').onchange=()=>pageArea.classList.toggle('noPhotos',!$('photos').checked)
 $('toOriginal').onclick=e=>{
  e.preventDefault()
  if(pinned)inspect(pinned)
  $('full').firstElementChild.scrollIntoView({block:'center'})
  if(!inspected)$('original').scrollIntoView()
 }
 $('backText').onclick=()=>inspected?.el.scrollIntoView({block:'center',inline:'center'})
 const paper=document.querySelector('.paper')
 pageArea.onpointerleave=()=>{if(pinned)inspect(pinned)}
 $('full').onpointerleave=()=>{if(pinned)inspect(pinned)}
 paper.onpointermove=e=>{
  const sign=e.target.closest('.sign,[data-after]')
  const m=sign?page.all[+(sign.dataset.i??sign.dataset.after)]:inkAt(e)
  if(m)inspect(m)
 }
 paper.onclick=e=>{
  const m=inkAt(e)
  if(!m)return
  selectRange(m.i,m.i+1)
  if(e.target.closest('#full'))$('backText').click()
 }
 pageArea.onfocusin=e=>{
  const el=e.target
  if(el.matches(':focus-visible') && el.matches('.run,[data-after]'))inspect(page.all[+(el.dataset.after??el.dataset.start)])
 }
}
function prepare(){
 for(const p of pages){
  p.rows=[];p.all=[];p.runs=[];p.joins=0
  for(const [n,kind,runs] of p.lines){
   const row={n,kind,p,start:p.all.length,groups:[],marks:[],idx:p.rows.length,
    detached:kind==='line' && !!p.detachedRows?.includes(n)}
   for(const [id,seg,before,after,join,items] of runs){
    const run={id,seg,before,after,join,row,start:p.all.length,marks:[]}
    for(const [ink,code,variant,part,tentative,box,aliases=[]] of items){
     const m={ink,code,variant,part,tentative,box,aliases,run,row,p,i:p.all.length,glyph:shape(variant||code),
      earlierProposal:'none'}
     run.marks.push(m);row.marks.push(m);p.all.push(m)
    }
    run.end=p.all.length
    p.joins+=join
    row.groups.push(run);p.runs.push(run)
   }
   row.end=p.all.length
   // Keep the earlier run-level trial separate, including its original edit addresses.
   const offset=p.runs.length-row.groups.length
   for(const [i,run] of row.groups.entries()){
    const m=run.marks.at(-1),next=row.groups[i+1]
    const reason=m.reason=p.divisions[offset+i]
    if(reason==='wide'||reason==='join'){
     if(next)next.wideGap=reason==='wide'
    }else if(reason)m.earlierProposal=reason==='clear'||reason==='possible'?'space':'stop'
    // Validate saved edits from the original straight-line trial against its
    // own proposal, even when today's review added a mark in the same place.
    if(kind!=='line'||reason==='layout')m.previousProposal='none'
    else if(reason==='inside')m.previousProposal=next.seg===run.seg &&
      next.marks[0].box[0]-m.box[2]<=150 && gap(next)?'space':'none'
   }
   // Current sites are indexed by sign, including parts inside a run.
   for(const m of row.marks){
    const evidence=p.evidence?.[m.i]
    if(evidence){
     [m.proposal,m.grade,m.detail]=evidence
    }else{
     m.proposal=m.earlierProposal
     m.grade=m.reason==='possible'?'tentative':m.proposal!=='none'?'strong':
      m.reason==='wide'||m.reason==='join'||m.i===row.end-1?'open':'joined'
     m.detail=reasons[m.reason]||(m.grade==='open'?'Row ends here.':'Inside a recorded group.')
    }
    m.boundary=m.proposal
    m.interruption=m.reason==='wide'||m.reason==='join'
   }
   p.rows.push(row)
  }
  p.text=basis(p.all)
  if(p.rows.length)textPages.push(p)
  const option=new Option(folio(p)+'  ·  '+p.scan,p.scan)
  $('folio').add(option)
 }
}
function say(s){
 $('toast').textContent=s;$('toast').hidden=false
 clearTimeout(timer);timer=setTimeout(()=>$('toast').hidden=true,2400)
}
function describe(m){
 const name=m.code==='!'?'Flagged error':m.code==='?'?(m.edited?'Unreadable':'Open reading'):(m.variant||m.code)
 return [name,variants[m.variant]?.description,m.tentative?'Tentative':'',
         'Ink '+[m.ink,...m.aliases].join(' + ')+(m.part?' · part '+m.part:''),
         'Run '+m.run.id+' · segment '+m.run.seg,'Source box '+m.box.join(' ')].filter(Boolean).join('\n')
}
function gap(run){
 if(run.join||run===run.row.groups[0])return ''
 return run.before.startsWith('clear')?'clear':run.before.startsWith('possible')?'possible':''
}
function signHTML(m){
 const glyph=esc(m.glyph).replace(/(.)([~?×])$/,'$1<sup>$2</sup>')
 return '<span class="sign'+(isFlag(m.code)?' open':'')+(m.code==='!'?' error':'')+(m.edited?' corrected':'')+(m.tentative?' tentative':'')+'" data-i="'+m.i+'" title="'+esc(describe(m))+'">'+glyph+'</span>'
}
function boundaryHTML(m,mode=$('spacing').value){
 const earlier=mode==='earlier'
 if(!earlier && mode!=='trial')return ''
 const decision=earlier?m.earlierProposal:m.boundary
 const manual=!earlier && m.boundaryEdited
 const grade=earlier?(m.reason==='possible'?'tentative':'strong'):m.grade
 if(decision==='none' && (earlier || !unresolved(m)))return ''
 const name=decision==='stop'?'Sentence end':'Word space'
 const detail=earlier?reasons[m.reason]:m.detail
 const label=decision==='none'?'Open site':(manual?'Your edit':gradeLabel[grade])+' · '+name
 const why=label+' after ink '+m.ink+(m.part?' part '+m.part:'')+
  (m.row.kind==='ring' && m.i===m.row.end-1?' · Across the ring cut':'')+
  (manual?' · Published trial · '+proposalLabel(m):'')+' · '+detail
 const style=decision==='none'?'openSite':'division '+decision+' '+(manual?'manual':grade==='tentative'?'tentative doubtful':'strong')
 return '<button class="'+style+'" data-after="'+m.i+'" aria-controls="boundaryMenu" aria-label="'+esc(why)+'" title="'+esc(why)+'">'+boundaryGlyph[decision]+'</button>'
}
function refreshBoundary(m){
 const after=m.el.nextElementSibling
 if(after?.hasAttribute('data-after'))after.remove()
 const html=boundaryHTML(m)
 if(html)m.el.insertAdjacentHTML('afterend',html)
}
function showBoundaries(){
 $('spacing').value='trial'
 fit()
}
function visitSite(m){
 $('pageNotes').open=false
 selectRange(m.i,m.i+1)
 reveal({start:m.i})
}
function stepOpen(direction){
 const open=page.all.filter(unresolved)
 if(!open.length)return
 const target=direction>0?open.find(m=>!pinned||m.i>pinned.i)||open[0]:
  open.findLast(m=>!pinned||m.i<pinned.i)||open.at(-1)
 $('showOpen').checked=true
 showBoundaries()
 visitSite(target)
}
function listEnds(){
 const ends=page.all.filter(m=>visibleBoundary(m)==='stop')
 $('endLinks').innerHTML=ends.map(m=>'<button data-ink-index="'+m.i+'" title="Ink '+m.ink+'">'+
    where(m.row)+(m.i+1===m.row.end?'':' · ink '+m.ink)+'</button>').join('')||
    '<p>No sentence end assigned on this scan.</p>'
}
function runHTML(run){
 const title='Run '+run.id+' · '+run.before+' / '+run.after+(run.join?' · follows an interruption':run.wideGap?' · unusually wide gap':'')
 return '<span class="run '+gap(run)+(run.join?' join':run.wideGap?' wideGap':'')+'" role="group" tabindex="0" aria-keyshortcuts="Enter Space" data-start="'+run.start+
  '" aria-label="'+title+' · '+codes(run.marks).join(' ')+'" title="'+title+'">'+run.marks.map(m=>signHTML(m)+boundaryHTML(m)).join('')+'</span>'
}
function display(p){
 edits.select(null)
 $('finder').classList.remove('drawer')
 if(page){
  for(const m of page.all)m.el=null
  for(const row of page.rows)row.strip=null
 }
 page=p;anchor=null;drag=null
 $('folio').value=p.scan
 $('source').href=books+p.scan
 $('prev').disabled=p.scan<=textPages[0].scan
 $('next').disabled=p.scan>=textPages.at(-1).scan
 const label=folio(p)
 $('pageName').textContent=/^\d/.test(p.label)?'Folio '+title(p):title(p)
 document.title=label+' · Reading book · MS 408'
 const rows=p.rows.filter(r=>r.kind!=='label' && !r.detached).length
 const pieces=p.rows.length-rows
 $('counts').textContent=[rows?num(rows)+(rows===1?' line':' lines'):'',pieces?num(pieces)+' detached':''].filter(Boolean).join(' · ')
 $('joins').textContent='('+p.joins+')'
 $('joinControl').hidden=!p.joins
 $('scanLabel').textContent='Scan '+p.scan+' of '+pages.length
 $('pageNotes').open=false
 $('readNotes').hidden=$('pageNotes').hidden=!p.layout
 if(p.layout){
  const {notes,open}=p.layout
  const labels=p.detachedRows?'<p>Separate inscriptions · '+p.detachedRows.join(', ')+'. The numbering follows the index. Use All indexed lines to test a continuation through these groups.</p>':''
  const added=p.all.filter(m=>p.edition4?.[m.i] && m.proposal==='stop')
  $('layoutEvidence').innerHTML=labels+notes.map(note=>'<p>'+esc(note)+'</p>').join('')+
    (open.length?'<p>Earlier layout review · uncertain row ends '+open.join(', ')+'</p>':'')+
    added.map(m=>'<p>Revised proposal · ¶ after line '+m.row.n+'. '+esc(m.detail)+'</p>').join('')
 }
 $('copyPage').disabled=!p.rows.length
 let previous='',html=''
 for(const row of p.rows){
  const section=row.detached?'label':row.kind
  if(previous!==section && (previous || section!=='line'))
   html+='<div class="sectionLabel">'+kindTitles[section]+'</div>'
  previous=section
  html+='<div class="row" data-row="'+row.idx+'"><button class="lineNo" title="Find '+where(row).toLowerCase()+
   '" aria-label="Select '+where(row)+'">'+row.n+'</button><div class="pair"><div class="letters">'+row.groups.map(runHTML).join('')+'</div>'+stripHTML(row)+'</div></div>'
 }
 pageArea.dataset.mode=$('spacing').value
 pageArea.innerHTML=html||'<p class="noRows">No indexed manuscript writing in this view.</p>'
 pageArea.querySelectorAll('.sign').forEach((el,i)=>page.all[i].el=el)
 pageArea.querySelectorAll('.strip').forEach((el,i)=>page.rows[i].strip=el)
 showPhoto()
 $('scroll').scrollLeft=0
 fit()
 if(!query.length)repeats()
 highlight()
}
function fit(){
 const mode=$('spacing').value
 if(page && pageArea.dataset.mode!==mode){
  pageArea.dataset.mode=mode
  for(const m of page.all)refreshBoundary(m)
  edits.renderBoundary()
 }
 pageArea.className=mode+($('showJoins').checked?' joins':'')+($('showOpen').checked?' showOpen':'')+($('photos').checked?'':' noPhotos')
 $('divisionKey').hidden=mode!=='trial' && mode!=='earlier'
 $('tryDivisions').hidden=mode==='trial'
 $('gradeKey').hidden=mode!=='trial'
 $('earlierKey').hidden=mode!=='earlier'
 const open=page?.all.filter(unresolved).length||0
 $('openTools').hidden=!open || mode!=='trial'
 $('openCount').textContent='('+num(open)+')'
 if(!$('divisionKey').hidden && page){
  // A delayed toggle event can expose the previous folio’s links.
  listEnds()
  $('manualKey').hidden=!page.all.some(m=>m.boundaryEdited && m.boundary!=='none')
  for(const [kind,label] of [['space','word space'],['stop','sentence end']]){
   const count=page.all.filter(m=>visibleBoundary(m)===kind).length
   $(kind+'Count').textContent=num(count)+' '+label+(count===1?'':'s')
  }
 }
 if(!page?.rows.length)return
 const lo=22,hi=50
 const room=$('scroll').clientWidth-pageArea.querySelector('.lineNo').offsetWidth-parseFloat(getComputedStyle(pageArea).paddingRight)-6
 pageArea.style.setProperty('--room',Math.max(1,room)+'px')
 if(!size){
  // Measure the actual DOM including variant substitutions and recorded gaps.
  pageArea.style.setProperty('--size','40px')
  const widest=Math.max(...Array.from(pageArea.querySelectorAll('.letters'),t=>t.getBoundingClientRect().width))
  fitSize=Math.max(lo,Math.min(hi,Math.floor(room*40/widest*4)/4))
 }
 const px=size||fitSize
 pageArea.style.setProperty('--size',px+'px')
 $('fit').textContent=size?Math.round(size)+' px':'Fit'
 $('minus').disabled=px<=16
 $('plus').disabled=px>=80
}
function zoom(d){size=Math.max(16,Math.min(80,(size||fitSize)+d));fit()}
function navigate(p,scroll=true){
 if(!p)return
 if(p!==page)display(p)
 if(location.hash!=='#'+p.scan){
  const method=location.hash?'pushState':'replaceState'
  history[method](null,'','#'+p.scan)
 }
 if(scroll)window.scrollTo(0,0)
}
function move(step){
 const p=step<0?textPages.findLast(t=>t.scan<page.scan):textPages.find(t=>t.scan>page.scan)
 navigate(p)
}
function siteURL(site){
 const u=new URL(location.href)
 u.search='?divisions'
 u.hash=site
 return u.href
}
// Inclusive ink ranges. Resolve from the live rows on each visit so split
// parts, edited signs and trial divisions all follow the reading book.
const comparisons={
 echo:{
  title:'Same opening, different ending',
  note:'The readers see two clear gaps in each passage. The shaft tips vary. A returning bowl ends the first two passages and a descending pocket ends the third.',
  ranges:[[135,135049007,135049017],[145,145002018,145002028],[145,145010012,145010022]]
 },
 attachment:{
  title:'Does G1 belong here?',
  note:'Compare where the triangle appears before the ring. Check whether a line from above reaches the ring.',
  ranges:[[145,145032021,145032028],[145,145033013,145033019],[192,192013016,192013025],[192,192014008,192014018]]
 },
 restart:{
  title:'Entry or repetition?',
  note:'The first two strips straddle an entry break beside a star. The other three show a similar sequence inside a line.',
  ranges:[[183,183039027,183039031],[183,183040001,183040006],[193,193027018,193027028],
          [195,195025013,195025023],[196,196009034,196009044]]
 },
 tips:{
  title:'Can the shaft tip predict the ending?',
  note:'After the triangle and ring, look at the left shaft. On f80v a free tip precedes a returning bowl and a looped tip precedes a pocket. On f115r the tip is free both times, yet the endings differ. The drawings omit some tip details.',
  ranges:[[146,146003012,146003017],[146,146008035,146008040],[203,203027013,203027018],[203,203027028,203027033]]
 },
 openings:{
  title:'What belongs before the shaft?',
  note:'Start after the hooked foot in the first three strips. A single shaft stands alone, follows an oval, or follows a triangle and oval. On f113r a crossed loop also takes that place. Check the faint bars over the next two cups and the different shaft tips on f113r.',
  ranges:[[184,184012035,184012040],[199,199037036,199037042],[155,155027013,155027020],[199,199037043,199037048]]
 },
 labels:{
  title:'A label in the line',
  note:'Each detached group is followed here by a possible match in running text on the same scan. On f99v the crossed loop meets the next pocket on line 11. Compare the last eye before accepting the whole match.',
  ranges:[[176,176028001,176028006],[176,176031035,176031040],[162,162305001,162305006],[162,162042023,162042028]]
 },
 divided:{
  title:'One inscription, two words?',
  note:'On f71r the widest internal gap follows a crossed loop. Compare the larger gap on f80v after a similar opening with an extra triangle. The last two strips show the possible halves with different neighbours.',
  ranges:[[129,129028001,129028007],[146,146042019,146042026],[176,176030014,176030019],[119,119021012,119021016]]
 },
 radial:{
  title:'Two labels on f67r',
  note:'Follow each label along its own slope. The interval after the fifth location is wider in the first. Compare the two straight rows, allowing for the triangle in the last. Both readers question the final sign in the labels.',
  ranges:[[121,121056001,121056008],[121,121061001,121061008],[162,162040051,162040058],[149,149022014,149022022]]
 },
 leaves:{
  title:'When a leaf interrupts the line',
  note:'On f93v two leaves divide the bottom row into three stretches. The last six locations resemble the end of the first strip, where a hooked foot nearly touches the next loop. Should the green leaf count as a word space?',
  ranges:[[162,162112001,162112008],[168,168028001,168028011]]
 },
 arms:{
  title:'Look below the high arms',
  note:'Two ovals on f113r sit to the left of shafts even though the arms begin farther left. Follow the bodies at writing height. The second strip has an oval on each side of the shaft.',
  ranges:[[199,199037030,199037042],[7,7016001,7016003]]
 },
 across:{
  title:'A line break inside a repeated passage',
  note:'On f80v the descending pocket ends line 32. Line 33 starts with a triangle. Look for the same turn after the fourth sign on f77v and f83v, where both readers see a gap. Try · here and read on.',
  ranges:[[146,146032031,146032034],[146,146033001,146033007],[140,140035024,140035034],[152,152007036,152007046]]
 },
 continuation:{
  title:'What comes after the two cups?',
  note:'After the paired shafts come two more cups, two lobes and a descending pocket. A gap precedes a second triangle on all three pages. Compare the next pocket and its neighbour. The last strokes differ.',
  ranges:[[146,146033001,146033012],[140,140035028,140035039],[152,152007040,152007051]]
 },
 tails:{
  title:'Is there room after the pocket?',
  note:'On the first three pages, a fine stroke from the next loop slopes back beneath the gap. Compare the bodies above it. In the last example the pocket has room on both sides. Try the cut before it as well as after it.',
  ranges:[[135,135078027,135078035],[139,139019036,139019044],[192,192035037,192035045],[138,138009017,138009025]]
 },
 carry:{
  title:'Where does the opening divide?',
  note:'Follow the gap after the fourth sign, below its high hook. On f107r the low gap changes from 33–36 px to 6–7 px. The fourth opening sits below a red star. The last has no star.',
  ranges:[[191,191030001,191030006,[215,1880,632,2050]],[191,191034001,191034006,[210,2130,630,2280]],
          [197,197032001,197032006,[140,2030,540,2170]],[197,197035001,197035006,[120,2170,560,2360]],
          [205,205038001,205038007,[110,2290,558,2420]]]
 },
 highstar:{
  title:'Does the star belong one line higher?',
  note:'On f112r the red star faces line 33. The blank after its last sign and the tall opening below suggest a break before 34. Select ¶ to inspect this tentative end. Compare two pale stars that also sit high.',
  ranges:[[197,197034028,197034033,[1440,2150,1970,2280]],[197,197035001,197035006,[120,2170,560,2360]],
          [187,187009019,187009024],[187,187010001,187010006,[145,990,700,1220]],
          [196,196045001,196045006,[420,2540,900,2740]]]
 },
 bent:{
  title:'Which line continues on f112r?',
  note:'The first strip ends the short line 36. Follow the feet in strips two and three from left to right. The fragment indexed one row higher appears to continue line 37. The last strip shows its far end.',
  ranges:[[197,197037017,197037021],[197,197038022,197038026],[197,197037022,197037026],[197,197037036,197037040]]
 },
 hookgap:{
  title:'A high hook can hide a space',
  note:'Follow the foot below the hook. Both readers saw 26 px on f40v where the bounding boxes leave only 5 px. On f108r they agree on 18 px but disagree about a cut. The last gap measures only 11 px.',
  ranges:[[80,80019012,80019018],[110,110004018,110004024],[193,193001043,193001050],[202,202029045,202029052]]
 },
 rays:{
  title:'Which opening faces the red star?',
  note:'On f108v a fine diagonal approaches line 33. It stops short of the star and may belong to the hook. The centre faces the tall opening on 34. Compare the short rising strokes at three stars farther down.',
  ranges:[[194,194033001,194033006,[415,2020,990,2230]],[194,194034001,194034006,[415,2050,900,2230]],
          [194,194036001,194036005,[440,2180,920,2350]],[194,194039001,194039006,[445,2330,968,2530]],
          [194,194042001,194042006,[455,2510,840,2690]]]
 },
 six:{
  title:'Where do the six signs end?',
  note:'On f76r line 3 the double lobe leaves 39 px before a ring. On line 13 a descending pocket follows the lobe, then a 49 px gap before another ring. The readers disagree about a cut before the pocket. Compare the gap before the triangle on f75v.',
  ranges:[[137,137003016,137003023],[137,137013024,137013032],[136,136050029,136050037]]
 },
 alternatives:{
  title:'Two endings before the same cups',
  note:'On f114r line 17 an arch, one free slant and a bowl follow the six signs. On line 25 a descending pocket takes their place. After each gap look for two cups under one bar and a free cup. Line 8 has two slants. The double lobe on f115r is faint.',
  ranges:[[201,201017001,201017009],[201,201025009,201025017],[201,201008015,201008023],[203,203012005,203012013]]
 },
 reversal:{
  title:'Which side of the pocket?',
  note:'On successive lines of f112r the lower strokes leave more room before the pocket than after it. Compare the gap on f55r line 4 with the one on line 7. The space changes sides.',
  ranges:[[197,197024019,197024023],[197,197025014,197025018],[109,109004018,109004022],[109,109007016,109007020]]
 },
 faint:{
  title:'Do the five signs really match?',
  note:'The book gives both f66r strips the same five readings. Both readers hesitate over the faint pocket on line 15 and suspect a ring at the end of line 30. On f51v compare the space on line 3 with line 2, where neither side is clear.',
  ranges:[[119,119015026,119015030],[119,119030023,119030027],[102,102003013,102003017],[102,102002014,102002018]]
 },
 seal:{
  title:'A ring in place of a pocket?',
  note:'On f106r line 8 a low ring ends the first strip. The very next group ends in a descending stroke. Two readers see only two cups in its middle and cannot isolate a separate sign at ink 189008043. Check the photograph before treating these as exact parallels.',
  ranges:[[189,189008031,189008037],[189,189008038,189008044],[189,189002028,189002034],[190,190038025,190038032]]
 },
 lone:{
  title:'Could the pocket stand alone?',
  note:'On f4v line 11 and f76v line 5 both readers found room on both sides. On f4v line 13 only the right gap is clear. In the last two strips flowers interrupt the writing. Their width tells us little about where a word ends.',
  ranges:[[10,10016009,10016013],[138,138009021,138009025],[10,10018013,10018017],[90,90003028,90003032],[102,102007022,102007026]]
 },
 offset:{
  title:'Ten matching positions, one extra ring',
  note:'On f107r the gap falls before the low ring. Both readers measure 55 px, then just 4 px to the shafts. Compare the next ten positions with two entry openings. All three leave room after the first descending pocket. Check the different shaft tips and the faint bar on f86v.',
  ranges:[[191,191005017,191005029],[157,157040001,157040011],[197,197011001,197011011]]
 },
 hookside:{
  title:'Does the hook end the first group?',
  note:'On f106r both readers put the space before the hook. At the two starred openings they put it after the hook. Look closely at the final oval on f106r and the stained cups on f103v. The six readings are less secure than their repetition suggests.',
  ranges:[[189,189013031,189013037],[184,184005001,184005008],[194,194015001,194015008]]
 },
 border:{
  title:'Where does the running text begin?',
  note:'The first two groups sit among the figures on f80r. The long row below starts with a broad return. Compare f77r under the arch. The short group near its right outlet lies well away from the first line at left.',
  ranges:[[145,145109001,145109004,[1840,70,2220,300]],[145,145110001,145110005,[1790,275,2210,492]],[145,145001001,145001007],[139,139008001,139008005,[1860,365,2270,670]],[139,139009001,139009007]]
 },
 middle:{
  title:'A tall sign in mid-line',
  note:'After a descending pocket, a tall return appears in the middle of lines on f77r, f77v, f66r and f80r. The low strokes have room before the shaft. On f80r the two readers also find a doubtful gap after the next descent. A second sentence remains possible.',
  ranges:[[139,139039001,139039011],[140,140016011,140016021],[119,119016028,119016038],[145,145013017,145013027]]
 },
 raised:{
  title:'What precedes the high return?',
  note:'On f20v both readers see a raised mark above the two cups, then a possible oval before the hook. The book has a bare pair and an arch. On f20r follow the cup to the left of the tall shaft despite its later index number. On f41v a faint bar may cross the shaft.',
  ranges:[[40,40005016,40005026],[40,40005001,40005010],[39,39005006,39005016],[82,82002015,82002025]]
 },
 shortgap:{
  title:'Four small gaps after the descending pocket',
  note:'All four middle gaps measure under 20 px between the boxes. Look between the low strokes instead. On f104v the readers both measure 18 px here, against 12 px at the next widest interval inside the repeated sequence. On f108v a faint hook farther right leaves another possible gap.',
  ranges:[[151,151014001,151014014],[186,186040008,186040019],[189,189019001,189019012],[194,194005014,194005029]]
 },
 endings:{
  title:'What follows the two cups?',
  note:'Start at the triangular head after the first descending pocket. Follow the low oval, paired shafts and two cups. Both readers see close spacing after the cups in all fourteen examples. Compare the next stroke in these four. Where would you put the next space?',
  ranges:[[149,149005004,149005016],[203,203025011,203025025],[204,204001007,204001019],[204,204025026,204025038]]
 },
 beforepair:{
  title:'What comes before the two shafts?',
  note:'On f77v and f83r an oval lies against the paired shafts. On f104v a descending pocket occupies that position. Check which of these groups could start at the shafts. The clearest internal separation in each case comes five places later, before a triangular head.',
  ranges:[[140,140012014,140012029],[151,151022007,151022022],[186,186014001,186014015]]
 },
 aftercups:{
  title:'A space after the cups on f24v',
  note:'Follow the triangular head, oval, shafts and two cups. On f24v the next oval stands well away. On f21r the second cup runs straight into it. Compare the upper tips of the shafts. The last strip shows the cups next to a hook higher on f24v.',
  ranges:[[48,48012011,48012021],[41,41006027,41006037],[48,48003003,48003013]]
 },
 cupshift:{
  title:'Which side of the three cups?',
  note:'On f17v the feet touch, then a 42 px space precedes the double loop. On f95v the feet of the shafts stop 29 px before the cups. The last cup almost meets the loop. Compare f114r where a possible fourth cup may be the lower part of the loop.',
  ranges:[[34,34022001,34022009],[172,172010009,172010016],[201,201002045,201002053]]
 },
 cupfoot:{
  title:'Two cups with and without a descent',
  note:'Start at the triangular head. The first two groups run from the cups into a double loop. The other two add a descending stroke before a space. On f84r the tail meets the high return below. Are the endings different, or is one short group added?',
  ranges:[[119,119002011,119002018],[200,200013037,200013044],[153,153003001,153003009],[39,39012023,39012030]]
 },
 cupbar:{
  title:'Four low feet on f46r',
  note:'Look between the returning bowl and the next long descent. On line 1 a fine stroke meets a bar over the first two low feet. On line 3 the hook looks detached and the bar may be missing. The final two feet have free tips on both lines. Compare the four feet above the flower on f95v.',
  ranges:[[91,91001031,91001038],[91,91003031,91003038],[172,172013001,172013007]]
 },
 cupedge:{
  title:'Can a cup end the line?',
  note:'The first two lines end with a small open curve after a double loop. On f104r look for the cup just beyond the returning bowl. The last strip shows a label between figures on f73v in the original orientation. Follow its shafts towards the left. The three feet may include a barred pair.',
  ranges:[[81,81019023,81019027],[86,86001049,86001053],[185,185039044,185039050],[134,134035001,134035005,[1728,1956,1955,2105]]]
 },
 cupfold:{
  title:'Gaps at three folds and stains',
  note:'A crease may separate the three cups from two more on f89v. In the first strip fading could hide a descent or a stroke in the gap. In the last, look just left of the oval for a small wedge with a fine line falling from it. Both intervals remain open.',
  ranges:[[162,162040029,162040036],[163,163002016,163002023],[180,180028024,180028032]]
 },
 cuphook:{
  title:'Is the hooked foot a separate word?',
  note:'The high hook projects into the gap above the next form. Look at its lower foot. Compare two positions on the foldout with f108v. At the end and beginning of successive rows on f93r the hook and the preceding pocket sit closer together.',
  ranges:[[180,180028026,180028032],[180,180005026,180005033],[194,194005023,194005029],[167,167028011,167028015],[167,167029001,167029005]]
 },
 cupstar:{
  title:'The same five at a star and inside a line',
  note:'The opening with looped shafts, a raised hook, a cup, a double loop and a descent appears beside two stars. On f113v it occurs between gaps inside a line. Compare the free left tip and different ending on f106v. The repeated group gives a place to try a word, with the sentence still uncertain.',
  ranges:[[192,192011001,192011005,[403,675,755,818]],[204,204021001,204021005,[350,1412,772,1535]],[200,200036019,200036026],[190,190030032,190030039]]
 },
 parallelcups:{
  title:'Where does the double loop belong?',
  note:'Follow the triangular head, oval, shafts and two cups. On f39r the next form is a double loop. In the next three strips a descending pocket intervenes and a gap follows it. On f103v the interval is shorter. Compare the endings after the loop.',
  ranges:[[77,77003024,77003033],[149,149019031,149019039],[154,154029009,154029018],[154,154037013,154037022],[184,184001027,184001036]]
 },
 closecups:{
  title:'Does the descent always end a word?',
  note:'The two lines on f56v have different amounts of room before the double loop. The second runs up to the green leaf. On f76r look for the interval at the height of the feet, above the descending tail. All three groups could continue beyond the loop.',
  ranges:[[112,112002014,112002023],[112,112008017,112008023,[1565,2061,1907,2212]],[137,137025046,137025054]]
 },
 guesses:{
  title:'Whose descending stroke?',
  note:'After two low cups and before a wide gap, look for a descending pocket. On f9r the pointed top is clearer than the tail. On f51v follow the pale stroke up towards the triangle on the line above. On f83r a firm shaft from above meets the return. The gap alone cannot assign that stroke.',
  ranges:[[19,19003003,19003008,[514,564,758,693]],[102,102011007,102011012,[1150,1230,1430,1415]],[151,151010010,151010015,[766,827,1036,970]]]
 },
 loopguess:{
  title:'Is there room for a double loop?',
  note:'Look for a second eye above the small ring on f75r. On f50v the dark upright meets a cup. On f113r the narrow eye has only one clear foot. Two other lines on that page have paired shafts in the same position. Their boxes also overlap the next descending tail. Keep the narrow eye open.',
  ranges:[[135,135039024,135039028],[100,100005027,100005032],[199,199050044,199050048],[199,199030025,199030030],[199,199044001,199044006]]
 },
 doubled:{
  title:'One long group or three short ones?',
  note:'On f14v row 6 start after the first descent. There are three double loops, each followed by another descent. Compare row 7 and the longer chain on f43r. Which intervals recur? The last line has a blue flower between two repeats.',
  ranges:[[28,28006016,28006023],[28,28007009,28007017],[85,85010041,85010048],[90,90006018,90006023]]
 },
 isolated:{
  title:'One pair, two pairs or a tight line end?',
  note:'On f83v find the double loop and descending pocket between two clear spaces. On f39r four sites fit between the spaces. Compare the last four on f108r, where the widest interval falls inside the final pair.',
  ranges:[[152,152007020,152007026],[77,77006022,77006029],[193,193001057,193001061]]
 },
 endingshort:{
  title:'The same last three by a margin',
  note:'Find the pocket, double loop and pocket at the ends of the first three lines. The first interval is small even at body height. Compare a line end and an internal example on f78v. A tight space near the edge could reflect how much room remained.',
  ranges:[[52,52009020,52009024],[154,154013045,154013049],[184,184007042,184007046],[142,142023035,142023039],[142,142008026,142008031]]
 },
 slit:{
  title:'A close loop at the start of a line',
  note:'Each of the first four lines starts with a small pocket and a possible double loop. The short arch leads into several low strokes. On f75r check the margin beside the drawing. Compare f58r, where an upper branch belongs to the tall shaft before the pocket.',
  ranges:[[66,66015001,66015004],[92,92004001,92004004],[119,119025001,119025004],[135,135058001,135058004],[115,115026027,115026032]]
 },
 repeatedsix:{
  title:'Two groups of six beside the blue flower',
  note:'On f19r look for four slants and a return after the first double loop. The next six sites repeat on f22v. Compare the left tips of the first tall pair and the gaps after the first descent. On f23r check whether the last stroke returns from the rim or rises from a foot.',
  ranges:[[37,37006006,37006019],[44,44001011,44001018],[45,45003011,45003018]]
 },
 fullturn:{
  title:'Two similar turns on f108v',
  note:'Read the right end then the next left margin for each pair. The two endings match through the eye and long descent. On the lower opening look for a fine line from the pale star, then a raised hook above the second group. The line above the first opening carries a star of its own.',
  ranges:[[194,194012049,194012053],[194,194013001,194013007,[430,838,955,1066]],[194,194035050,194035054],[194,194036001,194036008,[430,2130,1020,2360]]]
 },
 shortturn:{
  title:'Matching signs at two line breaks on f103r',
  note:'First compare the end of row 28 and start of row 29. Then try rows 44 and 45. The last three and first five sites agree in the book. Look where the red star falls relative to row 45. The blank after the short row is the main reason for trying a stop.',
  ranges:[[183,183028048,183028052],[183,183029001,183029007,[280,1630,692,1865]],[183,183044021,183044025,[1136,2526,1610,2695]],[183,183045001,183045007,[277,2494,716,2753]]]
 },
 leafturn:{
  title:'Does the bowl close a sentence on f37v?',
  note:'Rows 2 and 7 end almost alike. Look for an arch or a gap before the first short diagonal. Both following rows begin with a triangle, ring and high shafts. The shorter line and the extra space below it favour a break after row 7.',
  ranges:[[74,74002014,74002018,[1465,604,1928,817]],[74,74003001,74003007],[74,74007004,74007008,[940,981,1543,1150]],[74,74008001,74008007]]
 },
 twosevens:{
  title:'Two groups of seven in different settings',
  note:'On f103r the red star faces the preceding short line. Compare the next two groups with the starts of longer lines on f77r and f79v. Then look for the same pair inside a line on f77r. Check the left tips on the first tall shafts.',
  ranges:[[183,183045001,183045014,[290,2515,910,2740]],[139,139029001,139029014],[144,144004001,144004014],[139,139021017,139021030]]
 },
 threesevens:{
  title:'The space before the next triangle',
  note:'Compare the narrow interval on f83r with f82r. On each of the last two strips follow three copies to their descending pockets. On f108r check whether the first double loop consumes what looks like a second cup.',
  ranges:[[151,151007039,151007052],[149,149025028,149025041],[193,193048030,193048050],[194,194040008,194040028]]
 },
 turntwelve:{
  title:'Twelve sites across a line turn',
  note:'Compare the two lines on f82v with the complete stretch on f81v. After the first double loop and pocket, the next six sites begin with a triangle linked to a ring. On f76r check the earlier gap before the raised curl as well. The wrap is a good place to try a word space.',
  ranges:[[150,150001044,150001049],[150,150002001,150002006],[148,148018016,148018027],[137,137005030,137005041]]
 },
 beforecurl:{
  title:'Where does the first half divide?',
  note:'Look at the low writing just before the raised curl. Compare the room after the upright eye on f75v with both lines on f78v. On f111v try reading all six sites together. Look for the same interval after the descending pocket in every strip.',
  ranges:[[136,136052017,136052028],[142,142002001,142002012],[142,142023026,142023037],[196,196004018,196004029]]
 },
 twinbowls:{
  title:'Two loops and two returning bowls',
  note:'Start from the double loop and find a low arch, two free slants and a bowl. Then look for the sequence again. The first three passages show clear room before, between and after the copies. On f35v the first loop also stands apart from the arch.',
  ranges:[[42,42004013,42004018],[141,141039016,141039021],[203,203017012,203017017],[70,70012003,70012008]]
 },
 nearbowls:{
  title:'A smaller gap before the next loop',
  note:'Compare the gap after the first returning bowl on f37v with the next three passages. On f9r look for dark marks above the loop. The plant stem limits the writing on f49v. On the last line the final loop and pocket fit near the edge.',
  ranges:[[74,74018006,74018012],[19,19019017,19019022],[98,98023021,98023025],[157,157055033,157055038]]
 },
 threebowls:{
  title:'Three groups beside the green tips',
  note:'On the foldout compare the first two bowls with the one before a small ring. One reader questions the middle loop. On f38v the red stem breaks the row. Compare only the groups on its right before trying to read across it.',
  ranges:[[162,162034002,162034011],[76,76005021,76006005],[76,76013011,76014004]]
 },
 paleletter:{
  title:'Can the other copies supply the missing sign?',
  note:'On f104v inspect the small hollow between two tall shafts and a double loop. The other strips match the remaining eleven sites in the book. Look for an open cup on f75v and f79v, then a bar across two cups on f113v. The hollow has two upright tips.',
  ranges:[[186,186006047,186006058],[136,136001007,136001018],[144,144029014,144029025],[200,200045031,200045042]]
 },
 uprightcup:{
  title:'Two upright tips and an open top',
  note:'Compare the small open hollow just before the loop in the first two lines. On row 24 two short slants follow a similar shape. The last line has a comparable hollow recorded as a cup. Look for a closing stroke before supplying a ring.',
  ranges:[[186,186006053,186006058],[186,186031012,186031018],[186,186024001,186024007],[183,183026032,183026036]]
 },
 loopchoice:{
  title:'Pocket or arch between the same loops?',
  note:'The three lines on f19r have the same hooked foot followed by a double loop. The next site varies. Compare the descent with the arch, two free slants and bowl. Try the same comparison on f81v, where a ring follows the group.',
  ranges:[[37,37002019,37002024],[37,37009004,37009009],[37,37012006,37012011],[148,148004010,148004016],[148,148014014,148014020]]
 },
 loosepair:{
  title:'A pair alone and at the end of a longer group',
  note:'On f80v the first two double loops and pockets have clear space on each side. The third follows two closely spaced cups. On f84r look for a space before the upright eye under each arch. On the last strip a similar pair opens a detached inscription.',
  ranges:[[146,146016011,146016027],[153,153104001,153104009],[153,153106001,153106009],[178,178112001,178112006]]
 },
 shortlabel:{
  title:'A shorter group without the loop and pocket',
  note:'Follow a barred pair, one more cup and a ring. On f20r row 8 try stopping there. On row 12 a double loop and pocket follow the ring. Compare the shorter group in the third strip with the longer label and running text below.',
  ranges:[[39,39008004,39008010],[39,39012004,39012012],[167,167031004,167031010],[162,162310001,162310005],[199,199013005,199013013]]
 },
 tallspace:{
  title:'How far apart are the tall shafts?',
  note:'Compare the interval at writing height with the space between the upper arms. On f113v try a cut after the single shaft. On f1r follow the low horizontal stroke beneath the returning arm. The end of this form is uncertain.',
  ranges:[[200,200021027,200021035],[3,539,546]]
 },
 insidebreak:{
  title:'Can a familiar opening mark a new sentence?',
  note:'Look for an upright eye followed by high shafts on f107v. The gaps are clear, but the low strokes after the shafts vary. On f113v compare a descending pocket followed by an upright eye in two different settings. What else would support a stop?',
  ranges:[[192,192003011,192003016],[192,192021007,192021014],[192,192045016,192045024],[200,200002023,200002033],[200,200017008,200017016]]
 },
 cupcount:{
  title:'Five groups on one line',
  note:'Read the first three strips in order on f75r. Each group starts with a triangle and ring. Count the small open cups between the tall shafts and double loop. Try two, two, one, one, two. The gaps after the descending pockets persist when the count changes. Compare the last strip on f81r.',
  ranges:[[135,135078001,135078014],[135,135078015,135078026],[135,135078027,135078033],[147,147009008,147009019]]
 },
 cupwidth:{
  title:'When the room gives the wrong count',
  note:'Compare the two groups on f81r. The second has room for two cups and both fall under one ink number. Then check the narrow doubles on f80r and f113r against the wide single on f107v. The two lower tips on f80r nearly run together.',
  ranges:[[147,147009008,147009019],[145,145006008,145006014],[199,199034038,199034044],[192,192008038,192008043]]
 },
 cuplabel:{
  title:'Three labels and two lines on f82v',
  note:'Start at the ring in each detached label. Try three, one and two cups between the shafts and the double loop. Compare one and two in the last two strips of running text. Both start with an additional triangle. Check the different shapes at the tops of the shafts.',
  ranges:[[150,150101001,150101007],[150,150102001,150102005],[150,150112001,150112006],[150,150003011,150003016],[150,150001013,150001019]]
 },
 trianglefive:{
  title:'Only the middle group takes a triangle',
  note:'On row 8 of f108v read the first three strips in order. All five groups have two cups. Find the triangle on the third. On row 40 look for one in every copy. The shafts also vary. Try a cut before each triangle or before the ring when it stands alone.',
  ranges:[[194,194008007,194008018],[194,194008019,194008025],[194,194008026,194008037],[194,194040008,194040021],[194,194040022,194040028]]
 },
 triangleone:{
  title:'The same neighbours with and without a triangle',
  note:'Follow three one-cup groups on f84v. On row 3 the middle group takes a triangle. On row 14 look for it at the fourth group instead. Compare the two-cup groups on f81r, starting three sites before the possible triangle.',
  ranges:[[154,154003008,154003022],[154,154014016,154014030],[154,154014031,154014036],[147,147015007,147015017],[147,147018015,147018024]]
 },
 trianglealone:{
  title:'Does the triangle ever stand alone?',
  note:'The first mark is in a column on f76r. On f66r a pale triangle leaves room before a ring, then the next triangle touches its ring. On f105r check whether the apparent triangle after the cups is a descending pocket. On f116r the final form seems attached to the preceding ring.',
  ranges:[[137,137103001,137103001],[119,119011023,119011031],[187,187002007,187002014],[205,205002014,205002023],[205,205003001,205003009]]
 },
 darkring:{
  title:'A pocket or a ring after the triangle?',
  note:'Look at the low enclosure beside the triangle on f80v. The book gives a pocket here. The light centre, short right edge and link to the triangle favour a ring. On f78v try a ring in the corresponding dark wedge. Check the nearby descending pockets before deciding.',
  ranges:[[146,146039017,146039028],[142,142013025,142013038],[149,149027009,149027018]]
 },
 palefoot:{
  title:'Is there a faint descent beyond the loop?',
  note:'Check the pale right edge of the form just before the second triangle on f41r. Compare the other line there with the end of the middle group on f26v. A short arch could fill the same position. Look for an uninterrupted descent before trying a pocket.',
  ranges:[[81,81017001,81017010],[81,81021006,81021015],[52,52005019,52005030],[52,52005031,52005036]]
 },
 brokencurl:{
  title:'A hook and a free slant before a ring',
  note:'Look at the broken high curve above the slant on f113v. The gap comes after both. Compare the more complete returning bowls on f112v and f116r. Try keeping the doubtful curve on the left of the space.',
  ranges:[[200,200005032,200005042],[198,198015003,198015015],[205,205027033,205027047]]
 },
 openrim:{
  title:'Does the next loop close the cup?',
  note:'Compare the two groups on f81v. A line at the right of the first cup may belong to the loop. On f39v and f104v the gap is at the top. On f112r compare the two hollows after the shafts and check the line below. A similar width can hold several shapes.',
  ranges:[[148,148018022,148018033],[78,78004016,78004020],[186,186006053,186006058],[197,197005006,197005016]]
 },
 loss:{
  title:'What survives between the shafts and the loop?',
  note:'On f22v the pale round outline is wider than many cups. On f65v check the raised curve on the first strip and the crossing stroke on the second. On f85r compare the faint kink with the darker cup in the next group. Staining obscures the last example.',
  ranges:[[44,44017005,44017009],[118,118008011,118008016],[118,118012012,118012017],[155,155005036,155005043],[183,183004056,183004060]]
 },
 acrossstar:{
  title:'A near repeat at a star',
  note:'On f103v a double loop appears before the last pocket on row 36. Look for it again at the start of row 37 beside the star. On f103r check the extra triangle and the tops of the shafts. The similarities could join two lines or link two entries.',
  ranges:[[184,184036017,184036022],[184,184037001,184037005],[183,183039027,183039031],[183,183040001,183040006]]
 },
 echoedge:{
  title:'A repeat at an ordinary turn',
  note:'On f82r compare the triangle, ring and tall shafts, then find the low arch, two free slants and bowl at each end. On f84r compare the last three sites with the first three on the next line. Repetition alone gives little help in deciding where a sentence ends.',
  ranges:[[149,149003031,149003034],[149,149004001,149004004],[153,153010058,153010060],[153,153011001,153011003]]
 },
 doubleend:{
  title:'The same pair before a stop and mid-line',
  note:'On f107v find the triangle and ring twice, each time followed by tall shafts, two cups and a pocket. The line ends early and a star begins the next entry. On f103r even the two signs before the pair match, yet the writing continues. Compare the narrower middle gap on f75v.',
  ranges:[[192,192044013,192044026],[183,183046025,183046040],[136,136050035,136050046],[195,195020001,195020014]]
 },
 sixchanges:{
  title:'Four ways to write a group of six',
  note:'On f84v compare the first two sites in each strip. A triangle and ring alternate with a ring and loop. After the tall shafts look for two low cups in the first two strips and a cup and double loop in the last two. The four combinations test whether the opening can change independently of the ending.',
  ranges:[[154,154029009,154029014],[154,154006013,154006018],[154,154003013,154003018],[154,154007006,154007011]]
 },
 twoparts:{
  title:'Can the first two stand alone?',
  note:'On the foldout look between the pale gaps for a triangle with a ring on row 43, then shafts, two cups and a pocket on row 44. Compare the six together on f103r where the gap after the pocket looks small. The foldout is faint and the triangle has a short stem.',
  ranges:[[162,162045047,162045052],[162,162046024,162046031],[183,183039005,183039015]]
 },
 shifted:{
  title:'A correct guess across a space',
  note:'On f51r row 3 find the bar crossing the shafts and one extra cup. A model recovered that cup, the pocket and the ring as one sequence. Both readers put a clear gap before the ring. On rows 6 and 10 compare the gap after the pocket just before the tall shafts.',
  ranges:[[101,101003006,101003012],[101,101006010,101006015],[101,101010001,101010006]]
 },
 highloops:{
  title:'Four openings beside the flower',
  note:'The two high loops return on rows 1, 5 and 9 of f51r, then again on row 11. Compare the low strokes before the ring and the changing endings. Open the full page to judge whether each return starts a new block.',
  ranges:[[101,101001001,101001008],[101,101005001,101005006],[101,101009001,101009005],[101,101011001,101011005]]
 },
 labeltest:{
  title:'A label fits only one of two gaps',
  note:'On f80r the same pocket and ring flank two groups. Compare the first group with the inscription beside a hand on f82r. Is the low outline before the return closed? The second group on f80r ends in an arch, one slant and a bowl.',
  ranges:[[145,145027010,145027015],[149,149103001,149103004],[145,145028041,145028046]]
 },
 faintbar:{
  title:'A pale hook on the stained page',
  note:'Look above the barred pair in the stained area on f21r. Both readers suspect a hook. Compare the plainer bar on f31r and the pale raised curve beneath a root on the foldout. A similar group elsewhere cannot settle a faint stroke.',
  ranges:[[41,41008010,41008015],[61,61008010,61008015],[163,163105001,163105004]]
 },
 firstloop:{
  title:'Which line comes first?',
  note:'On f113v look between the marked bar and the pocket. The first line beside the star has a free cup and a double loop. The next has two free cups. A descending loop precedes each group and a triangle and ring follow. On f116r the order reverses. The difference helps compare groups but cannot place a sentence end.',
  ranges:[[200,200013015,200013021],[200,200014005,200014011],[205,205022006,205022012],[205,205024012,205024018]]
 },
 oldtips:{
  title:'Does the tall left tip change too?',
  note:'On f84r the first group takes a second cup and the next two take a double loop. Look closely at the tall shafts. Both readers saw a loop on the left tip only in the third group. The book leaves all three tips unspecified.',
  ranges:[[153,153005031,153005038],[153,153006010,153006017],[153,153007020,153007027]]
 },
 gaptrial:{
  title:'Which side of the pocket on f35r?',
  note:'On f35r both readers see room on each side of the narrow descending pocket between two tall forms. Try a space after the pocket. On f82r the gap before the barred pair is only 8–9 pixels. Compare the larger interval after the pocket there and the isolated ring on f31v.',
  ranges:[[69,69008004,69008010],[149,149018004,149018010],[62,62003037,62003047]]
 },
 ringtest:{
  title:'A ring where the ink is dark?',
  note:'The other five positions predict a ring after the triangle on f34r in 243 of 244 examples. Neither reader could see a definite hollow. Compare the little open cup on the foldout and the narrow eye of the last question on f105r. Keep both question marks.',
  ranges:[[67,67030001,67030007],[170,170002013,170002018],[187,187018050,187018054]]
 },
 localcups:{
  title:'Do nearby cups predict the next one?',
  note:'On f77r count four places back from each triangle. A nearby cup goes with an extra cup before the pocket. On f104v the opposite happens. Three nearby cups precede the group with a loop, one precedes the group with the extra cup.',
  ranges:[[139,139045024,139045035],[139,139046017,139046028],[186,186012023,186012034],[186,186044007,186044018]]
 },
 wraptest:{
  title:'The same ending at two kinds of turn',
  note:'Follow the ring and shafts to the pocket on f103r. Row 12 ends an entry after a double loop. Rows 38 and 39 have an extra cup instead. One continues and the other ends an entry. The final group cannot tell us where to stop.',
  ranges:[[183,183012031,183012036],[183,183038036,183038041],[183,183039026,183039031]]
 },
 countingonce:{
  title:'One example counted three times',
  note:'The first group on f82r has a double loop just before the pocket. Compare three copies with a second cup on row 23. The middle one is hard to divide into cups. Three comparisons here give us only one opening line.',
  ranges:[[149,149018007,149018014],[149,149022013,149022020],[149,149022024,149022031],[149,149022035,149022042]]
 },
 twoheads:{
  title:'Different starts after the same four places',
  note:'On f78v find the marked bar and the first pocket. A triangle and ring follow on one line, a ring and descending loop on the other. The shafts, free cup, double loop, pocket and next ring match. Test two possible beginnings for the same ending.',
  ranges:[[142,142010002,142010013],[142,142014012,142014023]]
 },
 cupcheck:{
  title:'How many cups before the pocket?',
  note:'On f79v compare the two groups after the central gap. Both readers find two free cups on the upper line and just one on the lower. The pocket below appears to span the last two boxes. Look also at the left tips of the first tall pair. The small second readings show what changes if we follow the photographs.',
  ranges:[[144,144024023,144024033],[144,144029020,144029030]]
 },
 labelcurl:{
  title:'A curl above the cup',
  note:'The only detached example of this six begins with a triangle on f66r. Look above the apparent second cup. Both readers suggest a double loop. Compare a similar group in the writing and the two shorter labels on f73r. The lower label is faint.',
  ranges:[[119,119045001,119045006],[119,119027013,119027018],[133,133028001,133028005],[133,133043001,133043005]]
 },
 labeldrop:{
  title:'Where is the descent?',
  note:'The first two labels seem to predict the pockets seen below them. Both readers instead suggest a double loop at each doubtful end. Follow the strokes next to the figures. The preceding signs are uncertain too. The last two examples show a clear space directly after a loop in running text.',
  ranges:[[126,126129001,126129006],[131,131067001,131067006],[133,133044001,133044006],[150,150112001,150112006],[191,191002019,191002024],[204,204027026,204027031]]
 },
 copychange:{
  title:'Copy or change the ending?',
  note:'On f76r both groups have two free cups. On f78r both groups again start with a triangle, ring and shafts with a free left tip. This time the second group has a double loop in place of one cup. The opening and the preceding ending together still leave a choice.',
  ranges:[[137,137014013,137014024],[141,141026012,141026023],[147,147010006,147010014],[147,147019007,147019015]]
 },
 threetips:{
  title:'Which tip changes in a series of three?',
  note:'Read the left ends of the high links on f76r. Only the middle one curls back. On f108r the outer two curl back. On f115r the first has an eye and the other two have free tips. Each bar here covers its own cups. Look for the free cup after it.',
  ranges:[[137,137037007,137037021],[193,193032022,193032036],[203,203043011,203043024],[203,203043025,203043031]]
 },
 nextbowl:{
  title:'Does the extra cup predict a bowl?',
  note:'Compare the last group on each line. On f84v the returning bowl follows the version with two cups. It takes only two locations to write the next group because the arch, two slants and bowl share one box. On f115v the bowl follows the other version. One extra cup in this last comparison is disputed.',
  ranges:[[154,154029009,154029016],[154,154012022,154012030],[204,204003029,204003040],[204,204015021,204015031]]
 },
 startiptwo:{
  title:'The shorter group before a star',
  note:'On f103r a five ends the line. A star and a six follow. The tall left tip changes from looped to free. Inside f108r the first tip is unclear. On f111r both readers find an extra cup inside the box for the first pocket. Neither comparison proves that the internal space ends a sentence.',
  ranges:[[183,183039027,183039031],[183,183040001,183040006],[193,193027018,193027028],[195,195025013,195025023]]
 },
 orderturn:{
  title:'Both orders on the same line',
  note:'Read from the first ring on f103r, then from the next triangle farther along the same line. Five then six becomes six then five if the low form after the second break is a ring. One reader suggests an arch. Compare other longer groups followed by shorter ones.',
  ranges:[[183,183027008,183027018],[183,183027046,183027056],[183,183050020,183050030],[192,192046022,192046032],[193,193010009,193010019]]
 },
 starterpair:{
  title:'One more pair of shafts after the star',
  note:'On f107v the four places before the star reappear after an extra pair of shafts. On f95v the same sequence fits on one line. The extra shafts there have a free left tip. A second possible break follows them after just 12 px.',
  ranges:[[192,192010028,192010031],[192,192011001,192011005],[172,172011007,172011015]]
 },
 uncertainarch:{
  title:'Is the arch continuous?',
  note:'Compare the arch before the projecting foot in the first group on f104r with f113v. A faint break on f113v would give a cup and a slant. Now look just before the descending loop in the opening group on the second line of f104r. Both readers see a ring there.',
  ranges:[[185,185011033,185011043],[200,200036011,200036021],[185,185012001,185012012],[200,200036022,200036033]]
 },
 redstar:{
  title:'Which line does the red star begin?',
  note:'Follow f112v from the right edge to the left. The short line starts above the centre of the red star. The next tall head is level with it. Try carrying the first group onto the short line and ending the entry after that line. Compare the similar sequence on f40v beside the flower.',
  ranges:[[198,198030047,198030050],[198,198031001,198031003,[496,1956,970,2231]],[198,198031015,198031019,[1190,2075,1620,2214]],[198,198032001,198032006,[496,2030,970,2260]],[80,80009010,80009016]]
 },
 filledtips:{
  title:'Which copy keeps both tips?',
  note:'At the star on f103r the first tall pair has a left eye and the second a free tip. Earlier on the page their order reverses. On f79v the second tip is filled. A dark patch cannot establish whether the tip enclosed a space. Check the narrow interval after the last pocket too.',
  ranges:[[183,183039027,183039031],[183,183040001,183040006],[183,183026007,183026017],[144,144024029,144024039]]
 },
 overhang:{
  title:'A tall stem between two gaps',
  note:'On f8v find the tall stem with a high sweep. Both readers saw 42–44 px before it and 25 after. Try the second dot to read the stem alone. The following tall sign crosses its low bar. Compare the smaller sweep in the first line and the 20 px between loops on line five.',
  ranges:[[18,18021008,18021017],[18,18001022,18001026],[18,18011008,18011013]]
 },
 lowerbody:{
  title:'Where a gap can mislead',
  note:'Compare the high head spanning the opening bars on f8v with the free curl after the ring on f7r. A break in the second example leaves the curl alone. On the last strip the model splits two close cups and misses the wide space after the pocket.',
  ranges:[[18,18001002,18001008,[468,308,878,581]],[15,15016001,15016008],[18,18021001,18021010]]
 },
 pocketpair:{
  title:'Which pocket closes the group?',
  note:'On f28r the opening between consecutive pockets is three times the width of the one after them. In the next strip the two rings divide after a marked bar and its first ring. On f8v the pocket before the tall pair defies the usual pattern. Both readers give 21 px on its right. One hesitates.',
  ranges:[[55,55017005,55017014],[55,55009001,55009008],[18,18013004,18013009]]
 },
 twinbar:{
  title:'A repeated five and two different starts',
  note:'On f28r compare the first five places with the next five. Both end with a ring and a high curl. On f8v a marked bar and a pair of tall shafts each precede the same ring and descending loop. Check the gaps on both sides before grouping the last two places alone.',
  ranges:[[55,55003001,55003013],[18,18029001,18029009]]
 },
 sixlabel:{
  title:'Does the label end here?',
  note:'A faint six on f71r resembles the first six places shown on f115v. Try a division after the descending loop. The opening is smaller than the one between two copies on f105r. Watch how the left tip of the tall pair changes between those copies.',
  ranges:[[204,204042011,204042021],[129,129030001,129030006],[187,187016027,187016038],[177,177009032,177009037]]
 },
 tightgap:{
  title:'Two familiar groups with little room between',
  note:'The first four on f31r also stand alone beside a drawing. The last four recur separately too. Both readers see just 11 px between them. On f30v a double loop and pocket follow the first four instead.',
  ranges:[[61,61015008,61015015],[163,163105001,163105004],[60,60010003,60010008]]
 },
 tipchange:{
  title:'Two labels and an extra triangle',
  note:'Compare the first ring beside each drawing on f102v. A thin tail descends from one of them. In the text a triangle can precede the ring. Check both the tail and the top of the left shaft before treating these as the same word.',
  ranges:[[182,182101001,182101006],[182,182102001,182102006],[182,182010021,182010027],[182,182011012,182011017]]
 },
 repeatfive:{
  title:'Five places that can split in two',
  note:'On f79v a ring, descending loop, paired shafts, cup and pocket recur at the start and end of five lines. Both times the shafts have a free left point. On f80v the opening before them triples. On f108r it narrows again.',
  ranges:[[144,144023001,144023006],[144,144027019,144027023],[146,146016002,146016007],[193,193029022,193029027]]
 },
 fivelines:{
  title:'An echo inside a longer passage',
  note:'On f78v five places recur four lines later, with a different left tip. The passage continues. On f103v a ring, descending loop, marked bar and cup appear on both sides of a proposed stop. A possible double loop intervenes on the first side. Neither repetition decides where a sentence ends.',
  ranges:[[142,142003001,142003006],[142,142007036,142007040],[184,184036017,184036022],[184,184037001,184037005]]
 },
 resetting:{
  title:'Which line does the star mark?',
  note:'On f114r the first star faces the bodies of the signs. The next two stars shown here are near both a low group and the head on the line below. Compare rows 41 and 42 around the same red star. A star can locate an entry more readily than a sentence.',
  ranges:[[201,201019001,201019007,[62,1250,486,1450]],[201,201038001,201038006,[43,2450,469,2650]],[201,201041001,201041007,[45,2660,610,2880]],[201,201042001,201042007,[45,2660,610,2880]]]
 },
 threebeginnings:{
  title:'One ending with three beginnings',
  note:'On f78v start just after the first dot. Find the tall pair, one cup, double loop and pocket. All three have a free left point. A ring precedes them in the second example and a triangle with a ring in the third. The same two neighbours stand outside all three groups. Can the four places stand alone?',
  ranges:[[142,142002026,142002031],[142,142003017,142003023],[142,142018007,142018014]]
 },
 tipcontrast:{
  title:'The left eye changes on the same page',
  note:'With a triangle following the group, the first two tall pairs have a small eye at the left. The third has a free point. Compare One ending with three beginnings. Treating every tall pair alike would give a second exact set of three.',
  ranges:[[142,142015026,142015031],[142,142008006,142008012],[142,142013010,142013017]]
 },
 tipreverse:{
  title:'Where the triangle predicts the wrong tip',
  note:'On f84r hold both neighbours fixed. The ring alone precedes a free left point. Add the triangle and the point returns to make a small eye. Across four comparison pages the opposite is more common. Check the left eye beside the ring on f84v too.',
  ranges:[[153,153006020,153006026],[153,153020023,153020030],[154,154010006,154010012]]
 },
 thinlink:{
  title:'A faint stroke across a gap',
  note:'On f66r compare the two triangles. Both readers doubt a link at the first one and see a fine link to the ring at the second. The boxes miss that stroke. On f32v the gap after the ring more than doubles between rows seven and nine.',
  ranges:[[119,119011022,119011032],[64,64007012,64007018],[64,64009012,64009018]]
 },
 ringbreak:{
  title:'Can the triangle and ring stand alone?',
  note:'On f49r compare 40 px after the first ring on line two with 19–21 px after the corresponding ring on line eight. Try the second space with and without a dot. The tall shafts have nearly as much room on their other side.',
  ranges:[[97,97002022,97002028],[97,97008010,97008016],[64,64009012,64009017]]
 },
 assigned:{
  title:'Can the opening predict a later group?',
  note:'Pair row one with four and row five with six on f44r. Each later group sits between a pocket and a double loop. The opening helps put two supplied options in order, yet neither later group was recovered when hidden. The ring and double loop together are a clue to the first pairing.',
  ranges:[[87,87001001,87001007],[87,87004013,87004018],[87,87005001,87005005],[87,87006024,87006029]]
 },
 falseopening:{
  title:'An opening that may run longer',
  note:'On f111r the descending loop on row one has only 6 px on either side. Try the old dot after it. Pair row one with four and row seventeen with nineteen. In the later groups one tall pair has a left eye and one a free point. The readers disagree about the ring before the latter.',
  ranges:[[195,195001001,195001007],[195,195004002,195004009],[195,195017001,195017006],[195,195019002,195019009]]
 },
 loopseries:{
  title:'Three groups ending in a descending loop',
  note:'On row 31 of f107r try a space after the first descending loop. An arch and loop follow. Then a tall pair precedes another arch and loop. Compare the space before the tall pair on f105v and look for the extra slant after the arch there.',
  ranges:[[191,191031020,191031028],[191,191026016,191026022],[188,188019026,188019035],[188,188023030,188023036]]
 },
 twodescents:{
  title:'Between the two loops or after them?',
  note:'On f111v try a dot between the descending loops. The f107r parallel has 38–39 px there and only 5–8 before the shafts. On f116r the larger gap comes after the second loop. The left tip near the fold is hard to read.',
  ranges:[[196,196006034,196006040],[191,191021029,191021035],[205,205030032,205030039]]
 },
 shorter:{
  title:'A repeated group changes its head',
  note:'On f104r removing the triangle appears to give two copies on row 37. Both readers see a left eye on row 36 and two free points on row 37. They also question the arch after the first tall pair. The two shorter groups agree better with each other.',
  ranges:[[185,185036007,185036011],[185,185037013,185037016],[185,185037020,185037023],[185,185036039,185036042],[185,185037038,185037042]]
 },
 tworoots:{
  title:'Two lines interrupted by one root',
  note:'Read each line across the root on f87v. Compare the first line with f17v and the second with f58r. The four places in each reading occur together elsewhere. Exchanging the right pieces also produces familiar groups. Both interruptions remain open.',
  ranges:[[160,160014015,160114001,null,14],[160,160015014,160115002,null,15],[34,34003014,34003017],[115,115022026,115022029]]
 },
 plantcut:{
  title:'The plant hides the critical gap',
  note:'The two slants under the curl on f23v sit to the left of the plant. On f104r only 9 px separate the curl and the next ring. That is about the same as the following gap. Try reading through on f104r. The shared sequence cannot measure a missing gap on f23v.',
  ranges:[[46,46019017,46020002],[185,185040019,185040024]]
 },
 reversedpair:{
  title:'Two groups in opposite orders',
  note:'On f15r look for a double loop followed by an arch, two slants and a bowl. It comes before the barred pair, ring and descending loop across the stem, and after them lower down. But the lower pair could be two separate cups. On f24r the barred pair, ring and descending loop appear on both sides of the other group.',
  ranges:[[29,29003013,29018006,null,3],[29,29014007,29014013],[47,47018006,47018013]]
 },
 tightpair:{
  title:'The same neighbours almost touch',
  note:'Compare the interval from the descending loop to the double loop on f100r. Readers see 8–10 px in the first copy and 29–32 px in the next. On f17v the same neighbours leave 56 px and then just 6 px in one row. The two forms may sometimes belong together.',
  ranges:[[177,177005007,177005014],[177,177008010,177008017],[34,34008008,34008018]]
 },
 twiceafter:{
  title:'Return to the text after a plant',
  note:'The barred pair, ring and descending loop occur twice on f8v and once on f10r after the drawing. Look at the clear gap after the third sign on f10r. Predicting what follows a picture does not tell us whether the author began a sentence there.',
  ranges:[[18,18016007,18017006,null,8],[21,21010021,21011005,null,8],[47,47018006,47018013]]
 },
 loopforecast:{
  title:'Three possible descending loops',
  note:'The order of the four known places predicts a descending loop in each hole. Both readers allow it each time. At least one hesitates in every case. The surrounding signs alone also predict the loop. Leave the holes open.',
  ranges:[[38,38003005,38003009],[73,73008002,73008006],[76,76009005,76009009]]
 },
 failedguess:{
  title:'Four predictions that fail at the ink',
  note:'The pattern calls for a barred pair in the first two holes, an arch with two slants and bowl in the third and a double loop in the fourth. Compare the readers’ alternatives below. On f37r the predicted division wins by only one or two pixels.',
  ranges:[[73,73013005,73013009],[97,97014010,97014014],[103,103001032,103001036],[155,155024027,155024031]]
 },
 curlcut:{
  title:'Is the arch alone between two spaces?',
  note:'On f104v try a space after the curl. Its 22–25 px gap comes close to the 26 px gap after the bowl. Compare f58v. The faint curl on the foldout and the 13 px gap on f115r make a uniform split risky. The sequence occurs both within and at the ends of passages.',
  ranges:[[186,186014022,186014027],[116,116007037,116007042],[162,162041033,162041038],[203,203034016,203034021]]
 },
 ringalone:{
  title:'Would one ring stand alone?',
  note:'The ring after the large gap on f29v leaves another 20–22 px before the tall pair. On f38v compare 60–61 px before the ring and 20 px after it. Elsewhere the shafts usually stand very close to the ring. Leave the right edge open.',
  ranges:[[58,58025005,58025011],[76,76009005,76009012],[76,76007022,76008005,null,4]]
 },
 firstdivision:{
  title:'Two ways to divide a beginning',
  note:'On f77v a prediction from the outer signs puts the break after the third place. Giving extra weight to sentence beginnings moves it to the fourth. Both readers see 17 px after the ring. On f80r the two readers doubt even the proposed space after the fifth place.',
  ranges:[[140,140024001,140024008],[22,22004001,22004010],[145,145030001,145030007]]
 },
 paneljump:{
  title:'Two apparent sentence openings',
  note:'On the foldout the next line starts over 2,400 pixels higher, in a different panel. On f112v the fourth and fifth places leave only 8 px between their boxes, yet 31–34 px between the lower bodies. Neither success gives us a way to find the next sentence.',
  ranges:[[157,157039016,157039021],[157,157040001,157040010],[198,198010012,198010018],[198,198011001,198011009]]
 },
 doubleopening:{
  title:'Seven places written twice',
  note:'The repeated run on f103r follows a proposed sentence ending. Compare ordinary line turns on f79v and f77r. The first tall pair on f77r has a left eye. The remaining five show a free point. The repetition by itself cannot tell us where to put ¶.',
  ranges:[[183,183045001,183045014],[144,144004001,144004014],[139,139029001,139029014]]
 },
 palestar:{
  title:'Which line goes with the pale star?',
  note:'The full row above gives little warning of an ending. The star sits near the low bodies of the next line and the high strokes below it. Compare the following group of signs. Keep the break after the full row tentative.',
  ranges:[[186,186010043,186010050],[186,186011001,186011006,[300,765,820,980]],[186,186023001,186023009],[186,186025001,186025009]]
 },
 uncertainloop:{
  title:'Four readers on f8r',
  note:'In the first gap in the reading, four readers suggest a curl. In the next, three suggest a descending loop and one a curl. Compare the intervals either side of that form. In the last, readers divide equally on whether the fleck above belongs with the cups.',
  ranges:[[17,17013010,17013016],[17,17016010,17016016],[17,17024007,17024014]]
 },
 changedhead:{
  title:'Compare the tip before two endings',
  note:'Follow the ring to the tall pair at the second place. Both readers see a free point in the first passage and a left eye in the third. The four combinations in the book are a lead. The strokes at the start already complicate the proposed exchange.',
  ranges:[[192,192038003,192038013],[192,192047025,192047035],[190,190038014,190038024],[204,204044011,204044021]]
 },
 twocontinuations:{
  title:'Where the two lines come together',
  note:'On f111v start at the ring before the tall pair. The arch with two slants and a bowl is followed by 23 px in one row and 33–34 px in the other. The same barred pair, crossed shafts and pocket follow both gaps. Compare how differently the rows begin.',
  ranges:[[196,196013001,196013010],[196,196035001,196035009]]
 },
 twohooks:{
  title:'Two endings on f37r',
  note:'Look at the third place in each group on f37r. An angled foot rises faintly to a high hook in the first. The second has a small eye with a descending stroke. Compare the hooks in the two lines below. On f4r both groups end in a descending stroke.',
  ranges:[[73,73007001,73007006],[73,73009001,73009009],[73,73010006,73010009],[9,9003005,9003010]]
 },
 longspan:{
  title:'Where does the group begin?',
  note:'Work back from the descending loop through a ring, two cups under a bar, tall shafts and a ring. On f22r a dropping triangle touches the first ring. Try the whole span first, then try separating the last three places.',
  ranges:[[12,12005017,12005023],[88,88002020,88002026],[43,43002011,43002018],[60,60003001,60003008]]
 },
 tallrings:{
  title:'A break before the bar or loop',
  note:'On the foldout a large interval follows the shafts. The bar, ring and loop then occur twice. On f45r the widest internal interval comes just before the loop. Compare both with f56r, where the space after the second pair of shafts is disputed.',
  ranges:[[178,178017029,178017038],[89,89011005,89011012],[111,111008001,111008007],[111,111008008,111008014]]
 },
 threeloops:{
  title:'Two double loops side by side',
  note:'On f30v the first row has a descending loop before the gap. In the next row a double loop takes its place. Follow the fine line below that double loop toward the drawing. The separation survives either reading of the line.',
  ranges:[[60,60003001,60003009],[60,60004015,60004022],[43,43018012,43018019],[50,50003005,50003013]]
 },
 freecurl:{
  title:'Can a curl stand alone?',
  note:'Look for room on both sides of a single curl. On f80r the interval to the right is shorter than the one before it. In the second example the curl follows a ring. In the third it follows a descending loop. A detached ending remains possible.',
  ranges:[[145,145041005,145041011],[167,167010009,167010015],[167,167015009,167015015]]
 },
 curledpair:{
  title:'Measure between the feet',
  note:'On f46r the high arc hides much of the space before and after the foot. The four readers separate it on both sides. On the back of the leaf an arch and slants follow a similar curl. One reader hesitates over the right interval there.',
  ranges:[[91,91008023,91008030],[92,92002043,92002050],[91,91006037,91006044],[92,92005039,92005046]]
 },
 shortlines:{
  title:'Five places below the divider',
  note:'Compare the dark first form on f68v with the double loop at the start of the short line on f75v. Both could continue with an arch, curl, ring and descending loop. On f75v the apparent arch may be a cup and a separate slant. Try a division after the curl too.',
  ranges:[[124,124006009,124006013],[136,136026001,136026005],[124,124006014,124006017]]
 },
 withorwithout:{
  title:'Four places beside a star',
  note:'The short group on f68r ends with a ring and descending loop. On f42v the tall form also has two eyes, but the following ring stands farther away. Compare f82r, where both readers question the arch, with f39v, where they favour one.',
  ranges:[[123,123022001,123022004],[84,84004003,84004006],[149,149103001,149103004],[78,78015007,78015010]]
 },
 threeacross:{
  title:'Check the foldout before choosing',
  note:'After the first ring on f90v, a faint return suggests a curl. Looking three places past the break favoured it too. But the nearby matches give three descending loops and a pocket. A single cup is still possible on f90v.',
  ranges:[[166,166001002,166001008],[162,162009033,162009040],[162,162020003,162020010],[162,162039009,162039016],[163,163011015,163011022]]
 },
 cupending:{
  title:'A pocket after cups',
  note:'The longer comparison predicts a pocket at the first three question marks. Two readers suggest it at all four. Keep the suggestions tentative. At the fourth the two predictions were a ring and a cup.',
  ranges:[[104,104004023,104004030],[17,17008001,17008007],[70,70018009,70018015],[25,25001030,25001037]]
 },
 missedreturn:{
  title:'Does the last slant belong to the bowl?',
  note:'A separate curl and a slant ending in a bowl give different lengths. On f39v the first readers favour a curl, but a further reader suggests the bowl. At the last example both methods miss a possible long descent.',
  ranges:[[14,14019001,14019008],[78,78015001,78015006],[13,13006006,13006013],[105,105001001,105001007]]
 },
 downloop:{
  title:'Where the short comparison wins',
  note:'At the first question mark the two readers suggest a descending loop. A longer comparison predicted a curl. A loop also fits before the tall pair on f78v. Compare the tight interval before the shafts in the third example.',
  ranges:[[201,201044028,201044034],[142,142027001,142027006],[183,183016005,183016010],[142,142023001,142023006]]
 },
 localtails:{
  title:'Three reasons to keep an ending open',
  note:'A stroke from above crosses the high return in the first passage. In the second, the long descent meets a shaft below. In the third, what looks like a curl in the book could be a separate cup. The next group starts with an arch and three slants.',
  ranges:[[143,143033033,143033038],[92,92002045,92002052],[176,176019032,176019038]]
 },
 starstarts:{
  title:'Two stars and an ordinary turn',
  note:'Read the rows in pairs on f104r. The first two turns face stars, the last does not. Try exchanging the first two openings. The preferred order changes with the way we made groups elsewhere. A star could introduce several sentences.',
  ranges:[[185,185004028,185004035],[185,185005001,185005008],[185,185021018,185021025],[185,185022001,185022008],[185,185023047,185023054],[185,185024001,185024008]]
 },
 curlside:{
  title:'Which side takes the curl?',
  note:'On f80r the first three curls follow a pocket. The first and third fit close to the bar. The middle one has room on both sides. Below them an arch precedes the curl and a wider gap follows. Test the bar, cup and pocket with and without the curl.',
  ranges:[[145,145018023,145018030],[145,145022008,145022014],[145,145026004,145026010],[145,145039011,145039017]]
 },
 pocketcurl:{
  title:'A curl between two copies',
  note:'On f15v a barred pair and pocket recur around a curl. Is the curl part of either copy? Compare the closer fit to the right on f80r. In the last two examples on f15v a ring comes before the curl and the gap follows it.',
  ranges:[[30,30007011,30007015],[145,145014004,145014010],[30,30005002,30005008],[30,30011008,30011014]]
 },
 lonefoot:{
  title:'What if the curl is separate?',
  note:'On f46r and f46v the curved upper stroke reaches into the gap. Compare the feet. The first two proposals leave the curl on its own. The following arch is faint in the first. In the second the link to the curl is uncertain. Try joining each curl to the right as well.',
  ranges:[[91,91012013,91012017],[92,92005040,92005044],[91,91007021,91007027],[92,92010003,92010009]]
 },
 highshaft:{
  title:'One interruption in 669 copies',
  note:'On f56r follow the right shaft of the long high stroke. It ends between the free cup and pocket. This is the only wide internal interval among the three-place copies tested outside f80. On f80r the same three places are close. On f6v the supposed pocket has a short leg. Try an arch before the curl.',
  ranges:[[111,111001001,111001010,[319,373,848,612]],[145,145022008,145022014],[145,145026004,145026010],[14,14002016,14002020]]
 },
 onecurl:{
  title:'One extra curl between the same neighbours',
  note:'Compare the middle group on f111v and f80r. The extra curl on f80r sits 24–29 px from the first pocket and only 5 px from the bar. After the second pocket the feet leave 21 and 26 px. Try the curl with the group on its right. The tall tips are less certain.',
  ranges:[[196,196047006,196047016],[145,145026001,145026012]]
 },
 lostbar:{
  title:'Is there a bar over the first two cups?',
  note:'Look at the second group on f103r. Four readers could make out the cups but could not confirm the bar. Compare the clearer connection in the next strip. The last two examples have the same central group in the book. Look closely at the free cup near the right edge on f82v.',
  ranges:[[183,183050013,183050025],[193,193015004,193015016],[150,150025001,150025010],[205,205028001,205028010]]
 },
 barcurl:{
  title:'Can a raised curl change the middle group?',
  note:'Both strips start with a double loop and a series of short strokes. Compare the mark above the bar in the next group. The pockets at the end of those groups stand well clear of the following rings. The left tips on the shafts are harder to compare.',
  ranges:[[125,125002001,125002008],[155,155015007,155015014]]
 },
 looporshaft:{
  title:'A loop on f93r and a shaft on f66r',
  note:'A barred pair and ring often lead to a descending loop. On f93r a narrow eye and weak spur fit that prediction. On f66r a tall shaft intervenes instead. Both readers put the larger gap after it. The last two strips test other continuations.',
  ranges:[[167,167017010,167017014],[119,119014001,119014007],[13,13001008,13001014],[13,13003006,13003012]]
 },
 lastfoot:{
  title:'A ring beyond the last curl on f113v',
  note:'At the far right of the first strip a low ring beside the curl has no separate number here. The readers leave only 5–6 px between them. Compare the short group in the next label and the longer label below it. On f107v the same five places lead into a curl and arch.',
  ranges:[[200,200010047,200010055,[2070,600,2460,750]],[131,131143001,131143005],[128,128025001,128025008],[192,192043034,192043041]]
 },
 beforepocket:{
  title:'An extra double loop before the pocket',
  note:'Compare two passages on f107v. In the first the pocket comes directly after a cup. In the second a double loop intervenes. On f14r the apparent gap after the cup could fall after a pocket instead. Look for a faint descending diagonal.',
  ranges:[[192,192043034,192043041],[192,192005034,192005039],[27,27015001,27015006]]
 },
 shortarch:{
  title:'Rechecking the apparent pocket on f6v',
  note:'I previously took the penultimate form on f6v for a pocket before a curl. All four readers see a short arch. Compare the long tail in the middle of the second strip and the pocket near the tall stroke on f56r. Watch where the leg actually ends.',
  ranges:[[14,14002016,14002020],[145,145026004,145026010],[111,111001006,111001012]]
 },
 onscales:{
  title:'The open foot above the scales',
  note:'In the first strip three readers favour a high curl and one a double loop. Look for a lower rim. Compare the faint cups in the second strip, the next group around the same wheel in the third and the fuller lower loop in the fourth. Check the high turn separately from the foot.',
  ranges:[[132,132015007,132015013],[130,130210001,130210007],[132,132001001,132001007],[133,133001001,133001008]]
 },
 archapart:{
  title:'Does the arch start a new group?',
  note:'Check the interval after the high return. In three strips the arch and descending loop stand apart on both sides. On f82v the first interval shrinks to 12–15 px and the shape of the return is disputed. Try both divisions there.',
  ranges:[[95,95007026,95007034],[189,189032033,189032040],[190,190013018,190013026],[150,150013040,150013047]]
 },
 looseend:{
  title:'Long matches broken by the gap',
  note:'The two strips appear to have the same seven places. Both pairs of readers leave at least 45 px before the last arch and loop. In the lower strip the form at the start of the match looks open. Check it before assuming a ring.',
  ranges:[[171,171002009,171002015],[198,198038006,198038012]]
 },
 threepockets:{
  title:'Three pockets at the end of the line',
  note:'On f76r count three similar groups. The second pocket leaves 24 px before an extra loop. The next line starts with a double loop before a similar group. Compare the turn at a star below. The match there depends on skipping signs at the turn.',
  ranges:[[137,137014034,137014047],[137,137015001,137015006],[199,199036009,199036014],[199,199037001,199037006]]
 },
 tinypoint:{
  title:'A speck between two groups on f116r',
  note:'Between the loop and ring on f116r a tiny dot sits just above the head of the line below. Compare the wider interval on f94r. At the end of the second group on f116r look for a closed foot where the book has a curl. The match on f40v is shorter.',
  ranges:[[205,205021028,205021039,[1120,1212,1610,1405]],[169,169002018,169002029],[80,80018009,80018017]]
 },
 twostars:{
  title:'Two different stars and one continuous line',
  note:'Compare the two groups on f94r with an ending and a beginning beside different stars. The two fragments come from different pages. Their resemblance does not establish a sentence turn in the first strip.',
  ranges:[[169,169002018,169002029],[191,191033030,191033035],[197,197005001,197005006]]
 },
 turninside:{
  title:'An ordinary turn inside a repeated sequence',
  note:'Compare the middle of the line on f78v with the last six and first six places across an ordinary turn on f80v. Check which signs actually meet at the turn. Similar neighbours can span it without a star or a conspicuous restart.',
  ranges:[[142,142016015,142016026],[146,146021027,146021032],[146,146022001,146022006]]
 },
 doubleguess:{
  title:'Two unread places on the same page',
  note:'After the two shafts, bar and cup, both readers see a double loop in the first strip. They tentatively see one in the second. The endings differ. Compare the narrow descending pocket in the third strip, where the same prediction failed.',
  ranges:[[201,201032023,201032029],[201,201036040,201036046],[38,38001018,38001024]]
 },
 beforetwo:{
  title:'Can the last two places predict the start?',
  note:'Compare the two groups after the larger breaks in the first two strips with the group at the beginning of the third. The readers suspect a raised mark above a bar in all three. Neither the cup and pocket nor the ring and descending loop reliably predict the bar.',
  ranges:[[17,17036005,17036011],[30,30004007,30004013],[18,18018001,18018004]]
 },
 twofinishes:{
  title:'Two matching endings on f66v',
  note:'Compare the first and last strips. Each has the same six places with a clear gap after three. Line four reaches the margin. Try a word space there before the middle strip. Line five ends about 800 pixels earlier. Keep its sentence mark provisional in meaning.',
  ranges:[[120,120004035,120004040],[120,120005001,120005006],[120,120005018,120005023]]
 },
 acrossthree:{
  title:'Could those two halves make one word?',
  note:'Join the last three on line four of f66v to the first three below. Compare f76r, where the middle gap is only 11–12 px, with f34r, where readers estimated 17 and 28. Both readings deserve a test.',
  ranges:[[120,120004038,120004040],[120,120005001,120005003],[137,137021034,137021039],[67,67015007,67015012]]
 },
 narrowloop:{
  title:'A loop or a short slant before the bar?',
  note:'The book gives the same six places on all three strips. In each, one reader saw a short slant in the third place. The gap to the bar is small. If the third sign changes, the case for joining the halves on f66v gets weaker.',
  ranges:[[151,151015021,151015026],[201,201020009,201020014],[204,204003041,204003046]]
 },
 nextcup:{
  title:'Change what follows the bar',
  note:'Keep the first four places from the f66v turn. Now a cup and ring follow the bar. All four copies have a clear interval before the bar, about 27–31 px. The last ring on f31v is doubtful.',
  ranges:[[162,162026007,162026012],[151,151104001,151104006],[62,62006014,62006019],[202,202026005,202026010]]
 },
 eyegap:{
  title:'The gap moves past the ring',
  note:'Look at the second tall pair. In the first copy on f105v and on f107r its left shaft has an eye. A clear gap follows the high curl. The two middle copies have a free tip and only 10–12 px after the curl. In the third strip the gap comes after the ring.',
  ranges:[[188,188007006,188007015],[188,188007017,188007026],[188,188010017,188010026],[191,191026019,191026028]]
 },
 eyetest:{
  title:'Both tips can lead to a wide gap',
  note:'The local pattern fails elsewhere. Before a ring, both forms have the same median interval of 38.5 px across 30 further copies. Compare the free points on f58v. The first leaves 42–43 px and the second only 17.',
  ranges:[[185,185039037,185039043],[192,192008012,192008018],[116,116006001,116006007],[116,116025028,116025034]]
 },
 beforebar:{
  title:'A different neighbour after the curl',
  note:'A free point can precede a gap of 57 px before the bar. The looped example on f105v leaves 30–31 px. Do not divide from the tip alone.',
  ranges:[[188,188036020,188036025],[191,191049014,191049019],[185,185025004,185025009]]
 },
 doublepair:{
  title:'Four copies on f108v',
  note:'Read in pairs. A gap of 34–37 px separates the first two and 28–31 px the last two. The fourth tall pair has an enclosed left eye. The low cups are close enough for their indexed positions to shift. The repeated group has a plausible end even though its exact spelling remains uncertain.',
  ranges:[[194,194040008,194040014],[194,194040015,194040021],[194,194042045,194042051],[194,194042052,194042058]]
 },
 bowlsagain:{
  title:'Different tips and a low bowl on f116r',
  note:'The same book sequence appears on three nearby lines. Readers see a low bowl where the book shows a high curl. The first left shaft also has a loop. The short group can recur on either side of a star.',
  ranges:[[205,205020011,205020018],[205,205022010,205022017],[205,205023010,205023017]]
 },
 samecentre:{
  title:'A bar and cup between two gaps',
  note:'On f107v the same four places recur between gaps on neighbouring lines. Look four places to the left of the bar. A ring in one copy gives way to a loop in the other. The central group can survive a change of neighbour.',
  ranges:[[192,192011006,192011016],[192,192012018,192012028]]
 },
 facingstar:{
  title:'Does the star belong to a short line?',
  note:'On f103r two stars face short lines after full ones. The intervening opening follows a short line but has no star of its own. Try keeping the two shafts at the first start with the following bar. Both readers see just 6–9 px between them.',
  ranges:[[183,183042001,183042008,[288,2350,800,2532]],[183,183043001,183043008,[288,2420,930,2600]],[183,183044001,183044008,[288,2490,780,2670]]]
 },
 touchingstars:{
  title:'One ornament or two starts?',
  note:'The small star near the first strip on f106r touches a ray of the larger one below. The short line between full rows is real. Which star, if either, starts a sentence is open.',
  ranges:[[189,189007001,189007008,[128,536,720,770]],[189,189008001,189008008,[128,566,720,800]]]
 },
 underarm:{
  title:'A space under the long arm',
  note:'On f106r the lead reaches over the next bar. At the feet both readers see 32–35 px. Try a separate lead, with the shared upper space as a reason to test attachment too. The position of the star remains ambiguous.',
  ranges:[[189,189038001,189038008,[213,2532,845,2750]],[183,183042001,183042004,[310,2380,640,2510]]]
 },
 rings:{
  title:'Open tops before shafts or loops',
  note:'Try a ring at the first question mark in each strip. Look for an actual closing stroke before accepting it.',
  ranges:[[146,146006024,146006027],[146,146033017,146033022],[187,187002014,187002018],[201,201044036,201044038]]
 }
}
// Reader proposals are comparisons only. Trial edits always target the book above.
const alternatives={
 120004035:[120004040,'Two groups of three','G3a G57 G54','G64 G57 G54'],
 120005018:[120005023,'Same ending on the short line','G3a G57 G54','G64 G57 G54'],
 137021034:[137021039,'Test as a single group','G64 G57 G54 G2 G64 G75'],
 67015007:[67015012,'Test a break before the bar','G64 G57 G54','G2 G64 G75'],
 188007006:[188007015,'Possible free point, then a left eye','G54 G3 G57 G8 G8 G9','G87 G3b G57 G8 G63','G87 G54'],
 188007017:[188007026,'Try a space in the same position','G54 G3a G57 G8 G8 G9','G87 G3a G57 G8 G63','G87 G64'],
 188010017:[188010026,'Keep the ring with the curl','G54','G3a G57 G8 G8 G9','G87 G3a G57 G8 G63 G87','G54'],
 191026019:[191026028,'Left eye in the middle','G54','G3a G57 G8 G8 G9','G87 G3b G57 G8 G63','G87 G3a'],
 194040008:[194040014,'Free point, second cup faint','G1 G87 G3a G296 G296 G64 G75'],
 194040015:[194040021,'Free point again','G1 G87 G3a G296 G296 G64 G75'],
 194042045:[194042051,'Free point','G1 G87 G3a G296 G296 G64 G75'],
 194042052:[194042058,'Left eye on the fourth copy','G1 G87 G3b G296 G296 G64 G75'],
 205020011:[205020018,'Left eye and possible closed bowl','G75','G1 G87 G3b G57 G8 G9b','G2'],
 205022010:[205022017,'Free point, arch uncertain','G75','G1 G87 G3a G57 G8 G9a','G2'],
 205023010:[205023017,'Free point and bowl','G75','G1 G87 G3a G57 G8 G9a','G2'],
 183042001:[183042004,'Try a left eye and no space','G3b G5 G296 G75'],
 145026001:[145026012,'Extra curl with the bar','G1 G87 G3a G296 G296 G75','G63 G2 G296 G75','G3b G57 G8 G9'],
 196047006:[196047016,'Shorter middle group, tips uncertain','G1 G87 G3 G296 G296 G75','G2 G296 G75','G3 G57 G8 G9'],
 167017010:[167017014,'Possible descending loop before the break','G3a G2 G87 G54','G63'],
 14002016:[14002020,'Short arch before the curl','G63','G2 G296 G57 G63'],
 200010047:[200010055,'Try the low ring with the last curl','G63','G57 G63','G87 G7a G2 G296 G75','G63 G87'],
 132015007:[132015013,'Try a curl where the low rim is open','G87 G3a G2 G296 G63 G57 G54'],
 201032023:[201032029,'Double loop before an arch and slant','G3b G2 G296 G64 G57 G8 G9','G1 G87'],
 201036040:[201036046,'Possible double loop before a pocket','G3b G2 G296 G64 G75','G1 G87'],
 18018001:[18018004,'Possible raised mark above bar','G5 G87 G54','G87'],
 91012013:[91012017,'Separate curl before faint arch','G87 G3a G75','G63','G57 G8 G8 G9'],
 92005040:[92005044,'Separate first curl','G64 G75','G63','G57 G63'],
 73007001:[73007006,'High hook then descending loop','G5 G87 G63','G5 G87 G54'],
 88002020:[88002026,'Two eyes on the shafts','G87 G3b G2 G87 G54','G64 G57 G8 G8 G9'],
 43002011:[43002018,'Free point on the shafts','G1 G87 G3a G2 G87 G54','G64 G57 G8 G8 G9'],
 124006009:[124006013,'Possible double loop first','G64 G57 G63 G87 G54'],
 78015007:[78015010,'Free point uncertain','G87 G3u G57 G63'],
 84004003:[84004006,'Try the short group as a whole','G87 G3b G87 G54'],
 149103001:[149103004,'Ring in the third place','G87 G3a G87 G63'],
 14019001:[14019008,'Two slants then a curl','G75','G2 G57 G8 G8 G63','G4 G57'],
 70018009:[70018015,'Two cups then a pocket','G2 G87','G3u G296 G296 G75','G63'],
 17008001:[17008007,'Possible pocket','G87 G3a G2 G296 G75','G64 G87'],
 201044028:[201044034,'Descending loop following the arch','G2 G87 G3b G57 G54','G2 G87'],
 142027001:[142027006,'Second descending loop','G54 G87 G54','G3a G57 G63'],
 29014007:[29014013,'Two cups if the bar is absent','G75','G296 G296 G87 G54','G64 G57 G8 G8 G9','G4'],
 38003005:[38003009,'Possible descending loop','G2 G87 G54','G64 G57 G8 G8 G9'],
 73008002:[73008006,'Possible descending loop','G2 G87 G54','G64 G57 G8 G8 G9'],
 76009005:[76009009,'Possible descending loop','G64 G57 G8 G8 G9','G2 G87 G54'],
 73013005:[73013009,'High eye and descending loop','G54 G87 G54','G64 G57 G8 G8 G9'],
 97014010:[97014014,'One extra cup','G296 G87 G54','G64 G57 G8 G8 G9'],
 103001032:[103001036,'Arch alone','G2 G87 G54','G64 G57'],
 155024027:[155024031,'Raised bar above the cups','G5 G57 G8 G8 G9','G2 G87 G54'],
 183045001:[183045014,'Two free points','G1 G87 G3a G296 G296 G64 G75','G1 G87 G3a G296 G296 G64 G75'],
 144004001:[144004014,'Two free points','G1 G87 G3a G296 G296 G64 G75','G1 G87 G3a G296 G296 G64 G75'],
 139029001:[139029014,'Left eye then free point','G1 G87 G3b G296 G296 G64 G75','G1 G87 G3a G296 G296 G64 G75'],
 142002026:[142002031,'Free point','G75','G3a G296 G64 G75','G64'],
 142003017:[142003023,'Ring then free point','G75','G87 G3a G296 G64 G75','G64'],
 142018007:[142018014,'Triangle, ring and free point','G75','G1 G87 G3a G296 G64 G75','G64'],
 142015026:[142015031,'Left eye','G75','G3b G296 G64 G75','G1'],
 142008006:[142008012,'Ring then left eye','G75','G87 G3b G296 G64 G75','G1'],
 142013010:[142013017,'Free point','G75','G1 G87 G3a G296 G64 G75','G1'],
 153006020:[153006026,'Free point','G75','G87 G3a G296 G64 G75','G5'],
 153020023:[153020030,'Left eye','G75','G1 G87 G3b G296 G64 G75','G5'],
 154010006:[154010012,'Left eye','G64','G87 G3b G296 G64 G75','G87'],
 185037013:[185037016,'Free point','G87 G3a G57 G63'],
 185037020:[185037023,'Free point','G87 G3a G57 G63'],
 18021008:[18021017,'Try the stem alone','G3a G2 G296 G75','G7a','G2 G75','G6 G57 G63'],
 187016027:[187016038,'Free left point then a left eye','G87 G3a G296 G296 G87 G54','G87 G3b G296 G296 G87 G54'],
 182101001:[182101006,'Possible tail under the first ring','G54 G3a G296 G87 G64 G75'],
 144023001:[144023006,'Left eye then free point','G3b G87 G54 G3a G296 G75'],
 144027019:[144027023,'Same free point near the close','G87 G54 G3a G296 G75'],
 142003001:[142003006,'Free point','G1 G87 G3a G296 G64 G75'],
 142007036:[142007040,'Left eye','G87 G3b G296 G64 G75'],
 201019001:[201019007,'Possible cup and two free slants','G7a G296 G8 G8 G63 G87 G64 G75'],
 144024023:[144024033,'Check both left tips','G1 G87 G3a G296 G296 G75','G87 G3b G296 G296 G75'],
 144029020:[144029030,'Try one free cup in the second group','G1 G87 G3b G296 G64 G75','G87 G3b G296 G75'],
 119045001:[119045006,'Possible raised curl','G1 G87 G3b G296 G64 G75'],
 195025013:[195025023,'Possible third cup before the first pocket','G87 G3b G296 G296 G296 G75','G1 G87 G3a G296 G296 G75'],
 204003029:[204003040,'Try one free cup in the second group','G1 G87 G3 G296 G64 G75','G54 G3a G296 G64 G57 G8 G9a'],
 183039027:[183039031,'Left eye before the star','G87 G3b G296 G296 G75'],
 183040001:[183040006,'Free tip after the star','G1 G87 G3a G296 G296 G75'],
 185012001:[185012012,'Try a ring before the descending loop','G3b G5 G64 G87 G54','G1 G87 G3b G2 G296 G64 G75']
}
function alternateHTML(start,end){
 const entry=alternatives[start]
 if(!entry || entry[0]!==end)return ''
 const [,hint,...groups]=entry
 const lines=groups.map(group=>'<span class="forms">'+esc(group.split(' ').map(shape).join(''))+'</span>')
 return '<div class="alternate"><small>Reader proposal · '+esc(hint)+'</small>'+
  '<div class="proposal">'+lines.join('<span>·</span>')+'</div></div>'
}
function passageHTML([scan,start,end,context,row]){
 const p=pages[scan-1]
 const marks=p.all.filter(m=>m.ink>=start && m.ink<=end && (!row || m.row.idx===row-1))
 const first=marks[0]
 if(!marks.some(m=>m.ink===start) || !marks.some(m=>m.ink===end))return '<p>Passage unavailable · '+start+'–'+end+'</p>'
 const [x,y,r,b]=context||bounds(marks)
 const w=r-x,h=b-y
 const label=esc(folio(p))+' · '+where(first.row)
 const link=siteURL([scan,first.ink,first.part].join('/'))
 const signs=marks.map(m=>'<button class="passageSign" aria-label="'+esc(describe(m))+'">'+
    signHTML(m)+'</button>'+boundaryHTML(m,'trial')).join('')
 return '<section data-scan="'+scan+'" aria-label="'+label+'">'+
   '<a href="'+esc(link)+'">'+label+'<small>Ink '+start+'–'+(Math.floor(start/1000)===Math.floor(end/1000)?String(end).slice(-3):String(end))+'</small></a>'+
   '<div class="passageText"><div class="passageReading"><div class="letters">'+signs+'</div>'+alternateHTML(start,end)+'</div>'+
   '<div class="passageInk" style="aspect-ratio:'+w+'/'+h+';width:'+Math.min(w,(context?118:90)*w/h)+'px">'+
   '<img src="'+plateURL(p)+'" alt="Original ink on '+label+'" style="width:'+100*p.width/w+
   '%;left:'+(-100*x/w)+'%;top:'+(-100*y/h)+'%"></div></div></section>'
}
function showComparison(id){
 const set=comparisons[id],dialog=$('comparisons')
 if(!page)display(pages[set.ranges[0][0]-1])
 $('comparisonSet').value=id
 $('comparisonNote').textContent=set.note
 if(!dialog.open)dialog.showModal()
 $('passages').innerHTML=set.ranges.map(passageHTML).join('')
 dialog.scrollTop=0
}
function comparisonEvents(){
 const select=$('comparisonSet'),dialog=$('comparisons')
 for(const [id,set] of Object.entries(comparisons))select.add(new Option(set.title,id))
 $('comparePassages').onclick=()=>{
  history.pushState({returnTo:location.hash},'','#compare/'+select.value)
  showComparison(select.value)
 }
 select.onchange=()=>{
  history.replaceState(history.state,'','#compare/'+select.value)
  showComparison(select.value)
 }
 $('closeComparison').onclick=()=>dialog.close()
 dialog.onclose=()=>{
  if(dialog.open)return
  $('passages').replaceChildren()
  if(location.hash.startsWith('#compare/')){
   // After Back from a site, the folio underneath can differ from the
   // one on which the comparison was originally opened.
   const prior=history.state?.returnTo
   const here=pinned?[page.scan,pinned.ink,pinned.part].join('/'):page.scan
   history.replaceState(null,'',prior?.split('/')[0]==='#'+page.scan?prior:'#'+here)
  }
 }
 $('passages').onclick=e=>{
  const control=e.target.closest('button,a')
  if(!control||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return
  e.preventDefault()
  const scan=control.closest('section').dataset.scan
  const i=control.dataset.after??control.querySelector('.sign')?.dataset.i
  const m=pages[scan-1].all[i]
  const hash=m?'#'+[scan,m.ink,m.part].join('/'):control.hash
  dialog.close()
  clear();showBoundaries()
  history.pushState(null,'',hash)
  fromURL()
  if(!e.detail)$('boundaryMenu').querySelector('[data-boundary="space"]').focus({preventScroll:true})
 }
}
function fromURL(){
 const id=location.hash.match(/^#compare\/([a-z]+)$/)?.[1]
 if(Object.hasOwn(comparisons,id)){showComparison(id);return}
 if($('comparisons').open)$('comparisons').close()
 const [scan,ink,part=0]=location.hash.slice(1).split('/').map(Number)
 const p=pages[scan-1]
 if(p && ink){
  const m=p.all.find(m=>m.ink===ink && m.part===part)
  if(m){
   if(p!==page)display(p)
   if(unresolved(m)){$('showOpen').checked=true;fit()}
   visitSite(m)
   return
  }
  say('Ink or part unavailable on this page.')
 }
 navigate(pages[scan-1]||pages[25],false)
}
function showPanel(show,scroll=false){
 $('finder').hidden=!show
 $('finder').classList.toggle('drawer',show && innerWidth<=880)
 $('toggle').setAttribute('aria-pressed',String(show))
 document.querySelector('main').classList.toggle('wide',!show)
 if(scroll && show && innerWidth<=880)$('finder').scrollTop=0
}
function snippet(p,i,end){
 const line=p.all[i].row,last=p.all[end-1].row
 const left=groupText(p.all.slice(Math.max(line.start,i-3),i))
 const text=groupText(p.all.slice(i,end))
 const right=groupText(p.all.slice(end,Math.min(last.end,end+3)))
 return esc(left)+'<mark>'+esc(text)+'</mark>'+esc(right)
}
function repeats(){
 const counts=new Map()
 for(const run of page.runs){
  const marks=run.marks
  if(marks.length<2||marks.some(m=>isFlag(m.code)||m.tentative))continue
  const k=$('variants').checked?codes(marks).join(' '):basis(marks)
  if(!counts.has(k))counts.set(k,{run,count:0})
  counts.get(k).count++
 }
 const items=[...counts.values()].filter(x=>x.count>1).sort((a,b)=>b.count-a.count || b.run.marks.length-a.run.marks.length)
 $('resultsTitle').textContent='Repeated indexed groups'
 $('resultCount').textContent=items.length?num(items.length)+' groups':''
 $('pager').hidden=true
 $('selection').hidden=true
 $('results').innerHTML=items.map(({run,count})=>
  '<button data-repeat="'+run.start+'" title="'+codes(run.marks).join(' ')+'"><span class="forms">'+
  esc(groupText(run.marks))+'</span><small>× '+count+'</small></button>').join('')||
  '<p class="meta">No repeated groups of two or more firm signs on this page.</p>'
}
function highlight(){
 const signs=pageArea.querySelectorAll('.sign')
 pageArea.querySelectorAll('.picked').forEach(el=>el.remove())
 for(const el of pageArea.querySelectorAll('.hit,.chosen,.target'))el.classList.remove('hit','chosen','target')
 for(const r of results)if(r.p===page)
  for(let i=r.start;i<r.end;i++)signs[i].classList.add('hit')
 if(focus?.p===page){
  for(let i=focus.start;i<focus.end;i++){
   signs[i].classList.add('chosen')
   const m=page.all[i]
   m.row.strip.insertAdjacentHTML('beforeend','<i class="picked" style="'+boxStyle(m.box,m.row.crop)+'"></i>')
  }
  signs[focus.start]?.closest('.row').classList.add('target')
 }
}
function selectedInfo(){
 const box=$('selection')
 box.hidden=!focus
 if(!focus)return
 const {p,start,end}=focus,first=p.all[start],last=p.all[end-1]
 const marks=p.all.slice(start,end)
 const uncertain=marks.some(m=>isFlag(m.code)||m.tentative)
 const boundary=first.row===last.row?'':'–'+last.row.n
 const joins=marks.filter(m=>m.i!==start && m.run.join && m.run.start===m.i).length
 box.innerHTML='<div class="inspect"><strong>'+esc(folio(p))+' · '+where(first.row)+boundary+'</strong>'+
  '<button id="copySelection" title="Copy selected signs" aria-label="Copy selected signs">'+icon('copy')+'</button></div>'+
  '<p class="meta">Ink '+first.ink+(first.ink===last.ink?'':' … '+last.ink)+(uncertain?' · uncertain':'')+'</p>'+
  (joins?'<p class="meta">Crosses '+joins+(joins===1?' interruption':' interruptions')+'</p>':'')+
  '<a href="'+sourceLink(first)+'" target="_blank" rel="noopener">Locate in original '+icon('out')+'</a>'
 $('copySelection').onclick=()=>copy(marks)
}
function renderResults(){
 $('resultsTitle').textContent='Matches'
 $('resultCount').textContent=num(results.length)+' in '+num(new Set(results.map(r=>r.p.scan)).size)+' scans'
 $('results').innerHTML=results.slice(offset,offset+perPage).map(({p,start,end},i)=>{
  const row=p.all[start].row
  return '<button data-result="'+(offset+i)+'" class="'+(results[offset+i]===focus?'active':'')+'" title="'+esc(folio(p))+' · '+where(row)+'">'+
   '<span class="forms">'+snippet(p,start,end)+'</span><small>'+esc(folio(p))+' · '+(row.kind==='label'?'s':'')+row.n+'</small></button>'
 }).join('')||'<p class="meta">No matches with these settings.</p>'
 $('pager').hidden=results.length<=perPage
 $('range').textContent=num(offset+1)+'–'+num(Math.min(offset+perPage,results.length))+' of '+num(results.length)
 $('earlier').disabled=!offset
 $('later').disabled=offset+perPage>=results.length
 selectedInfo()
}
// Only a recorded division can bound a word at the cut in a circular row.
function wordSpan(m){
 let start=m.i,end=m.i+1
 const a=m.p.all
 while(start>m.row.start && a[start-1].boundary==='none'){
  if(unresolved(a[start-1]))return null
  start--
 }
 while(end<m.row.end && a[end-1].boundary==='none'){
  if(unresolved(a[end-1]))return null
  end++
 }
 if(m.row.kind==='ring' && (start===m.row.start||end===m.row.end) &&
    a[m.row.end-1].boundary==='none')return null
 return {start,end}
}
function search(target=focus){
 if(!query.length){repeats();return}
 const match=$('scope').value
 const strict=$('variants').checked
 $('query').value=query.map(c=>strict?c:base(c)).join(' ')
 const pattern=query.map(c=>isFlag(c)?c:key[base(c)]).join('')
 results=[];focus=null;offset=0
 for(const p of textPages){
  for(let start=p.text.indexOf(pattern);start!==-1;start=p.text.indexOf(pattern,start+1)){
   const end=start+pattern.length
   const first=p.all[start], last=p.all[end-1]
   if(match==='run' && (first.run.start!==start||first.run.end!==end))continue
   if(match==='word'){
    const word=wordSpan(first)
    if(!word || word.start!==start || word.end!==end)continue
   }
   if(first.row!==last.row){
    if(match!=='across' && match!=='indexed')continue
    let valid=true
    for(let i=first.row.idx;i<last.row.idx;i++){
     const a=p.rows[i],b=p.rows[i+1]
     if(a.kind!=='line'||b.kind!=='line'||b.n!==a.n+1 ||
        (match==='across' && (a.detached || b.detached))){valid=false;break}
    }
    if(!valid)continue
   }
   if(strict && !query.every((c,j)=>c===(p.all[start+j].variant||p.all[start+j].code)))continue
   const found={p,start,end}
   if(target && p===target.p && start===target.start && end===target.end){
    focus=found;offset=Math.floor(results.length/perPage)*perPage
   }
   results.push(found)
  }
 }
 $('preview').hidden=false
 $('preview').textContent=query.map(c=>shape(strict?c:base(c))).join('')
 $('reset').hidden=false
 renderResults();highlight()
}
function reveal(hit){
 const el=pageArea.querySelector('[data-i="'+hit.start+'"]')
 if(!el)return
 el.scrollIntoView({block:'center',inline:'center'})
 keepInView(el)
}
function keepInView(el){
 if(innerWidth>880 || !$('finder').classList.contains('drawer'))return
 if(innerWidth>600){
  const right=$('finder').getBoundingClientRect().left
  const over=el.getBoundingClientRect().right-right+16
  if(over>0)$('scroll').scrollLeft+=over
  return
 }
 // Keep the selected sign between the sticky header and the editor sheet.
 const top=document.querySelector('header').getBoundingClientRect().bottom
 const bottom=$('finder').getBoundingClientRect().top
 const rect=el.getBoundingClientRect()
 if(rect.top<top+8 || rect.bottom>bottom-8)window.scrollBy(0,(rect.top+rect.bottom-top-bottom)/2)
}
function jump(hit){
 focus=hit
 if(page!==hit.p)navigate(hit.p,false)
 anchor={start:hit.start,end:hit.end}
 pinned=page.all[hit.start];inspect(pinned)
 edits.select(hit)
 if(innerWidth<=880)$('finder').classList.remove('drawer')
 highlight();renderResults();reveal(hit)
}
function selectRange(start,end,extend=false){
 if(extend && anchor){
  start=Math.min(start,anchor.start)
  end=Math.max(end,anchor.end)
 }else anchor={start,end}
 const first=page.all[start],last=page.all[end-1]
 pinned=first;inspect(first)
 if(first.row!==last.row && $('scope').value!=='indexed')$('scope').value='across'
 else if($('scope').value==='run' && (first.run.start!==start||first.run.end!==end))$('scope').value='line'
 else if($('scope').value==='word'){
  const word=wordSpan(first)
  if(!word || word.start!==start || word.end!==end)$('scope').value='line'
 }
 query=codes(page.all.slice(start,end))
 $('query').setCustomValidity('')
 $('query').value=query.join(' ')
 showPanel(true)
 $('finder').scrollTop=0
 search({p:page,start,end})
 edits.select({p:page,start,end})
 if(!focus && first.row!==last.row){
  const detached=page.rows.slice(first.row.idx,last.row.idx+1).some(r=>r.detached)
  say(detached && $('scope').value==='across'?'Detached inscription. Choose All indexed lines to test this sequence.':
   'Only consecutive straight lines can be searched together.')
 }
 keepInView(first.el)
}
function clear(){
 query=[];focus=null;results=[];offset=0;anchor=null;pinned=null
 edits.select(null)
 $('finder').classList.remove('drawer')
 $('preview').hidden=true;$('reset').hidden=true;$('query').value=''
 $('query').setCustomValidity('')
 repeats();highlight()
}
function submit(e){
 e.preventDefault()
 const input=$('query'),text=input.value.trim()
 if(!text){clear();return}
 const items=text.toUpperCase().split(/[ ,]+/).map(x=>x.replace(/[A-Z]$/,s=>s.toLowerCase()))
 if(items.some(c=>!isFlag(c) && !(Object.hasOwn(key,c) || Object.hasOwn(variants,c)))){
  input.setCustomValidity('Use G-codes such as G87 G3 G2, ? for open readings or ! for errors.')
  input.reportValidity();return
 }
 if(items.some(c=>c in variants))$('variants').checked=true
 query=items;anchor=null;pinned=null;edits.select(null);search(null)
}
function plain(marks){
 if($('spacing').value==='trial' || earlierTrial()){
  return marks.map((m,i)=>(i && marks[i-1].row!==m.row?'\n':'')+m.glyph+boundaryGlyph[visibleBoundary(m)]).join('')
 }
 return marks.map((m,i)=>{
  if(!i)return m.glyph
  if(m.row!==marks[i-1].row)return '\n'+m.glyph
  if(m.run===marks[i-1].run)return m.glyph
  const space=gap(m.run),mode=$('spacing').value
  return (space && mode!=='none' && (mode==='all'||space==='clear')?' ':'')+m.glyph
 }).join('')
}
async function copy(marks){
 const text=plain(marks)
 try{await navigator.clipboard.writeText(text)}
 catch{
  const area=document.createElement('textarea')
  area.value=text;area.style.position='fixed';area.style.top='0';document.body.append(area)
  area.select()
  const ok=document.execCommand('copy');area.remove()
  if(!ok){say('Clipboard unavailable in this browser.');return}
 }
 say('Copied '+num(marks.length)+' signs')
}
function inputEvents(){
 compareEvents()
 comparisonEvents()
 $('prev').onclick=()=>move(-1)
 $('next').onclick=()=>move(1)
 $('folio').onchange=e=>navigate(pages[+e.target.value-1])
 $('showJoins').onchange=$('showOpen').onchange=fit
 for(const btn of document.querySelectorAll('[data-open-step]'))btn.onclick=()=>stepOpen(+btn.dataset.openStep)
 $('spacing').onchange=()=>{
  if($('spacing').value!=='trial' && $('scope').value==='word'){
   $('scope').value='line';search()
  }
  fit()
 }
 $('tryDivisions').onclick=showBoundaries
 $('pageNotes').ontoggle=()=>{if($('pageNotes').open)listEnds()}
 $('endLinks').onclick=e=>{
  const btn=e.target.closest('button')
  if(!btn)return
  visitSite(page.all[+btn.dataset.inkIndex])
 }
 $('hideDivisions').onclick=()=>{$('spacing').value='none';$('spacing').onchange()}
 $('plus').onclick=()=>zoom(4)
 $('minus').onclick=()=>zoom(-4)
 $('fit').onclick=()=>{size=0;fit();$('scroll').scrollLeft=0}
 $('copyPage').onclick=()=>copy(page.all)
 $('toggle').onclick=()=>showPanel(innerWidth<=880?!$('finder').classList.contains('drawer'):$('finder').hidden,true)
 $('closeDrawer').onclick=()=>showPanel(false)
 $('helpButton').onclick=()=>$('guide').showModal()
 $('dismiss').onclick=()=>$('guide').close()
 $('guideRules').onclick=$('ruleHelp').onclick=$('readScores').onclick=e=>{
  $('guide').close()
  $('scoreGuide').open=e.currentTarget.id==='readScores'
  $('rules').showModal()
  $('rules').scrollTop=0
  if($('scoreGuide').open)$('scoreGuide').scrollIntoView({block:'start'})
 }
 $('readNotes').onclick=()=>{
  if(innerWidth<=880)$('finder').classList.remove('drawer')
  if($('divisionKey').hidden)showBoundaries()
  $('pageNotes').open=true
  $('pageNotes').scrollIntoView({block:'start'})
  $('pageNotes').querySelector('summary').focus({preventScroll:true})
 }
 $('closeRules').onclick=()=>$('rules').close()
 for(const link of $('rules').querySelectorAll('[data-site]')){
  link.href=siteURL(link.dataset.site)
  link.onclick=e=>{
   e.preventDefault();$('rules').close();clear();showBoundaries()
   history.pushState(null,'',link.hash)
   fromURL()
  }
 }
 $('example').onclick=e=>{
  e.preventDefault();$('rules').close();clear();showBoundaries();navigate(pages[202])
 }
 $('wordExample').onclick=e=>{
  e.preventDefault();$('rules').close();clear();showBoundaries();navigate(pages[25])
  const row=page.rows[4]
  $('scope').value='word'
  $('variants').checked=false
  selectRange(row.groups.at(-1).start,row.end)
  reveal({start:row.start})
 }
 $('find').onsubmit=submit
 $('query').oninput=e=>{e.target.setCustomValidity('');if(!e.target.value)clear()}
 $('reset').onclick=clear
 $('variants').onchange=()=>search()
 $('scope').onchange=()=>{
  if($('scope').value==='word')showBoundaries()
  search()
 }
 $('results').onclick=e=>{
  const button=e.target.closest('button')
  if(!button)return
  if(button.hasAttribute('data-repeat')){
   const run=page.all[+button.dataset.repeat].run
   $('scope').value='run';selectRange(run.start,run.end)
  }else jump(results[+button.dataset.result])
 }
 $('earlier').onclick=()=>{offset-=perPage;renderResults()}
 $('later').onclick=()=>{offset+=perPage;renderResults()}
 pageArea.onclick=e=>{
  const mark=e.target.closest('[data-after]')
  if(mark){
   visitSite(page.all[+mark.dataset.after])
   if(!e.detail)$('boundaryMenu').querySelector('[data-boundary="space"]').focus({preventScroll:true})
  }else if(e.target.closest('.lineNo')){
   const row=page.rows[+e.target.closest('.row').dataset.row]
   selectRange(row.start,row.end,e.shiftKey)
  }else if(!drag && e.target.closest('.run') && e.detail===0){
   const run=page.all[+e.target.closest('.run').dataset.start].run
   selectRange(run.start,run.end,e.shiftKey)
  }
 }
 pageArea.onkeydown=e=>{
  if(e.target.matches('.run') && (e.key===' '||e.key==='Enter')){
   e.preventDefault()
   const run=page.all[+e.target.dataset.start].run
   selectRange(run.start,run.end,e.shiftKey)
  }
 }
 pageArea.onpointerdown=e=>{
  const el=e.target.closest('.sign')
  if(!el || e.button!==0)return
  drag={start:+el.dataset.i,at:+el.dataset.i,shift:e.shiftKey,signs:pageArea.querySelectorAll('.sign')}
 }
 pageArea.onpointerover=e=>{
  if(!drag || !e.target.matches('.sign'))return
  const at=+e.target.dataset.i
  if(drag.at===at)return
  drag.at=at
  const a=Math.min(drag.start,at),b=Math.max(drag.start,at)
  drag.signs.forEach((s,i)=>s.classList.toggle('drag',i>=a&&i<=b))
 }
 function cancel(){
  if(!drag)return
  drag.signs.forEach(el=>el.classList.remove('drag'));drag=null
 }
 window.addEventListener('pointercancel',cancel)
 window.addEventListener('blur',cancel)
 window.addEventListener('pointerup',e=>{
  if(!drag)return
  const {start,at,shift}=drag
  cancel()
  if(!e.target.closest?.('.sign') && start===at)return
  const r=page.all[start].run
  if(start===at && $('scope').value==='run')selectRange(r.start,r.end,shift)
  else if(start===at && $('scope').value==='word'){
   const word=wordSpan(page.all[start])
   if(word)selectRange(word.start,word.end,shift)
   else{selectRange(start,start+1,shift);say('Word limits open here. Selected one sign.')}
  }
  else selectRange(Math.min(start,at),Math.max(start,at)+1,shift)
 })
 window.addEventListener('keydown',e=>{
  if(document.querySelector('dialog[open]') || e.ctrlKey||e.altKey||e.metaKey||e.target.matches('input,select,textarea'))return
  if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
   e.preventDefault();move(e.key==='ArrowLeft'?-1:1)
  }else if(e.key==='/'){
   e.preventDefault();showPanel(true,true);$('query').focus();$('query').select()
  }else if(e.key==='Escape')clear()
 })
 window.addEventListener('hashchange',fromURL)
 new ResizeObserver(()=>fit()).observe($('scroll'))
}
async function start(){
 // Preserve the local or preview origin when copying a link out of the book.
 for(const a of document.querySelectorAll('a[href]'))a.setAttribute('href',a.href)
 await document.fonts.load('36px "MS 408 Forms"','■₁△')
 prepare();edits.init()
 const params=new URLSearchParams(location.search)
 $('spacing').value=params.has('continuous')?'none':params.has('earlier')?'earlier':'trial'
 inputEvents();fromURL()
}
start().catch(e=>{pageArea.textContent='Cannot open the local reading data. '+e.message;console.error(e)})

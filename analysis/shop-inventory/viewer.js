'use strict'
const get = id => document.getElementById(id)
const labels = {conserve:'Conserve', water:'Water', syrup:'Syrup', oil:'Oil'}
let target = .5
function zoom(inward) {
  get('window').classList.toggle('enlarge', inward)
  get('zoom').textContent = inward ? 'Fit page' : 'Enlarge'
  const box=get('window')
  box.scrollTop=inward ? target*get('photo').height - box.clientHeight/2 : 0
  box.scrollLeft=inward ? (box.scrollWidth-box.clientWidth)/2 : 0
}
function photo(title, path, center, credit) {
  zoom(false)
  target=center
  get('page').textContent=title
  get('photo').alt=title
  get('photo').src=path
  get('original').href=path
  get('credit').textContent=credit
}
function press(b) {
  for(const other of b.parentNode.querySelectorAll('button'))
    other.setAttribute('aria-pressed',String(other===b))
}
function explore() {
  const q=get('query').value.toLowerCase().trim()
  const hits=shop.entries.filter(e=>[e.start,e.description,e.after_leader,e.gloss,e.head_group,e.section]
      .some(x=>x.toLowerCase().includes(q)))
  get('list').replaceChildren()
  get('results').textContent=hits.length+' of 558 entries'
  for(const e of hits) {
    const b=document.createElement('button')
    const ref=document.createElement('b'), row=document.createElement('span')
    ref.textContent=e.start
    const name=document.createElement('span')
    name.className='term'
    name.textContent=e.description
    row.append(e.opening+' ', name)
    const details=document.createElement('small')
    details.textContent=[e.after_leader,e.gloss||labels[e.head_group],e.note].filter(Boolean).join(' · ')
    row.append(details)
    b.append(ref,row)
    b.onclick=()=>{
      press(b)
      const [f,n]=e.start.split('.')
      const last=shop.entries.filter(x=>x.start.startsWith(f+'.')).at(-1)
      photo('Roux · '+e.start,'originals/'+f+'.jpg',(+n-.5)/Number(last.end.split('.')[1]),
        'ADBR 351 E 452 · Archives départementales des Bouches-du-Rhône via DALME. Zoom centres approximately on the selected line.')
    }
    get('list').append(b)
  }
  get('list').scrollTop=0
  if(hits.length) get('list').firstChild.click()
  get('desk').hidden=!hits.length
}
for(const e of shop.bands){
  const b=document.createElement('button')
  b.innerHTML='<b>'+e.folio+' · '+e.vessel+'</b><span>'+e.drawings+
    (+e.drawings===1?' drawing':' drawings')+'</span><span>'+e.positions+' positions</span>'
  b.onclick=()=>{
    press(b)
    const s=e.segments.split('.')[0]
    const [,t,,d]=e.box.split(' ').map(Number)
    const h={175:3765,176:3697,177:3756}[s]
    photo('MS 408 · '+e.folio+' / '+e.vessel,'../parallel/plates/'+s+'.jpg',(t+d)/(2*h),
      'Yale, Beinecke Library · Ordinary colour photograph. Enlarge to inspect the writing beside this vessel.')
    get('note').textContent=({V19:'Nine upper drawings and three below share four lines. Even taking only the upper tier gives nine drawings.',
      V21:'Two forms touch near the base. Counting them together gives six drawings.',
      V22:'One branching plant. Omitting the short first row still leaves 168 positions.',
      V23:'The hole interrupts three rows. The fourth stops short of it.',
      V25:'The last group on the first line could be a caption. It is included here.',
      V26:'The green stem divides the field. The left side alone has 152 positions.',
      V27:'Counting only the upper tier would change eleven drawings to five.',
      V28:'Five drawings above six long rows. The lower half of this page allowed more room.'})[e.vessel]||'Four lines extend under several plants.'
    get('book').href='../reading-book/index.html#'+s+'/'+e.first+'/0'
  }
  get('counts').append(b)
}
function mode(books) {
  get('stock').hidden=books
  get('bands').hidden=!books
  get('desk').hidden=false
  press(get(books?'b':'s'))
  if(books) get('counts').firstChild.click()
  else explore()
}
for(const b of get('options').children)
  b.onclick=()=>{get('query').value=b.dataset.q; explore()}
get('query').oninput=explore
get('s').onclick=()=>mode(false)
get('b').onclick=()=>mode(true)
get('zoom').onclick=get('photo').onclick=()=>zoom(!get('window').classList.contains('enlarge'))
mode(location.hash==='#bands')

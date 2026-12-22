'use strict'
const get = id => document.getElementById(id)
const {scan, width, height, initial, stars} = document.documentElement.dataset
const starts = stars.split(' ').map(Number)
const links = new Map()
const photo = new Image()
const canvas = document.querySelector('canvas')
let current, row
for (const [line,id,text,gap] of runs) {
  if (!row || row.dataset.line !== String(line)) {
    const div = document.createElement('div')
    const star = starts.includes(line)
    div.className = star ? 'line start' : 'line'
    div.innerHTML = '<div class="number">'+String(line).padStart(2,'0')+
      (star ? '<span class="star" aria-label="Margin star">✧</span>' : '')+'</div>'
    row = document.createElement('div')
    row.dataset.line = line
    div.append(row)
    get('lines').append(div)
  }
  const link = document.createElement('a')
  link.className = /[?\[]/.test(text) ? 'run uncertain' : 'run'
  link.href = '#'+id
  setReading(link,text)
  link.title = 'Line '+line+' · Run '+id
  const gapMark = document.createElement('span')
  gapMark.className = 'gap'
  gapMark.textContent = (gap.startsWith('possible') ? '·' : '') + (gap.endsWith('^') ? '^' : '')
  const group = document.createElement('span')
  group.style.whiteSpace = 'nowrap'
  group.append(link,gapMark)
  row.append(group,' ')
  links.set(id,link)
}

function crop([l,t,r,b], outline=[l,t,r,b], shaft=null) {
  if (!photo.naturalWidth) return
  const ctx=canvas.getContext('2d')
  const s=Math.min(3.9, canvas.width/(r-l+110),canvas.height/(b-t+70))
  const x=canvas.width/2-s*(l+r)/2, y=canvas.height/2-s*(t+b)/2
  ctx.drawImage(photo,x,y,s*width,s*height)
  ctx.strokeStyle='#a03611'
  ctx.lineWidth=2
  const [a,c,u,v] = outline
  if (shaft) {
    const [left,top,right]=shaft
    ctx.beginPath()
    ctx.moveTo(x+s*a,y+s*c)
    for (const [px,py] of [[u,c],[u,top],[right,top],[right,v],[left,v],[left,top],[a,top]])
      ctx.lineTo(x+s*px,y+s*py)
    ctx.closePath()
    ctx.stroke()
    return
  }
  ctx.strokeRect(x+s*(a-2),y+s*(c-2),s*(u-a+4),s*(v-c+4))
}

// The brackets and question marks are editorial. Keep them at the scale
// of the surrounding prose while enlarging the short manuscript forms.
function setReading(element,text) {
  element.replaceChildren(...text.split(/([?\[\]]+)/).map((part,i)=>{
    if (i%2===0) return part
    const marker = document.createElement('span')
    marker.className = 'editorial'
    marker.textContent = part
    return marker
  }))
}

function form(text) {
  const span = document.createElement('span')
  span.className = 'form'
  setReading(span,text)
  return span
}

function showParts(word,box) {
  const parts = get('parts')
  parts.replaceChildren()
  parts.hidden = !crossings[word]
  if (parts.hidden) return
  const {ink,whole,tall,bar,shaft,label,part} = crossings[word]
  for (const [name,outline] of [['Run',box],[label,whole],[part,tall],['◆ G2 Bare',bar]]) {
    const button = document.createElement('button')
    if (name==='Run') button.textContent = name
    else button.append(form(name[0]),name.slice(1))
    button.title = 'Ink '+ink+' · '+outline.join(', ')
    button.setAttribute('aria-pressed',String(outline===box))
    button.onclick = ()=>{
      for (const item of parts.children) item.setAttribute('aria-pressed',String(item===button))
      crop(box,outline,outline===tall ? shaft : null)
    }
    parts.append(button)
  }
}

function select() {
  const id = Number(location.hash.slice(1))
  const index = runs.findIndex(r=>r[1]===(links.has(id) ? id : Number(initial)))
  const [line,word,text,gap,box,ink,earlier,status,note] = runs[index]
  current?.removeAttribute('aria-current')
  current = links.get(word)
  current.setAttribute('aria-current','true')
  get('where').textContent = 'Line '+line+' · Run '+word
  setReading(get('reading'),text)
  showParts(word,box)
  get('box').textContent = 'x '+box[0]+'–'+box[2]+'   y '+box[1]+'–'+box[3]+' · Ink '+ink
  get('note').replaceChildren()
  function message(...parts) {
    const p = document.createElement('p')
    p.append(...parts)
    get('note').append(p)
  }
  if (note) message(note)
  if (crossings[word]) {
    const {ink,shaft}=crossings[word]
    const detail=shaft ? 'The right stem turns left above the bar. Only the long shaft crosses it.' :
      'The bar crosses both stems.'
    message('Ink '+ink+' · '+detail+' Select a part to see its outline.')
  }
  if (text!==earlier) message('Earlier reading  ',form(earlier))
  if (status==='held run') message('The extent of this run is uncertain.')
  if (gap.startsWith('possible')) message('The gap to the right is doubtful.')
  if (gap.endsWith('^')) message('A high stroke overhangs the gap.')
  document.querySelector('.caption').scrollTop=0
  for (const [button,offset] of [['prev',-1],['next',1]]) {
    const dest = runs[index+offset]
    get(button).disabled = !dest
    get(button).onclick = ()=>{location.hash=dest[1]}
  }
  crop(box)
  if (location.hash) {
    const rect=current.getBoundingClientRect()
    if (rect.top<get('inspect').getBoundingClientRect().bottom || rect.bottom>innerHeight)
      current.scrollIntoView({block:'center'})
  }
}
window.addEventListener('hashchange',select)
photo.onload=select
photo.onerror=()=>{
  photo.onerror=()=>{get('error').hidden=false}
  photo.src='../../dictionary/10-review/corpus/overview/'+scan+'.jpg'
}
photo.src='../plates/'+scan+'.jpg'
select()

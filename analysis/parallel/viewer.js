'use strict'
const $ = id => document.getElementById(id)
const clamp = (x,l,r) => Math.min(r, Math.max(l,x))
const pad = n => String(n).padStart(3,'0')
const fmt = n => n.toLocaleString('en')
const panes = [$('symbols'), $('original')]
const folioColour = '#124d76'
const cards = new Map()
const receive = (scan,rows) => cards.set(scan,rows)
const nameOf = page => {
  const clean=page.label.replaceAll(' (part)','').replace(' (part of 85-86 foldout)','')
    .replace('85r 86v','85r and 86v')
  return (/^\d/.test(clean) ? 'Folio ' : '')+clean
}
const pieces = page => page.rings?.length ?? page.splits.length+1
const ringNames=['Top left','Top centre','Top right','Middle left','Centre','Middle right','Bottom left','Bottom centre','Bottom right']
function viewLabel(pg,i) {
  if(pg.rings) return nameOf(pg).replace(' (foldout)','')+' · '+(i ? 'Ring '+i+' · '+ringNames[i-1] : 'Full spread')
  return nameOf(pg)+(pg.splits.length ? (i ? ' · '+i+'/'+pieces(pg) : ' · Full') : '')
}
let lastRing=1
let page, panel, scene, focus, pinned, frame, sequence=0, camera, scale=1, zoom=1
let keyFocus=null, keyPin=null
let straight=false
const placement=m=>straight && m.level ? m.level : m
const partNames=['Group 57','Group 36005026','Group 30001014']
const constructions={'Group 4':'■ G3 through ◆ G2 Bare','Crossed return':'△ G7 through ◆ G2 Bare',
  'Group 169008002':'A cap above two spreading legs',
  'Group 114016004':'A rising side arm on a slant',
  'Group 114018001':'A high eye above a long basal sweep',
  'Group 114019003':'A step with a detached dot or dash',
  'Group 114016001':'A hood, central eye and small right loop',
  'Group 114018003':'A low bar with a curl beside a peak',
  'Group 124012045':'An angular frame open on the left',
  'Group 114044001':'A hood and a second upright with two loops',
  'Group 165001001':'A high return spanning two separate low bars',
  'Group 178016027':'A long right loop over two filled turns',
  'Group 114017005':'Two slopes meeting high with no cap or inward curl'}
const names={'Bare':'Bare','Marked':'Marked','Crossed return':'Crossed return',
             'Group 36005026':'Slant','Group 30001014':'Return','Group 114017005':'Uncapped peak'}
function groupName(label,code=book.codes[label]) {
  if(['Group 3','Group 7'].includes(book.variants[code]?.group)) return code+' · '+book.variants[code].description
  if(code==='G63a') return code+' · Long upright foot'
  return code ? code+(names[label]?' · '+names[label]:'') : label
}
function matchesMark(m,filter) {
  if(m.separate) return filter==='separate'
  if(typeof filter==='number') return m.slants===filter
  if(book.variants[filter]) return m.variant===filter
  if(book.codes[filter]) return m.group===filter
  return m.token===filter
}
const forms=['?','⚀','⚁','⚂']
function slants(n) { return n+' slant'+(n===1?'':'s') }
function displayKey() { return {...book.key,...page?.extraKey} }
function mode() { return $('reading13').value }

// Keep the enclosing ink and word numbers intact. All display boxes below
// come from the reader's guides, including on turned and circular lines.
function expand13(mark) {
  // The angular foot with a high hook stays distinct in every mode.
  // Two short slants do not supply a Group 13 arch or bowl.
  const raised=page?.raisedReturn?.[mark.id]
  if(raised) return raised.map(([l,t,r,b],i)=>{
    const component=i===2 ? 'Group 63' : 'Group 36005026'
    return {...mark,part:i+1,component,token:book.key[component],l,t,r,b,x:(l+r)/2,y:(t+b)/2,
            reading:i===2 ? 'High hook' : 'Slant '+(i+1)+' of 2'}
  })
  const boxes=group13[mark.id] || page?.local13?.[mark.id]
  if(!boxes) return [mark]
  const n=boxes.length-2
  if(mode()==='forms') {
    return [{...mark,slants:n,token:forms[n],role:slants(n)}]
  }
  const middle=boxes.slice(1,-1)
  const together=mode()==='joined' && n>1
  if(together) {
    const union=[0,1,2,3].map(i=>(i<2?Math.min:Math.max)(...middle.map(box=>box[i])))
    middle.splice(0,n,union)
  }
  const parts=[boxes[0],...middle,boxes.at(-1)]
  return parts.map(([l,t,r,b],i)=>{
    const kind=i===0 ? 0 : i===parts.length-1 ? 2 : 1
    const name=partNames[kind]
    const role=['Arch',together ? slants(n) : n>1 ? 'Slant '+i+' of '+n : 'Slant','Return'][kind]
    const tip=kind===2 ? page?.returnTips?.[mark.id] : undefined
    return {...mark,part:i+1,slants:n,role,component:name,token:book.key[name],variant:tip?.[0],contact:tip?.[1],
            tentative:kind===1 && mark.tentative,
            l,t,r,b,x:(l+r)/2,y:(t+b)/2}
  })
}

// A file opened directly from disk can load a local script even where fetch is disabled.
async function rowsFor(scan) {
  if(!cards.has(scan)) {
    await new Promise((ok,fail)=>{
      const s=document.createElement('script')
      s.onload=()=>{s.remove(); ok()}
      s.onerror=()=>{s.remove(); fail(new Error('Cannot open '+s.src))}
      s.src='data/'+pad(scan)+'.js'
      document.head.append(s)
    })
  }
  return cards.get(scan)
}

async function photoFor(scan) {
  const img = new Image()
  await new Promise((ok,fail)=>{
    img.onload=ok
    img.onerror=()=>{
      img.onerror=()=>fail(new Error('Photograph unavailable'))
      img.src='../dictionary/10-review/corpus/overview/'+pad(scan)+'.jpg'
    }
    img.src='plates/'+pad(scan)+'.jpg'
  })
  return img
}

function positions(rows) {
  // Shared records are duplicates. Joined records cover different parts of
  // one outline or a revised division. Retain every original ink number.
  const joined = new Set((page.joined || []).map(([id])=>id))
  const primary = new Map()
  const aliases = new Set()
  for(const [id,other] of [...(page.shared || []), ...(page.joined || [])]) {
    if(!primary.has(id)) primary.set(id,[])
    primary.get(id).push(other)
    aliases.add(other)
  }
  const marks = rows.filter(r=>!aliases.has(r[0])).map(([id,word,group,token,angle,l,t,r,b,feature])=>({
    id, word, group, token, aliases:primary.get(id), angle:angle*Math.PI/180, l,t,r,b,feature,
    x:(l+r)/2, y:(t+b)/2, size:28
  })).flatMap(m=>{
    const details=page.details?.[m.id]
    const feet=joined.has(m.id) ? m.aliases.map(id=>rows.find(r=>r[0]===id)) : []
    const originalGroup=[m.group,...feet.map(foot=>groupName(foot[2]))].join(' / ')
    if(details) return details.map(([group,tentative,l,t,r,b],i)=>({
      ...m,originalGroup,
      part:details.length>1 ? i+1 : undefined,group,token:book.key[group],tentative,
      variant:page.partVariants?.[m.id]?.[i] || undefined,
      l,t,r,b,x:(l+r)/2,y:(t+b)/2
    }))
    const local=page.local13?.[m.id] ? 'Group 13' : page.localGroups?.[m.id]
    if(local) {
      m.originalGroup=originalGroup
      for(const foot of feet) {
        m.l=Math.min(m.l,foot[5])
        m.t=Math.min(m.t,foot[6])
        m.r=Math.max(m.r,foot[7])
        m.b=Math.max(m.b,foot[8])
        m.x=(m.l+m.r)/2
        m.y=(m.t+m.b)/2
      }
      m.group=local
      if(local!=='Group 13') m.token=book.key[local] || page.extraKey[local]
      m.variant=page.inkVariants?.[m.id]
      m.tentative=page.tentative?.includes(m.id)
    }
    return expand13(m)
  })
  const words = new Map()
  for (const m of marks) {
    if(m.group==='Group 3' && page.g3?.[m.id]) {
      m.variant=page.g3[m.id]
      m.formToken=book.variants[m.variant].symbol
    }
    if(m.group==='Group 7' && page.g7?.[m.id]) {
      m.variant=page.g7[m.id]
      m.formToken=book.variants[m.variant].symbol
      m.armOpen=!['G7a','G7b'].includes(m.variant)
    }
    m.separate=page.separate?.[m.id]
    if(m.separate) {
      m.unmasked=true
      m.token=''
      continue
    }
    // Occurrence-specific, since the same shapes occur in gathering marks.
    const digit=page.folio?.ids.indexOf(m.id) ?? -1
    if(digit>=0) {
      m.folio=page.folio.value
      m.token=m.folio[digit]
      m.faint=page.folio.faint.includes(m.id)
    }
    if(m.feature || Math.max(m.r-m.l,m.b-m.t)>215) {
      // Preserve very large strokes and ornaments under the annotation.
      m.unmasked=true
      m.y=m.t+Math.min(18,(m.b-m.t)/2)
      continue
    }
    if(!words.has(m.word)) words.set(m.word,[])
    words.get(m.word).push(m)
  }
  // Bring connected highs and tails back towards the body of their word.
  // Never move the centre outside the individual hand-drawn bounds.
  for(const word of words.values()) {
    if(word.length<2) continue
    const a=word[0].angle, dx=Math.cos(a), dy=Math.sin(a)
    const v=word.map(m=>dx*m.y-dy*m.x)
    word.forEach((m,i)=>{
      const around=v.slice(Math.max(0,i-3),i+4).sort((a,b)=>a-b)
      const mid=(around[Math.floor(around.length/2)]+around[Math.floor((around.length-1)/2)])/2
      const dv=clamp(mid-v[i],-35,35)
      m.x+=clamp(-dy*dv,-.32*(m.r-m.l),.32*(m.r-m.l))
      m.y+=clamp(dx*dv,-.32*(m.b-m.t),.32*(m.b-m.t))
      // The final curve can reach back over the last slant. Anchor its
      // symbol towards the far foot, inside the original return guide.
      if(m.component===partNames[2] && i>0) {
        const prev=word[i-1]
        const move=Math.max(0,23-(m.x-prev.x)*dx-(m.y-prev.y)*dy)
        m.x=clamp(m.x+dx*move,m.l+.15*(m.r-m.l),m.r-.15*(m.r-m.l))
        m.y=clamp(m.y+dy*move,m.t+.15*(m.b-m.t),m.b-.15*(m.b-m.t))
      }
    })
  }
  // Keep the tightest neighbours legible within their recorded rectangles.
  // Adjust only along the local writing direction, never reorder the records.
  for(const m of marks) {
    const point=page.anchors?.[m.id]
    if(point) { m.x=point[0]; m.y=point[1] }
    m.startX=m.x
    m.startY=m.y
  }
  function shift(m, step) {
    if(m.unmasked || page.anchors?.[m.id]) return
    const px=Math.min(9,(m.r-m.l)*.34)
    const py=Math.min(9,(m.b-m.t)*.34)
    m.x=clamp(m.x+step*Math.cos(m.angle),Math.max(m.l+1,m.startX-px),Math.min(m.r-1,m.startX+px))
    m.y=clamp(m.y+step*Math.sin(m.angle),Math.max(m.t+1,m.startY-py),Math.min(m.b-1,m.startY+py))
  }
  for(const word of words.values()) {
    for(let i=0;i<3;i++) {
      for(let j=1;j<word.length;j++) {
        const a=word[j-1], b=word[j]
        const d=Math.hypot(a.x-b.x,a.y-b.y)
        if(d>=23 || (b.x-a.x)*Math.cos(a.angle)+(b.y-a.y)*Math.sin(a.angle)<0) continue
        const delta=(23-d)/2
        shift(a,-delta)
        shift(b,delta)
      }
    }
  }
  const sorted=[...marks].sort((a,b)=>a.x-b.x)
  sorted.forEach((m,i)=>{
    for(let j=i+1;j<sorted.length && sorted[j].x<m.x+34;j++) {
      const n=sorted[j], d=Math.hypot(m.x-n.x,m.y-n.y)
      if(d<34) {
        const size=Math.max(7,d*.80)
        m.size=Math.min(m.size,size)
        n.size=Math.min(n.size,size)
      }
    }
  })
  // Give the digits a shared baseline and size within the overlapping
  // vertical range. In particular a short zero should not look like a dot.
  const digits=marks.filter(m=>m.folio)
  if(digits.length) {
    const top=Math.max(...digits.map(m=>m.t)), bottom=Math.min(...digits.map(m=>m.b))
    const size=Math.min(62,...digits.slice(1).map((m,i)=>1.25*(m.x-digits[i].x)))
    for(const m of digits) {
      m.y=(top+bottom)/2
      m.size=size
    }
  }
  return marks
}

function raster(w,h) {
  const c=document.createElement('canvas')
  c.width=w
  c.height=h
  return c.getContext('2d')
}

// A repeatable, faint grain breaks up flat patches at high zoom. It never
// samples strokes or alters the scan or its index.
function grain() {
  const tile=raster(173,151)
  const pixels=tile.createImageData(173,151)
  let seed=5011
  for(let i=0;i<pixels.data.length;i+=4) {
    seed=(Math.imul(seed,1664525)+1013904223)>>>0
    const light=seed>>>31 ? 255 : 0
    pixels.data[i]=pixels.data[i+1]=pixels.data[i+2]=light
    pixels.data[i+3]=((seed>>>16)&63)*(light ? .9 : .27)
  }
  tile.putImageData(pixels,0,0)
  return tile.canvas
}
const fibre=grain()

// Construct the mask once. Its only inputs are recorded rectangles.
// The small, softly enlarged photograph supplies a local parchment tint.
function background(img, marks, w, h, crop) {
  if(!marks.length) return null
  const paper=raster(Math.ceil(w/85),Math.ceil(h/85))
  paper.imageSmoothingQuality='high'
  paper.drawImage(img,0,0,paper.canvas.width,paper.canvas.height)
  const [l,t,r,b]=crop || [0,0,w,h]
  const cover=raster(Math.ceil((r-l)/2),Math.ceil((b-t)/2))
  const sx=crop ? cover.canvas.width/(r-l) : .5, sy=crop ? cover.canvas.height/(b-t) : .5
  cover.scale(sx,sy)
  cover.translate(-l,-t)
  cover.beginPath()
  for (const m of marks) {
    if(m.unmasked) continue
    cover.roundRect(m.l-8,m.t-8,m.r-m.l+16,m.b-m.t+16,13)
  }
  cover.fill()
  const layer=raster(cover.canvas.width,cover.canvas.height)
  layer.filter='blur(3.9px)'
  layer.drawImage(cover.canvas,0,0)
  layer.filter='none'
  layer.globalCompositeOperation='source-in'
  layer.drawImage(paper.canvas,-l*sx,-t*sy,crop ? w*sx : layer.canvas.width,crop ? h*sy : layer.canvas.height)
  layer.globalCompositeOperation='source-atop'
  layer.fillStyle='rgba(251,238,211,.185)'
  layer.fillRect(0,0,layer.canvas.width,layer.canvas.height)
  layer.fillStyle=layer.createPattern(fibre,'repeat')
  layer.fillRect(0,0,layer.canvas.width,layer.canvas.height)
  return layer.canvas
}

function compose(img, rows) {
  const {width:w, height:h, polygon, splits}=page
  const xs=polygon.map(p=>p[0]), ys=polygon.map(p=>p[1])
  const edges=[Math.min(...xs), ...splits, Math.max(...xs)]
  const ring=page.rings?.[panel-1]
  const [from,top,to,bottom]=ring || [panel ? edges[panel-1] : edges[0], Math.min(...ys),
                                      panel ? edges[panel] : edges.at(-1), Math.max(...ys)]
  const marks=positions(!panel ? rows : rows.filter(row=>{
    const x=(row[5]+row[7])/2, y=(row[6]+row[8])/2
    // At the lower right, the diagonal note belongs to ring 9. The shared
    // corner stays visible as photographic context in the centre view.
    if(ring) return page.rings.findLastIndex(([l,t,r,b])=>x>=l && x<r && y>=t && y<b)===panel-1
    return x>=from && x<to
  }))
  // Extend an internal seam just enough to include the last indexed stroke.
  const l=ring ? from : Math.max(edges[0],Math.min(from,...marks.map(m=>m.l-3)))
  const r=ring ? to : Math.min(edges.at(-1),Math.max(to,...marks.map(m=>m.r+3)))
  const t=top, b=bottom
  const clip=new Path2D()
  polygon.forEach(([x,y],i)=>i ? clip.lineTo(x,y) : clip.moveTo(x,y))
  clip.closePath()
  const mask=background(img, marks, w, h, ring)
  const tally={}
  for(const m of marks) if(!m.separate) tally[m.token]=(tally[m.token]||0)+1
  const digits=marks.filter(m=>m.folio).length
  const separate=marks.filter(m=>m.separate).length
  const lines=straightRows(page.scan,marks)
  sizeForms(marks)
  return {img,marks,l,t,r,b,clip,mask,tally,rows,digits,separate,lines}
}

function fit() {
  if(!scene) return
  if($('blocks').value) {
    $('blocks').value=''
    if(location.hash.includes('/block/')) history.replaceState(null,'','#'+page.scan)
  }
  zoom=1
  camera={x:(scene.l+scene.r)/2,y:(scene.t+scene.b)/2}
  render()
}

function getSize() {
  const w=Math.min(...panes.map(p=>p.clientWidth)), h=panes[0].clientHeight
  const m=w<360 ? 7 : 18
  const base=Math.min((w-2*m)/(scene.r-scene.l),(h-m-5)/(scene.b-scene.t))
  return {w,h,base,cy:(h-m+5)/2}
}

// The shared font also supplies the G3 tip ligatures and whole G13 forms.
// Do not paint the page with system fallback glyphs while it loads.
const formsFont='100px "MS 408 Forms"'
async function loadForms() {
  const faces=await document.fonts.load(formsFont,'■')
  if(!faces.length) throw new Error('MS 408 Forms is unavailable')
}

function useForms(c) {
  c.font=formsFont
  // Chrome's default canvas setting can leave G3 subscripts unshaped.
  c.textRendering='geometricPrecision'
  c.textAlign='left'
  c.textBaseline='alphabetic'
}

// A shared em size keeps the cups, tall stems and crossings at the same
// pen weight. Only shrink a form where its source box or neighbours require
// it. In particular a high shaft can use the space above the writing line.
const formMetrics=new Map()
function sizeForms(marks) {
  const c=document.createElement('canvas').getContext('2d')
  useForms(c)
  for(const m of marks) {
    if(m.separate || m.folio) continue
    // At a reviewed anchor centre the ink shape alone. An editorial suffix
    // must not push the shaft over the preceding oval (f88r, 161115001).
    const suffix=page.anchors?.[m.id] && /[~?×]$/.test(m.formToken||'') ? m.formToken.at(-1) : ''
    const text=suffix ? m.formToken.slice(0,-1) : m.formToken || m.token
    if(!formMetrics.has(text)) formMetrics.set(text,c.measureText(text))
    const {actualBoundingBoxAscent:a,actualBoundingBoxDescent:d,
           actualBoundingBoxLeft:l,actualBoundingBoxRight:r}=formMetrics.get(text)
    for(const pos of m.level ? [m,m.level] : [m]) {
      // Axis-aligned boxes do not give reliable shaft clearance on turned
      // lines. Keep their circular allowance, also used for unmasked marks.
      const expand=!m.angle && !m.unmasked && text!=='?'
      const width=expand ? Math.max(pos.size*1.08,1.64*Math.min(m.x-m.l,m.r-m.x)) : pos.size*1.08
      const top=expand ? Math.max(pos.size*.61,.84*(m.y-m.t)) : pos.size*.61
      const bottom=expand ? Math.max(pos.size*.61,.84*(m.b-m.y)) : pos.size*.61
      const k=Math.min(.75,width/(l+r),(top+bottom)/(a+d))
      const baseline=clamp(8,a*k-top,bottom-d*k)
      const w=(l+r)*k, h=(a+d)*k
      pos.form={text,suffix,k,dx:(l-r)/2,dy:(a-d)/2,x:pos.x,y:pos.y+baseline+(d-a)*k/2,
                width:Math.max(pos.size,w),height:Math.max(pos.size,h)}
    }
  }
}

function render() {
  if(!scene) return
  const {w,h,base,cy}=getSize()
  if(camera.block) {
    const area=camera.block
    zoom=clamp(Math.min((w-16)/area.width,(h-20)/area.height)/base,1,25)
    camera.x=area.x
    camera.y=area.y
  }
  const s=scale=base*zoom
  const {l,t,r,b,marks,img,mask,clip}=scene
  const dx=Math.min((r-l)/2,w*.45/s), dy=Math.min((b-t)/2,cy*.93/s)
  camera.x=clamp(camera.x,l+dx,r-dx)
  camera.y=clamp(camera.y,t+dy,b-dy)
  const ox=w/2-camera.x*s, oy=cy-camera.y*s
  camera.ox=ox
  camera.oy=oy
  const dpr=window.devicePixelRatio || 1
  const filter=keyFocus ?? keyPin
  panes.forEach((pane,i)=>{
    const canvas=pane.firstElementChild
    const ratio=i ? dpr : Math.max(dpr, zoom<2 ? 2 : 1)
    const cw=Math.round(pane.clientWidth*ratio), ch=Math.round(h*ratio)
    if(canvas.width!==cw || canvas.height!==ch) { canvas.width=cw; canvas.height=ch }
    const c=canvas.getContext('2d')
    c.resetTransform()
    c.clearRect(0,0,cw,ch)
    c.save()
    c.setTransform(s*ratio,0,0,s*ratio,ox*ratio,oy*ratio)
    if(zoom===1) {
      c.shadowColor='#4432154d'
      c.shadowOffsetY=3*ratio
      c.shadowBlur=10*ratio
      c.fillStyle='#ded1ba'
      if(!panel) c.fill(clip)
      c.shadowColor='transparent'
    }
    c.clip(clip)
    c.beginPath()
    c.rect(l,t,r-l,b-t)
    c.clip()
    c.imageSmoothingQuality=zoom===1 ? 'high' : 'medium'
    c.drawImage(img,0,0,page.width,page.height)
    if(!i && mask) {
      if(panel && page.rings) c.drawImage(mask,l,t,r-l,b-t)
      else c.drawImage(mask,0,0,page.width,page.height)
      if(straight) drawLineGuides(c,scene.lines,Number($('blocks').value))
    }
    if(filter!==null) {
      c.fillStyle='#ffbc40a8'
      c.strokeStyle='#a23911'
      c.lineWidth=Math.max(1,1.3/s)
      for(const m of marks) {
        if(!matchesMark(m,filter)) continue
        const p=Math.max(3,2/s)
        c.beginPath()
        if(i || m.separate) c.roundRect(m.l-p,m.t-p,m.r-m.l+2*p,m.b-m.t+2*p,5)
        else {
          const pos=placement(m)
          if(pos.form) {
            const {x,y,width,height}=pos.form
            c.roundRect(x-width/2-p,y-height/2-p,width+2*p,height+2*p,5)
          } else c.arc(pos.x,pos.y,pos.size*.64+p,0,Math.PI*2)
        }
        c.fill()
        c.stroke()
      }
    }
    if(!i && mask) {
      useForms(c)
      for(const m of marks) {
        if(m.separate) continue
        const pos=placement(m), {x,y}=pos.form || pos
        const {size,form}=pos, {token}=m
        const tx=x*s+ox,ty=y*s+oy
        if(tx < -50*s || tx>w+50*s || ty < -50*s || ty>h+50*s) continue
        c.save()
        c.translate(x,y)
        c.rotate(m.angle)
        if(m.unmasked) {
          c.fillStyle='#fff0d6ed'
          c.beginPath()
          c.arc(0,0,size*.68,0,Math.PI*2)
          c.fill()
        }
        c.fillStyle=token==='?' || m.tentative || m.armOpen ? '#9a3914' : '#1c2822'
        if(m.folio) {
          c.scale(size/100,size/100)
          c.fillStyle=c.strokeStyle=folioColour
          c.textAlign='center'
          c.textBaseline='middle'
          c.font='bold 124px sans-serif'
          c.fillText(token,0,4)
          if(m.faint) {
            c.lineWidth=7
            c.setLineDash([9,7])
            c.beginPath()
            c.moveTo(-30,56)
            c.lineTo(30,56)
            c.stroke()
          }
        } else {
          c.scale(form.k,form.k)
          c.fillText(form.text,form.dx,form.dy)
          if(form.suffix){
            c.font='600 25px sans-serif'
            c.fillText(form.suffix,form.width/(2*form.k),-form.height/(4*form.k))
          }
        }
        c.restore()
      }
    }
    c.restore()
  })
  $('amount').textContent=Math.round(zoom*100)+'%'
  $('out').disabled=zoom<=1
  $('in').disabled=zoom>=25
  if(focus) showPair(focus)
}

// Both hit tests return the same object. Prefer a point inside a recorded box
// on the photograph, with distance to the centre resolving shared pixels.
function hit(x,y,original) {
  let best=null, score=Infinity
  const tolerance=clamp(4/scale,3,28)
  for(const m of scene.marks) {
    let v
    if(original || m.separate) {
      const dx=Math.max(m.l-x,0,x-m.r), dy=Math.max(m.t-y,0,y-m.b)
      if(dx>tolerance || dy>tolerance) continue
      v=Math.hypot(x-(m.l+m.r)/2, y-(m.t+m.b)/2)
      if(dx || dy) v=5000+Math.hypot(dx,dy)+v*.01
    } else {
      const pos=placement(m)
      v=Math.hypot(x-pos.x,y-pos.y)
      if(v>pos.size*.68+tolerance) {
        const f=pos.form
        if(!f || Math.abs(f.x-x)>f.width/2+tolerance || Math.abs(f.y-y)>f.height/2+tolerance) continue
        v=Math.hypot(f.x-x,f.y-y)
      }
    }
    if(v<score) { score=v; best=m }
  }
  return best
}

let copyTimer
function resetCopyStatus() {
  clearTimeout(copyTimer)
  $('copyStatus').textContent=''
}

async function copyInk(button) {
  const number=button.firstElementChild
  const digits=number.textContent
  let copied=false
  try {
    await navigator.clipboard.writeText(digits)
    copied=true
  } catch {
    // Some browsers restrict Clipboard access on file:// pages.
    if(!button.isConnected || $('peek').hidden) return
    const selection=window.getSelection()
    selection.selectAllChildren(number)
    try { copied=document.execCommand('copy') } catch { /* Leave the digits selected. */ }
    if(copied) selection.removeAllRanges()
  }
  if(!button.isConnected || $('peek').hidden) return
  resetCopyStatus()
  $('copyStatus').textContent=copied ? 'Copied '+digits : 'Select Copy to finish'
  copyTimer=setTimeout(resetCopyStatus,copied ? 1800 : 5000)
}

function showInk(m) {
  const ink=$('ink')
  resetCopyStatus()
  ink.replaceChildren('Ink ')
  for(const id of [m.id,...(m.aliases || [])]) {
    if(id!==m.id) ink.append(' / ')
    const button=$('inkButton').content.firstElementChild.cloneNode(true)
    button.firstElementChild.textContent=id
    button.title='Copy ink number '+id
    button.setAttribute('aria-label',button.title)
    button.onclick=()=>copyInk(button)
    ink.append(button)
  }
  const original=m.originalGroup ? m.originalGroup+' in index' : m.folio || m.reading ? groupName(m.group) : ''
  if(original) ink.append(' · '+original)
}

function clearPair() {
  if(!focus && !pinned) return
  focus=null
  syncKey()
  pinned=false
  $('peek').hidden=true
  panes.forEach(p=>p.lastElementChild.hidden=true)
  $('hint').textContent='Hover either page to compare'
}

// A rigid turn of the surrounding ink. Keep the small detail and both main
// panes in the photograph's orientation. The index angle is an estimate.
function showRingLine(m,flipped=false) {
  $('halfTurn').setAttribute('aria-pressed',String(flipped))
  const adjusted=page.stripAngles?.[m.word]
  const baseline=adjusted==null ? m.angle : adjusted*Math.PI/180
  const angle=baseline-(flipped?Math.PI:0)
  const strip=$('ringLine')
  const canvas=strip.querySelector('canvas')
  const c=canvas.getContext('2d')
  const x=canvas.width/2, y=canvas.height/2
  const extent=Math.abs(Math.sin(angle))*(m.r-m.l)+Math.abs(Math.cos(angle))*(m.b-m.t)
  const s=Math.min(3.2,(canvas.height-32)/extent)
  c.clearRect(0,0,canvas.width,canvas.height)
  c.save()
  c.translate(x,y)
  c.rotate(-angle)
  c.scale(s,s)
  c.translate(-(m.l+m.r)/2,-(m.t+m.b)/2)
  c.clip(scene.clip)
  c.drawImage(scene.img,0,0,page.width,page.height)
  c.restore()
  for(const [edge,d] of [[0,1],[canvas.height,-1]]) {
    c.beginPath()
    c.moveTo(x-11,edge)
    c.lineTo(x+11,edge)
    c.lineTo(x,edge+15*d)
    c.closePath()
    c.fillStyle='#b23e18'
    c.fill()
    c.strokeStyle='#fcfbf6'
    c.lineWidth=2
    c.stroke()
  }
  const turn=(540-Math.round(angle*180/Math.PI))%360-180
  $('ringAngle').textContent=turn ? 'Rotated '+Math.abs(turn)+'° '+(turn>0?'clockwise':'anticlockwise') : 'Original angle'
}

$('halfTurn').onclick=()=>{
  if(pinned && focus && page.rings) showRingLine(focus,$('halfTurn').getAttribute('aria-pressed')!=='true')
}

// These captions describe the central pictures and their later month notes.
// The keys are scan and segment numbers. No main-script sign is renamed.
const zodiacCentres={
  127032:['70v2','Pisces','March'], 128024:['70v1','Aries','April'],
  129027:['71r','Aries','April'], 130037:['71v','Taurus','May'],
  130078:['72r1','Taurus','May'], 130142:['72r2','Gemini','June'],
  130232:['72r3','Cancer','July'], 131082:['72v3','Leo','August'],
  131156:['72v2','Virgo','September'], 132032:['72v1','Libra','October'],
  133025:['73r','Scorpio','November'], 134025:['73v','Sagittarius','December']
}

// Compare the strokes without replacing either the registered signs or their boundaries.
const cupReadings={
  195036018:'Three low turns follow. The first two share a bar.',
  195037018:'Three low cups follow. The final two upper tips almost merge.',
  195037019:'',
  195037020:'',
  195038014:'Four low turns follow. The middle two share a bar.',
  195038015:'',
  195038016:'Fourth turn after the two shafts, beyond the joined pair.',
  86010041:'',
  175005037:'',
  198027041:''
}
const cupPairs={86010041:20,175005037:9,198027041:32}

function showPair(m) {
  if(!m) return clearPair()
  const changed=focus!==m
  focus=m
  const {l,t,r,b,token}=m, pos=placement(m)
  const {x,y,width=pos.size,height=pos.size}=pos.form || pos
  const ox=camera.ox, oy=camera.oy
  const a=(l+r)/2, h=(t+b)/2
  const peek=$('peek')
  const container=panes[0].getBoundingClientRect()
  const u=x*scale+ox, v=y*scale+oy
  const outside=(x,y)=>x<0 || y<0 || x>container.width || y>container.height
  const hidden=[outside(u,v),outside(a*scale+ox,h*scale+oy)]
  const offscreen=hidden.every(Boolean)
  panes.forEach((p,i)=>{
    const el=p.lastElementChild
    el.hidden=hidden[i]
    el.style.left=((i?a:x)*scale+ox)+'px'
    el.style.top=((i?h:y)*scale+oy)+'px'
    const box=i || m.separate
    el.style.width=Math.max(16,(box?r-l:width)*scale+7)+'px'
    el.style.height=Math.max(16,(box?b-t:height)*scale+7)+'px'
  })
  peek.hidden=offscreen
  peek.classList.toggle('pinned',pinned)
  const withLine=!!(pinned && page.rings)
  if(withLine && (changed || $('ringLine').hidden)) showRingLine(m)
  $('ringLine').hidden=!withLine
  peek.classList.toggle('with-line',withLine)
  $('hint').textContent=pinned ? 'Click the ink number to copy' : 'Click a mark to pin its number'
  if(changed) {
    syncKey()
    const [condition,reason]=page.openReview?.[m.id] || []
    const note=condition || page.inkNotes?.[m.id]
    $('group').textContent=m.separate ? m.separate[0] :
      m.folio ? 'Folio '+m.folio+(m.faint?' · Faint':'') :
      m.reading ? book.codes[m.component]+' · '+m.reading :
      m.role ? 'G13 · '+(m.component?(m.variant || book.codes[m.component])+' ':'')+m.role+(m.tentative?' · Tentative':'') :
      note && token==='?' ? note : groupName(m.group,m.variant)+(m.tentative?' · Tentative':'')
    const detail=m.contact ? book.variants[m.variant].description+' · '+m.contact : constructions[m.group]
    $('construction').textContent=m.separate ? [m.separate[1],condition,reason].filter(Boolean).join(' · ') :
      [detail, reason, note && token!=='?' ? note : ''].filter(Boolean).join(' · ')
    if(Object.hasOwn(cupReadings,m.id)) {
      const guide=document.createElement('a')
      guide.href='../alternation/index.html#'+(cupPairs[m.id]?'pair/'+cupPairs[m.id]:'turns')
      guide.textContent='Compare ink'
      guide.className='cup-guide'
      $('construction').append(' ',cupReadings[m.id],' ',guide)
    }
    const centre=m.separate?.[0]==='Month label' && zodiacCentres[Math.floor(m.id/1000)]
    if(centre) {
      const [folio,sign,month]=centre
      $('group').textContent=sign+' picture · Later month label · '+month
      const guide=document.createElement('a')
      guide.href='../grounding/centres/index.html#f'+folio
      guide.textContent='Compare all zodiac signs'
      guide.className='zodiac-guide'
      $('construction').append(' ',guide)
    }
    if([13003402,13003501,13007702,13007703,12500405,12500406,4800207,4800208].includes(Number(m.word))) {
      const comparison=document.createElement('a')
      comparison.href='../grounding/bull-test/index.html'
      comparison.textContent='Compare the two bulls, f69r and f24v'
      comparison.className='zodiac-guide'
      $('construction').append(' ',comparison)
    }
    if([12800503,12800504,13404401,13404501,13400904,12702303,13015402].includes(Number(m.word))) {
      const actions=document.createElement('a')
      actions.href='../grounding/lunar-actions/index.html'+([12702303,13015402].includes(Number(m.word))?'#travel':'')
      actions.textContent='Compare lunar rules across ten signs'
      actions.className='zodiac-guide'
      $('construction').append(' ',actions)
    }
    if([12700904,12701001,13022801,13022802,12902402,13001101,13205201,15200403,15200404,11900306,11900307].includes(Number(m.word))) {
      const spacing=document.createElement('a')
      spacing.href='../grounding/lunar-actions/index.html#spacing'
      spacing.textContent='Compare the seven shapes with and without a gap'
      spacing.className='zodiac-guide'
      $('construction').append(' ',spacing)
    }
    const dialSegment=Math.floor(Number(m.word)/100)
    if([[130010,130019],[130027,130031],[130047,130057],[130068,130072],
        [130096,130110],[130125,130133],[130158,130170],[130192,130204],
        [130218,130224],[133030,133055],[134030,134055]].some(([lo,hi])=>dialSegment>=lo&&dialSegment<=hi)) {
      const dial=document.createElement('a')
      dial.href='../grounding/dial/index.html#'+m.word
      dial.textContent='Rotate the zodiac captions'
      dial.className='zodiac-guide'
      $('construction').append(' ',dial)
    }
    $('token').hidden=!!m.separate
    if(m.formToken) {
      const link=document.createElement('a')
      const heads=m.group==='Group 3'
      link.href='../dictionary/10-review/visual/'+(heads?'reader-guide/index.html#G3':'g7/index.html#'+m.id)
      link.textContent=heads?'Compare G3 left loops':'Compare G7 readings'
      link.className='cup-guide'
      $('construction').prepend(link,' ')
    }
    $('token').textContent=m.formToken || token
    $('token').style.color=m.folio ? folioColour : token==='?' || m.tentative || m.armOpen ? '#9a3914':''
    showInk(m)
    const row=m.level
    const location=row ? (row.block?'Block '+row.block+' · ':'')+'Line '+row.n+' · ' : ''
    $('detail').textContent=location+'x '+l+'–'+r+'   y '+t+'–'+b
    const c=$('sample').getContext('2d')
    const s=Math.min(184/(r-l+18),140/(b-t+16))
    c.resetTransform()
    c.clearRect(0,0,184,140)
    c.save()
    c.setTransform(s,0,0,s,92-a*s,70-h*s)
    c.clip(scene.clip)
    c.drawImage(scene.img,0,0,page.width,page.height)
    c.strokeStyle='#b23e18'
    c.lineWidth=2/s
    c.strokeRect(l-1,t-1,r-l+2,b-t+2)
    c.restore()
  }
  if(offscreen) return
  const left=innerWidth/2-peek.offsetWidth/2
  const bottom=container.top+Math.max(v,(b*scale+oy))+20
  const top=container.top+Math.min(v,(t*scale+oy))-peek.offsetHeight-20
  peek.style.left=Math.max(3,left)+'px'
  peek.style.top=clamp(bottom+peek.offsetHeight<innerHeight-8 ? bottom : top,5,innerHeight-peek.offsetHeight-5)+'px'
}

function rel(p,e) {
  const box=p.getBoundingClientRect()
  return {x:e.clientX-box.left,y:e.clientY-box.top}
}

function findAt(p,point) {
  return hit((point.x-camera.ox)/scale,(point.y-camera.oy)/scale,p===panes[1])
}

function repaint() {
  if(frame) return
  frame=requestAnimationFrame(()=>{frame=null;render()})
}

function magnify(factor, point) {
  if(!scene) return
  camera.block=null
  const {w,cy,base}=getSize()
  const old=zoom
  zoom=clamp(zoom*factor,1,25)
  if(zoom===1) return fit()
  const z=(1/old-1/zoom)/base
  if(point) {
    camera.x+=(point.x-w/2)*z
    camera.y+=(point.y-cy)*z
  } else if(pinned && focus) {
    centrePair(focus)
  }
  repaint()
}

for(const p of panes) {
  const touches=new Map()
  let dragged=false, start
  const span=()=>{
    const [a,b]=touches.values()
    return Math.hypot(a.x-b.x,a.y-b.y)
  }
  p.addEventListener('pointerdown',e=>{
    if(!scene || e.button!==0) return
    const point=rel(p,e)
    if(!touches.size) { dragged=false; start=point }
    touches.set(e.pointerId,point)
    p.setPointerCapture(e.pointerId)
    p.classList.add('dragging')
  })
  p.addEventListener('pointermove',e=>{
    if(!scene) return
    const point=rel(p,e), prev=touches.get(e.pointerId)
    if(!prev) {
      if(!pinned && e.pointerType!=='touch') showPair(findAt(p,point))
      return
    }
    if(!dragged && Math.hypot(point.x-start.x,point.y-start.y)<3 && touches.size===1) return
    dragged=true
    if(!pinned) clearPair()
    if(touches.size===2) {
      const old=span()
      touches.set(e.pointerId,point)
      const [a,b]=touches.values()
      magnify(span()/Math.max(1,old),{x:(a.x+b.x)/2,y:(a.y+b.y)/2})
    } else {
      touches.set(e.pointerId,point)
      camera.block=null
      camera.x+=(prev.x-point.x)/scale
      camera.y+=(prev.y-point.y)/scale
      repaint()
    }
  })
  const end=e=>{
    if(!touches.delete(e.pointerId)) return
    if(!touches.size) p.classList.remove('dragging')
    if(!scene || dragged || e.type!=='pointerup') return
    const m=findAt(p,rel(p,e))
    if(!m || (pinned && m===focus)) clearPair()
    else {pinned=true; showPair(m)}
  }
  p.addEventListener('pointerup',end)
  p.addEventListener('pointercancel',end)
  p.addEventListener('lostpointercapture',end)
  p.addEventListener('pointerleave',()=>{if(!pinned) clearPair()})
  p.addEventListener('wheel',e=>{
    e.preventDefault()
    if(!pinned) clearPair()
    magnify(Math.exp(clamp(-e.deltaY*(e.deltaMode ? .04 : .002),-.6,.6)),rel(p,e))
  },{passive:false})
  p.addEventListener('dblclick',e=>{
    clearPair()
    if(zoom>1) fit()
    else magnify(3,rel(p,e))
  })
}

function remember(key,value) {
  try {
    if(value===undefined) return localStorage.getItem('ms408.'+key)
    localStorage.setItem('ms408.'+key,value)
  } catch { return null } // A file can be opened with browser storage disabled.
}

function lineControls() {
  const available=scene.lines.length>0
  const button=$('straight')
  button.disabled=!available
  button.setAttribute('aria-pressed',String(straight && available))
  button.title=available ? (straight?'Restore ink positions':'Align forms by physical line')+' (L)' :
    'No horizontal body lines in this view'
  const menu=$('blocks')
  const stars=lineMap[page.scan].stars
  menu.hidden=!straight || !stars
  menu.replaceChildren()
  if(menu.hidden) return
  menu.add(new Option('All '+stars.length+' blocks',''))
  stars.forEach((start,i)=>{
    const last=stars[i+1] ? stars[i+1]-1 : scene.lines.at(-1).n
    menu.add(new Option('Block '+(i+1)+' · Lines '+start+'–'+last,String(i+1)))
  })
}
$('straight').onclick=()=>{
  straight=!straight
  remember('straight',straight?'on':'off')
  if(!straight) camera.block=null
  if(!straight && location.hash.includes('/block/')) history.replaceState(null,'','#'+page.scan)
  lineControls()
  if(pinned && focus) centrePair(focus)
  render()
}
$('blocks').onchange=()=>{
  clearPair()
  const block=Number($('blocks').value)
  history.replaceState(null,'','#'+page.scan+(block?'/0/block/'+block:''))
  if(!block) return fit()
  frameBlock(block)
}
function frameBlock(block) {
  const selected=scene.lines.filter(row=>row.block===block)
  const ink=selected.flatMap(row=>row.members)
  const top=Math.min(...ink.map(m=>m.t)), bottom=Math.max(...ink.map(m=>m.b))
  const left=Math.min(...selected.map(row=>row.l))-155, right=Math.max(...scene.lines.map(row=>row.r))+80
  camera.block={x:(left+right)/2,y:(top+bottom)/2,width:right-left,height:bottom-top+80}
  render()
}

function openKey(show) {
  $('legend').hidden=!show
  $('key').setAttribute('aria-expanded',String(show))
  if(!show) { keyFocus=null; keyPin=null; syncKey() }
  remember('key',show?'open':'closed')
  repaint()
}

function syncKey() {
  $('separate').setAttribute('aria-pressed',String(keyPin==='separate'))
  const variant=book.variants[keyPin]
  $('variant').hidden=!variant
  $('counts').hidden=!!variant
  if(variant) {
    $('variant').textContent=keyPin+' ×'+scene.marks.filter(m=>m.variant===keyPin).length+'  ✕'
    $('variant').title=variant.description+' · Clear filter'
  }
  for(const button of $('legend').querySelectorAll('button')) {
    button.setAttribute('aria-pressed',String(button.filter===keyPin))
    const value=typeof button.filter==='number' ? focus?.slants : focus?.token
    button.classList.toggle('match',button.filter===value)
  }
}
$('variant').onclick=()=>{keyPin=null; syncKey(); repaint()}
$('separate').onclick=()=>{
  keyPin=keyPin==='separate' ? null : 'separate'
  keyFocus=null
  syncKey()
  repaint()
}

function keyButton(filter,ref,label,symbol,count) {
  const button=document.createElement('button')
  button.filter=filter
  const example=specimens.images[ref]
  const source=example ? ' · '+book.pages[example.scan-1].label+' · Ink '+ref : ''
  // Native tooltips cannot use a web font. Name the parts by their group codes.
  const descriptionText=constructions[label]?.replace(/[■△◆] /g,'')
  const name=[book.codes[label],label,descriptionText].filter(Boolean).join(' · ')
  button.title=name+source+' · '+fmt(count)+' on this page. Click to keep highlighted.'
  button.setAttribute('aria-label',name+' · '+fmt(count)+' on this page')
  if(example) {
    const img=new Image()
    img.src=example.src
    img.alt=''
    button.append(img)
  } else {
    const other=document.createElement('span')
    other.className='other'
    other.textContent='Other'
    button.append(other)
  }
  const glyph=document.createElement('span')
  glyph.className='sigil'+(symbol==='?'?' unknown':'')
  glyph.textContent=symbol
  const description=document.createElement('span')
  description.className='brief'
  description.textContent=book.codes[label] || label
  const number=document.createElement('small')
  number.textContent='×'+fmt(count)
  button.append(glyph,description,number)
  button.onpointerenter=e=>{
    if(e.pointerType==='mouse') { keyFocus=filter; repaint() }
  }
  button.onpointerleave=()=>{keyFocus=null; repaint()}
  button.onclick=()=>{
    keyPin=keyPin===filter ? null : filter
    keyFocus=null
    syncKey()
    repaint()
  }
  return button
}

function populateKey() {
  $('keylist').replaceChildren()
  $('examples').replaceChildren()
  keyFocus=null
  if(keyPin===0 && !scene.marks.some(m=>m.slants===0)) keyPin=null
  if(keyPin==='separate' && !scene.separate) keyPin=null
  for(const [label,symbol] of Object.entries({...displayKey(),'Open questions':'?'})) {
    const ref=specimens.covers[label]
    $('keylist').append(keyButton(symbol,ref,label,symbol,scene.tally[symbol]||0))
  }
  const counts=[0,0,0,0]
  for(const m of scene.marks) {
    if(m.slants!==undefined && (!m.part || m.part===1)) counts[m.slants]++
  }
  specimens.examples.forEach((id,n)=>{
    if(!n && !counts[0]) return
    const symbol=expand13({id}).map(m=>m.token).join('')
    $('examples').append(keyButton(n,id,slants(n),symbol,counts[n]))
  })
  $('explain13').innerHTML={
    parts:'<span class="inline-form">✦</span> G57 Arch · <span class="inline-form">▼</span> G8 Slant · <span class="inline-form">▷</span> G9 Return',
    joined:'One <span class="inline-form">▼</span> G8 represents the middle slants together.',
    forms:'The number of slants follows the guides. A question mark means no slant was recorded.'
  }[mode()]
  syncKey()
}

$('reading13').onchange=()=>{
  remember('group13',mode())
  if(!scene) return
  keyPin=null
  clearPair()
  const block=$('blocks').value
  scene=compose(scene.img,scene.rows)
  displayInfo()
  if(block) $('blocks').value=block
  render()
}

function displayInfo() {
  lineControls()
  const name=viewLabel(page,panel)
  document.title=name+' · Voynich MS 408'
  $('readingBook').href='../reading-book/index.html#'+page.scan
  $('folio').textContent=page.rings ? (panel ? 'Ring '+panel+' · '+ringNames[panel-1] : 'Full spread')+' · 85v–86r' : name
  $('rings').hidden=!page.rings
  if(page.rings) {
    if(panel) lastRing=panel
    $('rings').querySelectorAll('circle').forEach((el,i)=>el.classList.toggle('active',i+1===panel))
  }
  $('transcript').hidden=!page.transcript
  if(page.transcript) $('transcript').href=page.transcript
  $('choose').title=name+' · Browse pages (G)'
  $('counter').innerHTML='<strong>'+pad(page.scan)+'</strong> / '+book.pages.length
  $('prev').disabled=page.scan===1
  $('next').disabled=page.scan===book.pages.length
  $('spread').hidden=pieces(page)===1
  $('spread').textContent=panel ? 'Full spread' : page.rings ? 'Ring '+lastRing : 'Single panel'
  $('source').firstElementChild.textContent='Yale · '+page.yale.split('/').pop()
  const src=scene.img.naturalWidth===page.width ? 'Full resolution' : 'Reduced resolution'
  $('provenance').textContent=page.label+' · Scan '+pad(page.scan)+' · Beinecke MS 408, Yale University Library. '+src+' · '+scene.img.naturalWidth+' × '+scene.img.naturalHeight+' px.'
  $('local').href='../../'+page.source
  $('local').download=page.source.split('/').pop()
  $('yale').href=page.yale
  const q=scene.tally['?']||0, d=scene.digits, n=scene.marks.length-q-d-scene.separate
  $('separate').hidden=!scene.separate
  $('separate').textContent='Set aside · '+fmt(scene.separate)
  const count=(v,unit)=>fmt(v)+' '+unit+(v===1?'':'s')
  $('counts').textContent=scene.marks.length ? [count(n,'form'),d && count(d,'folio digit'),count(q,'question mark')].filter(Boolean).join(' · ') : 'No indexed marks'
  populateKey()
}

async function go(scan,i=1,save=true) {
  const target=book.pages[scan-1]
  if(!target) return
  const id=++sequence, same=page===target && scene
  const divided=pieces(target)>1
  const part=!divided ? 0 : Number.isInteger(i) && i>=0 && i<=pieces(target) ? i : 1
  clearPair()
  page=target
  panel=part
  scene=null
  $('status').hidden=false
  $('status').textContent='Opening '+nameOf(page)+'…'
  try {
    const [img,rows]=await Promise.all([same ? same.img : photoFor(scan),rowsFor(scan),loadForms()])
    if(id!==sequence) return
    if(rows.length!==target.size) throw new Error('Incomplete location data')
    scene=compose(img,rows)
    displayInfo()
    fit()
    if(save) history.replaceState(null,'','#'+scan+(divided?'/'+part:''))
    $('status').hidden=true
  } catch(e) {
    if(id!==sequence) return
    $('status').textContent='Could not open scan '+pad(scan)+'. Check the local files.\n'+e.message
    console.error(e)
  }
}

function centrePair(m) {
  camera.block=null
  const pos=placement(m)
  camera.x=(pos.x+m.x)/2
  camera.y=(pos.y+m.y)/2
}
function pinInk(m) {
  clearPair()
  centrePair(m)
  zoom=Math.max(3,zoom)
  render()
  pinned=true
  showPair(m)
}

async function fromURL() {
  const route=location.hash.slice(1).split('/')
  const [n,i,id,part]=route.map(Number)
  const block=route[2]==='block' && Number.isInteger(part) && part>0 && part<=lineMap[n]?.stars?.length
  if(block) straight=true
  const request=go(book.pages[n-1] ? n : 5, i??1,false)
  const expected=sequence
  await request
  if(expected!==sequence || !scene) return
  if(block) {
    $('blocks').value=String(part)
    return frameBlock(part)
  }
  if(!id) return
  const hits=scene.marks.filter(m=>m.id===id || m.aliases?.includes(id))
  const match=(part && hits.find(m=>m.part===part)) || hits[0]
  if(match) pinInk(match)
}
function turn(by) {
  if(panel && panel+by>0 && panel+by<=pieces(page)) go(page.scan,panel+by)
  else {
    const target=book.pages[page.scan+by-1]
    if(target) go(target.scan,by>0 ? 1 : pieces(target))
  }
}

function listGroups(q,results) {
  const key={...displayKey(),'Group 13':'◢'}
  const term=q.replace(/\s+/g,'')
  const rows=Object.entries(book.codes).filter(([label,code])=>
    code.toLowerCase().startsWith(term) || label.toLowerCase().replace(/\s+/g,'').startsWith(term) ||
    label==='Group '+term || key[label]===q || names[label]?.toLowerCase().startsWith(q))
  const parents=new Set(rows.map(([label])=>label))
  for(const [code,{group}] of Object.entries(book.variants)) {
    if(code.toLowerCase().startsWith(term) || parents.has(group) || book.variants[code].symbol===q) rows.push([group,code])
  }
  // Keep the entire family before its variants, and G9 before G90.
  rows.sort((a,b)=>a[1].localeCompare(b[1],'en',{numeric:true}))
  for(const [label,code] of rows) {
    // Unknown groups share the ? glyph, so filter these by index name.
    const variant=book.variants[code]
    const filter=variant ? code : label==='Group 13' ? label : key[label] || label
    const count=scene?.marks.filter(m=>matchesMark(m,filter) && (filter!=='Group 13' || !m.part || m.part===1)).length || 0
    const row=document.createElement('button')
    const symbol=document.createElement('span')
    symbol.className='sigil'
    symbol.textContent=variant?.symbol || key[label] || '?'
    const title=document.createElement('b')
    title.textContent=code
    row.append(symbol,title,(variant?.description || label)+' · '+fmt(count)+' on this page')
    row.setAttribute('aria-pressed',String(keyPin===filter))
    row.onclick=()=>{
      $('pages').close()
      clearPair()
      openKey(true)
      keyPin=keyPin===filter ? null : filter
      keyFocus=null
      syncKey()
      repaint()
    }
    results.append(row)
  }
  if(!rows.length) results.textContent='No matching group'
  results.scrollTop=0
}

function list() {
  const q=$('find').value.trim().toLowerCase().replace(/^(?:f(?:olio)?|scan)\s*(?=\d)/,'')
  const results=$('results')
  results.replaceChildren()
  // An old group number can itself be an ink number. Keep both choices.
  const ink=q.match(/^(ink\s*)?(\d+)$/)
  if(scene && ink && (ink[1] || ink[2].length>=4)) {
    const id=Number(ink[2])
    const found=scene.marks.filter(m=>m.id===id || m.aliases?.includes(id))
    if(found.length || ink[1]) {
      if(!ink[1]) listGroups(q,results)
      if(!results.children.length) results.textContent=''
      for(const m of found) {
        const row=document.createElement('button')
        row.textContent='Ink '+id+(m.part ? ' · Part '+m.part : '')+' · '+viewLabel(page,panel)
        row.onclick=()=>{
          $('pages').close()
          pinInk(m)
        }
        results.append(row)
      }
      if(!found.length) results.textContent='No such ink number in this view'
      results.scrollTop=0
      return
    }
  }
  if(q && (/^g/.test(q) || /^\d{4,}$/.test(q) || q==='◢' || Object.values(displayKey()).includes(q) ||
    Object.values(book.variants).some(v=>v.symbol===q) ||
    Object.values(names).some(name=>name.toLowerCase().startsWith(q)))) return listGroups(q,results)
  const matches=book.pages.filter(p=>p.label.toLowerCase().includes(q) || pad(p.scan).includes(q) ||
    (p.rings && ringNames.some((_,i)=>viewLabel(p,i+1).toLowerCase().includes(q))))
  if(q) matches.sort((a,b)=>Number(b.scan===+q || b.label===q)-Number(a.scan===+q || a.label===q))
  for (const pg of matches) {
    const n=pieces(pg)
    for(let i=n>1?1:0;i<=(n>1?n:0);i++) {
      if(pg.rings && !pg.label.toLowerCase().includes(q) && !pad(pg.scan).includes(q) &&
         !viewLabel(pg,i).toLowerCase().includes(q)) continue
      const row=document.createElement('button')
      row.innerHTML='<span>'+pad(pg.scan)+'</span>'+viewLabel(pg,i)
      row.title=pg.label
      if(page===pg && (i===panel || (!panel && i===1))) row.setAttribute('aria-current','page')
      row.onclick=()=>{$('pages').close();go(pg.scan,i)}
      results.append(row)
    }
  }
  if(!matches.length) results.textContent='No matching folio or scan'
  if(!q) results.querySelector('[aria-current]')?.scrollIntoView({block:'center'})
  else results.scrollTop=0
}
$('choose').onclick=()=>{
  $('find').value=''
  $('pages').showModal()
  $('find').focus()
  list()
}
$('find').oninput=list
$('find').onkeydown=e=>{
  if(e.key==='Enter') $('results').querySelector('button')?.click()
  if(e.key==='ArrowDown'){e.preventDefault();$('results').querySelector('button')?.focus()}
}
$('results').onkeydown=e=>{
  if(e.key==='ArrowUp') {e.preventDefault();(e.target.previousElementSibling||$('find')).focus()}
  if(e.key==='ArrowDown'){e.preventDefault();e.target.nextElementSibling?.focus()}
}
$('prev').onclick=()=>turn(-1)
$('next').onclick=()=>turn(1)
$('spread').onclick=()=>go(page.scan,panel ? 0 : page.rings ? lastRing : 1)
function chooseRing(i) {
  $('ringPicker').close()
  go(page.scan,i)
}
$('allRings').onclick=()=>chooseRing(0)
$('rings').onclick=()=>{
  if(!scene || !page.rings) return
  clearPair()
  const map=$('ringMap'), canvas=map.querySelector('canvas')
  const [l,t]=page.rings[0], [,,r,b]=page.rings.at(-1)
  const sx=scene.img.naturalWidth/page.width, sy=scene.img.naturalHeight/page.height
  canvas.height=Math.round(canvas.width*(b-t)/(r-l))
  const ctx=canvas.getContext('2d')
  ctx.imageSmoothingQuality='high'
  ctx.drawImage(scene.img,l*sx,t*sy,(r-l)*sx,(b-t)*sy,0,0,canvas.width,canvas.height)
  map.replaceChildren(canvas)
  page.rings.forEach(([x,y,u,v],i)=>{
    const btn=document.createElement('button')
    btn.title='Ring '+(i+1)+' · '+ringNames[i]
    btn.setAttribute('aria-label',btn.title)
    if(i+1===panel) btn.setAttribute('aria-current','page')
    btn.style.left=(x-l)*100/(r-l)+'%'
    btn.style.top=(y-t)*100/(b-t)+'%'
    btn.style.width=(u-x)*100/(r-l)+'%'
    btn.style.height=(v-y)*100/(b-t)+'%'
    btn.appendChild(document.createElement('span')).textContent=i+1
    btn.onclick=()=>chooseRing(i+1)
    map.append(btn)
  })
  $('ringPicker').showModal()
  ;(map.querySelector('[aria-current]') || map.querySelector('button')).focus()
}
$('in').onclick=()=>magnify(1.4)
$('out').onclick=()=>magnify(1/1.4)
$('amount').onclick=$('reset').onclick=fit
$('source').onclick=()=>$('about').showModal()
$('key').onclick=()=>openKey($('legend').hidden)
$('fullscreen').onclick=()=>document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen()
document.onfullscreenchange=()=>{
  $('fullscreen').firstElementChild.firstElementChild.setAttribute('href',document.fullscreenElement?'#contract':'#expand')
}
for(const dlg of document.querySelectorAll('dialog')) {
  dlg.querySelector('.dismiss').onclick=()=>dlg.close()
  dlg.onclick=e=>{
    const b=dlg.getBoundingClientRect()
    if(e.target===dlg && (e.clientX<b.left || e.clientX>b.right || e.clientY<b.top || e.clientY>b.bottom)) dlg.close()
  }
}
window.addEventListener('keydown',e=>{
  if(e.ctrlKey||e.altKey||e.metaKey) return
  const dialog=document.querySelector('dialog[open]')
  if(page?.rings && (!dialog || dialog===$('ringPicker')) && /^[1-9]$/.test(e.key) && e.target.tagName!=='SELECT') {
    e.preventDefault()
    chooseRing(+e.key)
    return
  }
  if(dialog) return
  if(e.target.tagName==='SELECT' && e.key!=='Escape' && e.key!=='k') return
  const action={ArrowLeft:'prev',ArrowRight:'next',g:'choose',k:'key',f:'fullscreen',l:'straight','0':'reset','+':'in','=':'in','-':'out'}[e.key]
  if(action) {e.preventDefault();$(action).click()}
  else if(e.key==='Escape') {
    if(focus) clearPair()
    else if(keyPin!==null) {keyPin=null; keyFocus=null; syncKey(); repaint()}
    else if(!$('legend').hidden) openKey(false)
  }
})
window.addEventListener('resize',repaint)
window.addEventListener('hashchange',fromURL)
const savedMode=remember('group13')
straight=new URLSearchParams(location.search).has('lines') || remember('straight')==='on'
if(['parts','joined','forms'].includes(savedMode)) $('reading13').value=savedMode
openKey((remember('key')||'open')==='open')
fromURL()

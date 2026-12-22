// Diagnostic view only. Render the live ellipses and the recorded scores on the exact crop.
{
  const sheet=Number(new URLSearchParams(location.search).get('audit'))
  const targets=small.flatMap(e=>partsOf(e).map(p=>[e,p]))
  const rows=[]
  for(const [entry,part] of targets.slice(sheet*10,sheet*10+10)){
    x=entry
    organ=part
    const a=partSet()
    const row=document.createElement('section')
    row.style.cssText='display:flex;gap:4px;width:1440px;height:176px'
    for(const c of [a,...a.items]){
      const e=c===a?entry:entries[c.id],rect=extent(e,c.box),w=rect[2]-rect[0],h=rect[3]-rect[1]
      const el=document.createElement('div')
      el.style.cssText='width:235px;text-align:center;font-size:12px;white-space:nowrap;overflow:hidden'
      el.innerHTML=`<b>${e===x?'#'+e.id+' · '+part:fmt(e)+' · '+c.score+'/10'}</b>`+plantPicture(e,c)
      const svg=el.querySelector('svg')
      svg.setAttribute('viewBox',[rect[0]-e.box[0]-.12*w,rect[1]-e.box[1]-.12*h,w*1.24,h*1.24].join(' '))
      svg.style.height='150px'
      svg.querySelector('ellipse').style.strokeWidth='1.5px'
      row.append(el)
    }
    rows.push(row)
  }
  document.body.replaceChildren(...rows)
}

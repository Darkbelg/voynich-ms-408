// Diagnostic view only. Keep the red circles exactly where the main page draws them.
{
  const sheet=Number(new URLSearchParams(location.search).get('audit'))
  const offset=sheet*18
  const frames=[]
  for(const entry of small.slice(offset,offset+18)){
    const row=document.createElement('section')
    row.style.cssText='display:flex;gap:4px;width:640px;height:145px'
    row.innerHTML=`<div style="width:118px"><b>#${entry.id}</b><img style="display:block;width:100%;height:115px;object-fit:contain" src="${tile(entry)}"></div>`
    for(const c of picks[entry.id]){
      const e=entries[c.id],rect=extent(e,c.box),w=rect[2]-rect[0],h=rect[3]-rect[1]
      const el=document.createElement('div')
      el.style.cssText='width:168px;font-size:12px;white-space:nowrap;overflow:hidden'
      el.innerHTML=c.part+plantPicture(e,c)
      const svg=el.querySelector('svg')
      svg.setAttribute('viewBox',[rect[0]-e.box[0]-.12*w,rect[1]-e.box[1]-.12*h,w*1.24,h*1.24].join(' '))
      svg.style.height='119px'
      svg.querySelector('ellipse').style.strokeWidth='1.5px'
      row.append(el)
    }
    frames.push(row)
  }
  document.body.style.cssText='display:grid;grid-template-columns:640px 640px;'
  document.body.replaceChildren(...frames)
}

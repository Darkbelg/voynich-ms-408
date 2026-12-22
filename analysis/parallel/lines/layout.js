'use strict'

// The index can put several segments on one physical row, for example on
// opposite sides of a stem. Use run IDs solely to look up that row.
function straightRows(scan,marks) {
  const {rows,stars=[]}=lineMap[scan]
  const byRun=new Map()
  for(const m of marks) {
    if(m.separate || m.folio || m.feature) continue
    if(!byRun.has(m.word)) byRun.set(m.word,[])
    byRun.get(m.word).push(m)
  }
  const lines=[]
  for(const [number,words] of Object.entries(rows)) {
    const members=words.flatMap(id=>byRun.get(id) || [])
    if(!members.length) continue
    const n=Number(number)
    const heights=members.map(m=>m.y).sort((a,b)=>a-b)
    const y=(heights[Math.floor((members.length-1)/2)]+heights[Math.floor(members.length/2)])/2
    const l=Math.min(...members.map(m=>m.l)),r=Math.max(...members.map(m=>m.r))
    const block=stars.filter(start=>start<=n).length
    lines.push({n,block,members,l,r,y})
  }
  // A short line can have the same median as the longer sloping row
  // above it. Keep rows in their physical order where their widths overlap.
  for(let pass=0;pass<6;pass++) {
    for(let i=0;i<lines.length;i++) {
      const row=lines[i]
      for(let j=i+1;j<lines.length;j++) {
        const next=lines[j]
        if(next.l>row.r || row.l>next.r || Math.abs(next.y-row.y)>38) continue
        const shift=(38-(next.y-row.y))/2
        row.y-=shift
        next.y+=shift
      }
    }
  }
  for(const row of lines) {
    // Preserve the book's horizontal centres, except where two projected
    // symbols would sit on top of each other. Do not insert word spaces.
    const ordered=[...row.members].sort((a,b)=>a.x-b.x)
    const x=ordered.map(m=>m.x)
    for(let i=1;i<x.length;i++) {
      if(x[i]-x[i-1]>=14) continue
      let left=i, sum=x[i]
      while(left>0 && sum/(i-left+1)-7*(i-left)<x[left-1]+14) {
        sum+=x[--left]
      }
      for(let j=left;j<=i;j++) x[j]=sum/(i-left+1)+7*(2*j-left-i)
    }
    ordered.forEach((m,i)=>{
      const gap=Math.min(i ? x[i]-x[i-1] : Infinity, i+1<x.length ? x[i+1]-x[i] : Infinity)
      m.level={x:x[i],y:row.y,size:Math.min(28,.79*gap),n:row.n,block:row.block}
    })
  }
  // Leave room for unaligned ink, including the later folio number and
  // marks between rows. Move the entire row together, never a single sign.
  const fixed=marks.filter(m=>!m.level && !m.separate)
  for(const row of lines) {
    const nearby=fixed.filter(m=>Math.abs(m.y-row.y)<80 && m.x>=row.l-64 && m.x<=row.r+64)
    if(!nearby.length) continue
    const intervals=[]
    for(const m of row.members) {
      for(const f of nearby) {
        const d=.58*(m.level.size+f.size)
        const dx=m.level.x-f.x
        if(Math.abs(dx)>=d) continue
        const dy=Math.sqrt(d*d-dx*dx)
        intervals.push([f.y-dy,f.y+dy])
      }
    }
    const clear=y=>intervals.every(([a,b])=>y<=a || y>=b)
    if(clear(row.y)) continue
    const candidates=intervals.flat().sort((a,b)=>Math.abs(a-row.y)-Math.abs(b-row.y))
    const y=candidates.find(v=>Math.abs(v-row.y)<40 && clear(v) && lines.every(other=>
      row===other || other.l>row.r || other.r<row.l || Math.abs(v-other.y)>=32))
    if(y===undefined) continue
    row.y=y
    for(const m of row.members) m.level.y=y
  }
  return lines
}

// Small editorial numbers in the outer margin, away from the original stars.
// Keep the photograph in the other pane free of guides.
function drawLineGuides(c,lines,selected) {
  if(!lines.some(row=>row.block)) return
  const x=Math.max(...lines.map(row=>row.r))+40
  c.save()
  c.textAlign='center'
  c.textBaseline='middle'
  c.font='600 28px sans-serif'
  for(const [i,row] of lines.entries()) {
    const start=row.block!==lines[i-1]?.block
    if(selected===row.block) {
      c.fillStyle='rgba(255,249,210,.62)'
      c.fillRect(row.l-24,row.y-19,row.r-row.l+48,38)
    }
    c.fillStyle=start?'#255b50':'#fff9eccc'
    c.beginPath()
    c.roundRect(x-24,row.y-17,48,34,7)
    c.fill()
    c.fillStyle=start?'#fffdf5':'#3d544c'
    c.fillText(String(row.n),x,row.y+1)
  }
  c.restore()
}

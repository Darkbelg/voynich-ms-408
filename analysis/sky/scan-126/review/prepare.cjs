const fs = require('node:fs')
const { createHash } = require('node:crypto')
const { execFileSync } = require('node:child_process')
process.chdir(__dirname)
const sha = data => createHash('sha256').update(data).digest('hex')
const bytes = file => fs.readFileSync(file)
const source = '../../../../images/126_69v_and_70r_1006199.tif'
const rgb = file => execFileSync('ffmpeg', ['-v','error','-i',file,'-pix_fmt','rgb24','-f','rawvideo','-'], {maxBuffer:110000000})
const render = (file, filter, out) => execFileSync('ffmpeg', ['-v','error','-n','-i',file,'-vf',filter,'-frames:v','1','-pix_fmt','rgb24','-update','1',out])
if (process.argv.includes('grid')) {
  const idx=fs.readFileSync('../../../../index.csv','utf8').split('\n').find(r=>r.startsWith('126,')).trim().split(',')
  if(sha(bytes(source))!==idx[7]) throw Error('Source hash mismatch')
  const original=rgb(source)
  const rows=['file,x0,y0,x1_exclusive,y1_exclusive,sha256']
  const covered = new Uint8Array(8886*3876)
  for(let col=0;col<9;col++) for(let row=0;row<4;row++) {
    const file='grid/'+'ABCD'[row]+(col+1)+'.png'
    const x=955*col,y=900*row,w=1246,h=1176
    render(source,'crop='+w+':'+h+':'+x+':'+y+':exact=1',file)
    const result=rgb(file)
    if(result.length!==3*w*h)throw Error('Incorrect size '+file)
    for(let i=0;i<h;i++){
      const p=8886*(y+i)+x
      if(!original.subarray(p*3,(p+w)*3).equals(result.subarray(i*w*3,(i+1)*w*3))) throw Error('Incorrect RGB '+file)
      covered.fill(1,p,p+w)
    }
    rows.push([file,x,y,x+w,y+h,sha(bytes(file))].join(','))
  }
  if(covered.includes(0)) throw Error('Missing pixels')
  fs.writeFileSync('grid.csv',rows.join('\n')+'\n')
  console.log(rows.length-1,'verified windows covering all',covered.length,'original pixels')
}
if (process.argv.includes('blind')) {
  const spokes=fs.readFileSync('../crops/coordinates.csv','utf8').split('\n').filter(l=>l.startsWith('spoke-')).map(l=>l.split(','))
  const key=['reader,cell,spoke,tip_x,tip_y,radians_clockwise']
  for(const [i,s] of spokes.entries()){
    const x=+s[9],y=+s[10]
    const a=Math.PI-Math.atan2(y-1742,x-1881)
    s.push(a)
    render('../crops/'+s[0],'rotate='+a+':bilinear=1,crop=400:186:80:187:exact=1','blind/'+s[0])
  }
  for(const name of ['east','north','west']){
    const order=spokes.slice().sort((a,b)=>sha(name+a[0]).localeCompare(sha(name+b[0])))
    for(const [j,s] of order.entries()){
      key.push([name,'ABCDEFG'[Math.floor(j/4)]+(1+j%4),s[0].slice(6,8),s[9],s[10],s.at(-1)].join(','))
      fs.linkSync('blind/'+s[0],'blind/'+name+'-'+j+'.png')
    }
    render('blind/'+name+'-%d.png','tile=4x7:padding=9:margin=6:color=0x333333','blind/'+name+'.png')
    for(let j=0;j<28;j++)fs.unlinkSync('blind/'+name+'-'+j+'.png')
  }
  fs.writeFileSync('key.csv',key.join('\n')+'\n')
  console.log('Three comparison sheets prepared')
}

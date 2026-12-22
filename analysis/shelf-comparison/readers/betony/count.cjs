// Run from any directory. Standard output is TSV. First and last ink numbers
// and the full bounding rectangle refer to the current visual book.
const {pages} = require('../../../parallel/inventory.cjs')
const print = (...fields) => console.log(fields.join('\t'))
print('scan','folio','run','first','last','bar','left','top','right','bottom','tentative')
for (const {scan, label, marks} of pages({scans:[4,5,6,7,8], mode:'forms'})) {
  let windows=0, bare=0, marked=0
  for (let i=0;i<marks.length-2;i++) {
    const trio=marks.slice(i,i+3)
    const [a,b,c]=trio
    if (!trio.every(m=>m.word===a.word && m.status==='form')) continue
    windows++
    if (!['G2','G5'].includes(a.code) || b.code!=='G296' || c.code!=='G87') continue
    if (a.code==='G2') bare++
    else marked++
    const bounds = [0,1,2,3].map(d=>(d<2?Math.min:Math.max)(...trio.map(m=>m.box[d])))
    print(scan,label,a.word,a.id,c.id,a.code==='G2'?'bare':'marked',...bounds,+trio.some(m=>m.tentative))
  }
  console.error(scan, label, {windows,bare,marked})
}

'use strict'
// project the entire book, including pages outside the two sections, for controls
const {pages}=require('../../parallel/inventory.cjs')
for(const {scan,marks} of pages({mode:'forms'})){
 const lines=marks.map(m=>[m.scan,m.id,m.word,m.line,m.panels.join(','),m.part,m.status,m.code,m.slants,m.variant,m.returnVariant,m.contact,+m.tentative,m.formToken||m.token,...m.box].join('\t'))
 if(lines.length)process.stdout.write(lines.join('\n')+'\n')
}

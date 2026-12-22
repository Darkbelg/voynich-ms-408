'use strict'
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
process.chdir(__dirname)
const read=f=>fs.readFileSync(f,'utf8')
const ctx=vm.createContext({})
vm.runInContext(read('data.js')+'\n'+read('filter.js'),ctx)
const run=code=>vm.runInContext(code,ctx)
const tsv=read('counts.tsv').trim().split('\n').slice(1).map(l=>l.split('\t'))
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 const row=tsv[4*i+j]
 for(let k=0;k<8;k++)assert.equal(run('matches.filter(h=>keep(h,'+i+','+k+')&&('+(j?'h.section==="'+row[1]+'"':'true')+')).length'),Number(row[k+2]))
}
assert.equal(run('matches.filter(h=>keep(h,0,7,true)).length'),175)
assert.equal(run('matches.filter(h=>keep(h,0,0,true)).length'),10)
assert.equal(run('matches.filter(h=>keep(h,0,3,false,true)).length'),65)
assert.equal(run('matches.filter(h=>keep(h,1,3)&&h.scan===181).length'),4)
const html=read('index.html')+run('matches.map(h=>card(h,false)).join("")')
assert.ok(!html.includes('undefined'))
for(const m of html.matchAll(/(?:src|href)="([^"]+)"/g)){
 const f=m[1].split('#')[0]
 if(f&&!f.startsWith('http'))assert.ok(fs.existsSync(f),f)
}
console.log('All 128 search cells, variant tests, image paths and local links verified.')

'use strict'
// Use the actual display keys, keeping tip modifiers with their base.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
const {pages}=require('../../parallel/inventory.cjs')
const local=f=>path.join(__dirname,f)
const [header,...data]=fs.readFileSync(local('../../dictionary/10-review/visual/symbols/current/words.tsv'),'utf8').trimEnd().split(/\r?\n/)
const fields=header.split('\t')
const runs=data.map(s=>s.split('\t')).filter(r=>r[1]==='7' && +r[3]<900 && r[4])
 .map(r=>{assert.equal(r.length,fields.length);return Object.fromEntries(fields.map((k,i)=>[k,r[i]]))})
const same=(a,b)=>a.length===b.length && a.every((k,i)=>k===b[i])
const display=m=>m.formToken || m.token
const open=m=>m.status!=='form' || display(m)==='?'
const book=id=>'../../parallel/index.html?lines#7/0/'+id
// Controls on the same leaf supply the assigned modifiers for our trial.
const tipTrial=new Map([[7013009,'G3b'],[7013021,'G3a']])
function load(mode) {
  const {marks}=pages({mode,scans:[7]}).next().value
  const byRun=new Map(), types=new Map()
  for (const m of marks) {
    if (!byRun.has(m.word)) byRun.set(m.word,[])
    byRun.get(m.word).push(m)
    if (m.variant) types.set(m.variant,display(m))
  }
  assert.ok(types.get('G3a') && types.get('G3b') && types.get('G3a')!==types.get('G3b'))
  const groups=runs.map(r=>{
    const ink=byRun.get(+r.word)
    assert.ok(ink && ink.every(m=>m.line===ink[0].line))
    if(mode==='forms') assert.equal(ink.map(m=>m.id).join(' '),r.ink)
    const keys=ink.map(display)
    const trial=ink.map(m=>{
      if(!tipTrial.has(m.id))return display(m)
      assert.equal(m.code,'G3')
      assert.equal(m.variant,null,'Reassess the trial after a book update')
      return types.get(tipTrial.get(m.id))
    })
    return {...r,ink,line:ink[0].line,keys,trial,known:!ink.some(open)}
  })
  assert.deepEqual(groups.flatMap(g=>g.ink.map(m=>m.id)),marks.filter(m=>m.line!=null).map(m=>m.id))
  return groups
}
function windows(groups,key){
  const out=[]
  for(let i=0;i+3<groups.length;i++){
    const w=groups.slice(i,i+4)
    if(w.every(r=>r[key]===w[0][key])) out.push(w)
  }
  return out
}
function match([x,a,y,b],view='keys'){
  return x.known && y.known && same(x[view],y[view]) && !same(a[view],b[view])
}
function result(w,view='keys'){return w.filter(row=>match(row,view))}
const complete=w=>w.every(r=>r.known)
const certain=w=>w.slice(0,3).every(r=>r.after==='clear')
const tests=[]
let main, all
for(const mode of ['forms','parts','joined']){
  const groups=load(mode)
  for(const key of ['segment','line']){
    const ws=windows(groups,key)
    if(mode==='forms'&&key==='segment'){main=groups; all=ws}
    const hits=result(ws)
    const alternatives=result(ws,'trial')
    // A and B have different known beginnings, independently of any open position.
    for(const [,a,,b] of hits)assert.ok(a.ink.some((m,i)=>b.ink[i]&&!open(m)&&!open(b.ink[i])&&display(m)!==display(b.ink[i])))
    const clear=ws.filter(certain)
    const row=[mode,key,groups.length,ws.length,hits.length,hits.map(w=>w[0].word).join(' '),alternatives.length,ws.filter(complete).length,hits.filter(complete).length,clear.length,result(clear).length]
    tests.push(row)
    console.log(row.join(' '))
  }
}
function write(file,rows){fs.writeFileSync(local(file),rows.map(r=>r.join('\t')).join('\n')+'\n')}
write('font-counts.tsv',[['G13','boundary','runs','windows','matches','start','trial_matches','fully_readable_windows','fully_readable_matches','clear_gap_windows','clear_gap_matches'],...tests])
write('font-windows.tsv',[['segment','line','runs','gaps','open_inks','match','trial_match','inks'],...all.map(w=>[w[0].segment,w[0].line,w.map(r=>r.word).join(' '),w.slice(0,3).map(r=>r.after).join(' '),w.flatMap(r=>r.ink.filter(open).map(m=>m.id)).join(' '),+match(w),+match(w,'trial'),w.map(r=>r.ink.map(m=>m.id).join(' ')).join(' | ')])])
assert.ok(tests.every(r=>r[4]===1 && r[5]==='701302' && !r[6] && !r[8] && !r[10]))
const row=main.filter(r=>r.line===13)
assert.deepEqual(row.map(r=>+r.word),[701301,701302,701303,701304,701305])

const letters=(r,view='keys',focus=false)=>r[view].map((k,i)=>{
  if(open(r.ink[i])) return '<span class="unknown">?</span>'
  return focus && tipTrial.has(r.ink[i].id)?'<span class="tip">'+k+'</span>':k
}).join('')
const whole=row.map((r,i)=>'<a class="word '+([1,3].includes(i)?'marked':'')+'" href="'+book(r.ink[0].id)+'"><span class="forms">'+letters(r)+'</span><small>'+['1 · preceding','2 · X','3 · A','4 · X','5 · B'][i]+'</small></a>').join('')
const comparison=[row[1],row[3]].map((r,i)=>{
  const n=i?4:2, head=r.ink[2].id
  return '<section><h2>Group '+n+' · <a href="'+book(head)+'">ink '+head+'</a></h2>'+
    '<img src="../views/vervain-roots-'+(i+2)+'.jpg" alt="Group '+n+' in the Yale photograph">'+
    '<div class="pair"><span class="forms">'+letters(r,'keys',true)+'</span><small>Book · G3</small></div>'+
    '<div class="pair"><span class="forms">'+letters(r,'trial',true)+'</span><small>Test · '+tipTrial.get(head)+' · '+(i?'free tip':'loop')+'</small></div></section>'
}).join('')
const html=fs.readFileSync(local('font-layout.in'),'utf8').replace('@whole',whole).replace('@comparison',comparison)
fs.writeFileSync(local('font.html'),html)

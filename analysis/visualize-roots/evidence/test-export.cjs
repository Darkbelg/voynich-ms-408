// Run the actual gallery scripts against the frozen export and an in-memory file.
// Never request browser permissions or write to the user's real reviews.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const read=name=>fs.readFileSync(__dirname+'/../'+name,'utf8')
const fixture=read('last-pairs/originals/export.json')
const inMemory=()=>({value:'',checked:false,hidden:true,classList:{remove(){},toggle(){}},
  close(){},querySelector(){return null},querySelectorAll(){return []},insertAdjacentHTML(){}})
const elements={}
function dom(id){return elements[id]??=inMemory()}
dom('drawingOrder').value='score'
dom('map').querySelector=()=>inMemory()
let disk=fixture,storage='{}',pending='',record
const handle={
  name:'saved-matches.json',queryPermission:async()=>'granted',requestPermission:async()=>'granted',
  getFile:async()=>({text:async()=>disk}),createWritable:async()=>({
    async write(s){pending=s},async close(){disk=pending},async abort(){}
  })
}
const c=vm.createContext({
  console,assert,location:{hash:'#saved',pathname:'/index.html'},
  document:{...inMemory(),getElementById:dom,body:inMemory(),addEventListener(){}},
  history:{replaceState(a,b,url){c.location.hash=url}},
  window:{addEventListener(){},scrollTo(){},showOpenFilePicker:async()=>[handle]},
  localStorage:{getItem:()=>storage,setItem:(key,v)=>{storage=v}},
  clearTimeout(){},setTimeout(){},confirm:()=>true
})
for(const [,file] of read('index.html').matchAll(/<script defer src="([^"]+)"/g))
  vm.runInContext(read(file),c,{filename:file})
const act=src=>vm.runInContext(src,c)
const tick=()=>new Promise(resolve=>setImmediate(resolve))
async function test(){
  await tick()
  c.backupRecord=async value=>{if(value!==undefined)record=value;return record}
  await act('jsonBackup.connect()')
  assert.deepEqual(JSON.parse(storage),JSON.parse(fixture))
  assert.equal(act('matchesByDrawing.size'),28)
  assert.equal(act('filtered.length'),144)
  assert.equal(act("matchesFor(entries['203'])[0].part"),'leaf')
  const markup=dom('stage').innerHTML
  assert.match(markup,/28 of 172 drawings matched/)
  assert.match(markup,/<b>12<\/b> with a readable caption/)
  assert.match(markup,/<b>0<\/b> with a repeat/)
  assert.match(markup,/across\/index.html#sunflower/)
  assert.ok(markup.includes('evidence/index.html#all'))
  assert.ok(markup.includes('evidence/index.html#captions'))
  assert.ok(markup.includes('evidence/index.html#roots'))
  act("actions('remove','234/H125')")
  await tick()
  assert.equal(Object.keys(JSON.parse(disk)).length,27)
  assert.equal(act("filtered.includes(entries['234'])"),true)
  act("drawPhotos=()=>{};updateDetails=()=>{};listCandidates=()=>{};location.hash='#234/H125';route();actions('bookmark')")
  await tick()
  assert.equal(act("filtered.includes(entries['234'])"),false)
  assert.deepEqual(JSON.parse(disk),JSON.parse(fixture))
  dom('decision').value='Plausible'
  dom('comment').value='Simulated note'
  act("actions('saveNote')")
  await tick()
  assert.deepEqual(JSON.parse(disk)['234/H125'],{state:'Plausible',note:'Simulated note'})
  assert.equal(record.last,disk)
  console.log('Passed initial JSON import, 28 saved drawings, 144 remaining, writing summary, removal, re-save and note sync.')
}
test().catch(error=>{console.error(error);process.exitCode=1})

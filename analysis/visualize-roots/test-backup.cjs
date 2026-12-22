// Node only. All reviews, file contents, permissions and handles are synthetic.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const script=fs.readFileSync(__dirname+'/backup.js','utf8')
const keep={state:'Keep for review',note:''}
const root='141/H084/features/root',pair='203/H072'
const data={[root]:{state:'Plausible',note:'Root: "split"\n✓'}}
const format=rows=>JSON.stringify(rows,null,2)+'\n'

function viewer(browser={},file={}){
  const entries={141:{},203:{},H084:{},H072:{}}
  const c=vm.createContext({
    entries,small:[entries[141],entries[203]],large:[entries.H084,entries.H072],
    hasPart:(e,p)=>p==='root',saved:structuredClone(browser),persist:true,
    storage:'test',localStorage:{getItem:()=>c.local},local:format(browser),
    icon:()=>'',esc:s=>s,view:'save',msg(){},$:()=>null,
    storeSaved(){c.local=format(c.saved)},drawGallery(){},savedView(){},
    accept:true,confirm:prompt=>{c.prompt=prompt;return c.accept},
    disk:format(file),writes:0,permission:'granted',window:{},
    Blob,URL:{createObjectURL:blob=>{c.blob=blob}},document:{createElement:()=>({click(){}})},setTimeout(){}
  })
  const handle={
    name:'saved-matches.json',
    queryPermission:async()=>c.permission,requestPermission:async()=>c.permission,
    getFile:async()=>({text:async()=>c.disk}),
    async createWritable(){
      assert(!c.open)
      c.open=true
      let buffer
      return {
        async write(text){if(c.fail)throw new Error('disk full');buffer=text;await c.wait},
        async close(){c.disk=buffer;c.writes++;c.open=false},
        async abort(){c.open=false}
      }
    }
  }
  c.window.showOpenFilePicker=async()=>[handle]
  vm.runInContext(script,c)
  c.backupRecord=async value=>{
    if(c.noDB)throw new Error('unavailable')
    if(value!==undefined)c.record=value&&{...value}
    return c.record&&{...c.record}
  }
  return c
}

async function test(){
  const c=viewer({[pair]:keep},data)
  let backup=c.createJSONBackup()
  c.accept=false
  await backup.connect()
  assert.equal(c.writes,0)
  assert.equal(c.saved[root],undefined)
  c.accept=true
  await backup.connect()
  assert.deepEqual(JSON.parse(c.local),{...data,[pair]:keep})
  assert.equal(c.disk,c.local)
  assert.match(backup.controls(),/Up to date/)
  // Restore without a picker or permission request.
  backup=c.createJSONBackup()
  await backup.start()
  assert.match(backup.controls(),/Up to date/)
  let release
  c.wait=new Promise(resolve=>release=resolve)
  c.saved[pair].note='first'
  const first=backup.save()
  await new Promise(resolve=>setImmediate(resolve))
  assert(c.open)
  c.saved[pair].note='second'
  backup.save()
  delete c.saved[root]
  backup.save()
  release()
  await first
  assert.equal(c.disk,format(c.saved))
  assert.equal(c.writes,3)

  c.permission='prompt'
  backup=c.createJSONBackup()
  await backup.start()
  assert.match(backup.controls(),/Reconnect JSON file/)
  delete c.saved[pair]
  c.storeSaved()
  await backup.save()
  assert.notEqual(c.disk,c.local)
  c.permission='granted'
  await backup.connect()
  assert.match(c.prompt,/remove 1/)
  assert.equal(c.disk,format({}))
  c.saved[pair]=keep
  c.fail=true
  await backup.save()
  assert.match(backup.controls(),/paused/)
  assert.equal(c.disk,format({}))
  c.fail=false
  await backup.connect()
  assert.equal(c.disk,format(c.saved))
  c.disk=format(data)
  delete c.saved[pair]
  await backup.save()
  assert.equal(c.disk,format(data))
  assert.match(backup.controls(),/changed elsewhere/)
  await backup.disconnect()
  assert.equal(c.record,null)

  for(const invalid of ['[1]','{','{"wrong":42}',format({'999/H084':keep}),
    format({[root]:{...keep,more:1}}),format({[root]:keep}),
    format(data).replace('"note":','"note":"earlier","note":')]){
    const v=viewer(data)
    v.disk=invalid
    const b=v.createJSONBackup()
    await b.connect()
    assert.match(b.controls(),/paused/)
    assert.equal(v.disk,invalid)
    assert.equal(v.local,format(data))
    assert.equal(v.writes,0)
  }

  const v=viewer(data,data)
  v.noDB=true
  const b=v.createJSONBackup()
  await b.connect()
  assert.match(b.controls(),/Reconnect after reloading/)
  await b.disconnect()
  delete v.window.showOpenFilePicker
  const manual=v.createJSONBackup()
  assert.match(manual.controls(),/Download JSON/)
  assert.doesNotMatch(manual.controls(),/Connect JSON file/)
  manual.download()
  assert.equal(await v.blob.text(),format(data))
  console.log('Passed JSON backup, merge, conflicts, rapid edits, removal, reconnect, failed writes and manual download.')
}
test().catch(error=>{console.error(error);process.exitCode=1})

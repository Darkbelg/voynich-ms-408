'use strict'

// Store the handle and the exact last file together. A lost permission or a
// reload during a write must never make an old file look like new reviews.
function backupRecord(value){
  return new Promise((resolve,reject)=>{
    const open=indexedDB.open(storage+'-backup',1)
    open.onupgradeneeded=()=>open.result.createObjectStore('files')
    open.onerror=()=>reject(open.error)
    open.onsuccess=()=>{
      const db=open.result
      const tx=db.transaction('files',value===undefined?'readonly':'readwrite')
      const files=tx.objectStore('files'),key=location.pathname
      tx.onabort=()=>reject(tx.error)
      try{
        const request=value===undefined?files.get(key):value===null?files.delete(key):files.put(value,key)
        tx.oncomplete=()=>resolve(request.result)
      }catch(error){reject(error)}
      finally{db.close()}
    }
  })
}

function readReviews(text){
  const invalid=new Error('Choose a Visualize Roots JSON file. Its contents must use the saved review format.')
  let rows
  try{rows=JSON.parse(text)}catch{throw invalid}
  if(!rows||typeof rows!=='object'||Array.isArray(rows))throw invalid
  for(const [key,row] of Object.entries(rows)){
    const [a,b,tab,part]=key.split('/')
    const pair=a+'/'+b
    if(!small.includes(entries[a])||!large.includes(entries[b])||
       (key!==pair&&(tab!=='features'||!hasPart(entries[a],part)||key!==pair+'/features/'+part))||
       !row||Object.keys(row).length!==2||typeof row.note!=='string'||
       !['Keep for review','Plausible','Uncertain','Rule out'].includes(row.state))throw invalid
  }
  // JSON.parse silently drops duplicate keys. Each v1 review has exactly
  // three property names including its pair ID. Ignore colons inside strings.
  if((text.replace(/"(?:[^"\\]|\\.)*"/g,'').match(/:/g)||[]).length!==3*Object.keys(rows).length)throw invalid
  return rows
}

function createJSONBackup(){
  const supported=typeof window.showOpenFilePicker==='function'
  const access={mode:'readwrite'}
  const encode=()=>JSON.stringify(saved,null,2)+'\n'
  const same=(a,b)=>a?.state===b?.state&&a?.note===b?.note
  const changed='The file changed elsewhere. Check both copies, then disconnect and connect again to merge.'
  let link,active=false,busy=false,remembered=false
  let status=supported?'Choose saved-matches.json to back up reviews and removals automatically.':
    'Automatic file updates are unavailable in this browser. Download a copy after each change.'

  function controls(){
    const button=(action,label)=>`<button class="btn" data-do="${action}" ${busy?'disabled':''}>${label}</button>`
    return `${supported&&!active?button('connectJSON',link?'Reconnect JSON file':'Connect JSON file'):''}
      ${link?button('disconnectJSON','Disconnect'):''}
      <button class="btn" data-do="downloadJSON">${icon('download')} Download JSON</button>
      <span class="small" role="status">${esc(status)}</span>`
  }
  function show(message){
    status=message
    const box=$('jsonBackup')
    if(box)box.innerHTML=controls()
  }
  function download(){
    const a=document.createElement('a')
    a.href=URL.createObjectURL(new Blob([encode()],{type:'application/json'}))
    a.download='saved-matches.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
  }

  async function flush(){
    // One writer per viewer. If edits arrive during a write, follow it with
    // the newest complete snapshot, even if the user removed the last row.
    do{
      const next=encode()
      if(link.last!==next){
        const stream=await link.handle.createWritable({mode:'exclusive'})
        try{
          if(await (await link.handle.getFile()).text()!==link.last)throw new Error(changed)
          await stream.write(next)
          await stream.close()
        }catch(error){
          try{await stream.abort()}catch{}
          throw error
        }
        link.last=next
      }
      let warning=''
      try{await backupRecord(link);remembered=true}catch{warning=' · Reconnect after reloading.'}
      if(encode()===link.last)return 'Up to date · '+link.handle.name+warning
    }while(true)
  }

  async function run(message,prepare){
    if(busy)return
    busy=true
    const before=status
    show(message)
    let result
    try{
      result=await prepare?.()
      if(active)result=await flush()
    }catch(error){
      active=false
      result=error.name==='AbortError'&&prepare===connectFile&&!link?before:
        'JSON backup paused. '+(error.name==='Error'?error.message:'Check file access and try again.')
      if(result!==before)msg(result)
    }finally{
      busy=false
      show(result||before)
    }
  }

  async function restore(){
    const initial=encode()
    try{link=await backupRecord()}catch{}
    if(!link)return
    remembered=true
    if(await link.handle.queryPermission(access)!=='granted'||initial!==link.last){
      msg('JSON backup paused. Open Saved to reconnect.')
      return 'Reconnect '+link.handle.name+' to resume automatic updates.'
    }
    if(await (await link.handle.getFile()).text()!==link.last)throw new Error(changed)
    active=true
  }

  async function connectFile(){
    const handle=link?.handle||(await window.showOpenFilePicker({
      types:[{description:'Saved reviews',accept:{'application/json':['.json']}}],excludeAcceptAllOption:true
    }))[0]
    if(await handle.requestPermission(access)!=='granted')throw new Error('Allow read and write access to connect.')
    const last=await (await handle.getFile()).text()
    if(link&&link.last!==last)throw new Error(changed)
    const disk=readReviews(last)
    readReviews(encode())
    const additions=Object.keys(saved).filter(k=>!disk[k])
    const missing=Object.keys(disk).filter(k=>!saved[k])
    const edits=Object.keys(disk).filter(k=>saved[k]&&!same(saved[k],disk[k]))
    // Only a known, unchanged backup can have pending local removals.
    const resume=link&&persist&&localStorage.getItem(storage)!=null
    if(!resume&&edits.length)throw new Error('Conflicting review for '+edits[0]+'. Both copies kept. Resolve the difference before connecting.')
    if(additions.length||missing.length||edits.length){
      const plan=resume?`Update ${edits.length} and remove ${missing.length} reviews from the file.`:
        `Import ${missing.length} reviews from the file into this browser.`
      if(!confirm(`Connect ${handle.name}? Add ${additions.length} reviews to the file. ${plan} Future changes and removals will update the file automatically.`))return
      if(!resume&&missing.length){
        saved={...disk,...saved}
        storeSaved('Reviews imported')
        drawGallery()
        if(view==='save')savedView()
      }
    }
    link={handle,last}
    active=true
  }

  return {controls,download,
    start:()=>supported&&run('Checking JSON backup…',restore),
    connect:()=>run('Connecting JSON file…',connectFile),
    save:()=>active&&run('Updating JSON file…'),
    disconnect:()=>run('Disconnecting…',async()=>{
      active=false
      try{await backupRecord(null)}catch{
        if(remembered)return 'Updates stopped for this session. Could not clear remembered access. Check browser permissions.'
      }
      link=null
      remembered=false
      return 'Disconnected. The file stays on disk.'
    })
  }
}

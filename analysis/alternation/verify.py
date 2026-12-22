"""Check rendered crops, all registered guides and the return to the book."""
from pathlib import Path
import tempfile,subprocess,os
root=Path(__file__).resolve().parent
book=root.parent/'parallel'
desk="""<script>
window.addEventListener('load',async()=>{
  try{
    removeEventListener('hashchange',route)
    let count=0
    for(const name of ['turns','control','heading','test',...pairs.map(p=>'pair/'+p.id)]){
      location.hash=name
      route()
      const current=document.querySelector('main>section:not([hidden])')
      if(current.id!=='section-'+name.split('/')[0])throw Error('wrong route '+name)
      const imgs=[...current.querySelectorAll('.ink img')]
      if(imgs.length!==(name==='heading'?3:name==='turns'?8:name==='test'?0:2))throw Error('cards '+name)
      for(const img of imgs){
        for(let i=0;i<200 && !img.complete;i++)await new Promise(r=>setTimeout(r,100))
        const id=img.src.split('/').pop().split('.')[0]
        if(img.naturalWidth!==photos[id].box[2])throw Error('image '+id)
        const labels=img.closest('article').querySelectorAll('.symbols a')
        if(labels.length!==photos[id].marks.length)throw Error('missing signs')
        for(const [j,a] of [...labels].entries()){
          const [k,part]=photos[id].marks[j]
          if(a.hash!=='#'+photos[id].scan+'/0/'+k+'/'+part)throw Error('link '+k)
          count++
        }
      }
      if(imgs.length) {
        const a=current.querySelector('.symbols a')
        a.focus()
        if(current.querySelector('.highlight').hidden)throw Error('focus '+name)
      }
      if(document.documentElement.scrollWidth>innerWidth)throw Error('width '+name)
    }
    get('next').click()
    if(location.hash!=='#pair/1')throw Error('last')
    const expected=Object.values(photos).reduce((n,p)=>n+p.marks.length,photos[199016051].marks.length)
    if(count!==expected)throw Error('number of signs '+count)
    if(photos[195038014].marks.map(m=>m[3]).join('')!=='■●◆●★✚' ||
       photos[195037018].marks.map(m=>m[2]).join(' ')!=='G3 G296 G296 G296 G64 G75')throw Error('low turns')
    document.title='PASS '+innerWidth+' '+count
  }catch(e){document.title='FAIL '+e.message}
})
</script>"""
ink="""<script src="../alternation/photos.js"></script><script>
window.addEventListener('load',async()=>{
 try{
  for(let i=0;i<200 && (!scene || !$('status').hidden);i++)await new Promise(r=>setTimeout(r,100))
  if(!scene||!straight||!pinned||focus.id!==195038015||!document.querySelector('.cup-guide')) throw Error('pin')
  if(focus.part!==1 || focus.token!=='●')throw Error('first cup')
  location.hash='195/0/195038015/2'
  for(let i=0;i<200 && focus?.part!==2;i++)await new Promise(r=>setTimeout(r,100))
  if(!pinned||focus?.id!==195038015||focus.part!==2||focus.token!=='◆') throw Error('second part')
  for(const part of [1,2]){
    location.hash='195/0/195037020/'+part
    for(let i=0;i<200 && (focus?.id!==195037020||focus?.part!==part);i++)await new Promise(r=>setTimeout(r,100))
    if(!pinned||focus?.id!==195037020||focus.part!==part||focus.token!=='●')throw Error('line 37 part '+part)
  }
  let count=0,notes=new Set()
  for(const n of new Set(Object.values(photos).map(c=>c.scan))) {
    await go(n,0,false)
    for(const c of Object.values(photos).filter(c=>c.scan===n)) {
      for(const [id,part,code,sign,...rect] of c.marks) {
        const m=scene.marks.find(m=>m.id===+id && (m.part||1)===part)
        if(!m || [m.l,m.t,m.r,m.b].join()!==rect.join() || m.token!==sign)throw Error('ink '+id+'/'+part)
        if(id in cupReadings){
          showPair(m)
          const note=cupReadings[id]||page.inkNotes[id]
          if(!note||!document.querySelector('.cup-guide')||!$('construction').textContent.includes(note))throw Error('note '+id)
          if(+id===195037020 && (m.tentative||m.token!=='●'||!note.includes('G2 is also possible')))throw Error('two cups')
          notes.add(id)
        }
        count++
      }
    }
  }
  if(notes.size!==Object.keys(cupReadings).length)throw Error('only '+notes.size+' notes')
  document.title='PASS link '+count+' notes '+notes.size
 }catch(e){document.title='FAIL '+e.message}
})
</script>"""
prior="""<script>
window.addEventListener('load',async()=>{
 for(let i=0;i<200 && document.body.dataset.ready==='loading';i++) await new Promise(r=>setTimeout(r,100))
 document.title=document.body.dataset.ready==='true'&&!document.getElementById('recount').hidden?'PASS old comparison':'FAIL old'
})
</script>"""
with tempfile.TemporaryDirectory(dir=root.parents[1]) as tmp:
    def chrome(*args):
        p=subprocess.run(['/usr/bin/google-chrome-stable','--headless','--disable-background-networking',
                         '--no-first-run','--disable-gpu','--no-default-browser-check','--disable-dev-shm-usage',
                         '--user-data-dir='+tmp,'--virtual-time-budget=120000', *args], env=dict(os.environ,TMPDIR=tmp),
                         capture_output=True,text=True,timeout=140)
        if p.returncode: print(p.stderr[-700:])
        p.check_returncode()
        return p.stdout
    for route,name in [('turns','turns'),('pair/25','pair'),('control','control'),('heading','heading')]:
        chrome('--window-size=1280,920','--screenshot='+str(root/(name+'.png')),(root/'index.html').as_uri()+'#'+route)
    for path,code,widths,route in [(root,desk,[1280,500],''),(root.parent/'readings-g7',prior,[1280],'#label/4'),(book,ink,[1280],'?lines#195/0/195038015/1')]:
        with tempfile.NamedTemporaryFile(dir=path,mode='w',suffix='.html') as page:
            page.write((path/'index.html').read_text().replace('</body>',code+'</body>'))
            page.flush()
            for width in widths:
                dom=chrome(f'--window-size={width},850','--dump-dom',Path(page.name).as_uri()+route)
                title=dom.partition('<title>')[2].partition('</title>')[0][:400]
                print(title,flush=True)
                assert title.startswith('PASS ')

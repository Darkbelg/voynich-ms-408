"""Test all ink locations and controls locally in temporary browser files."""
from pathlib import Path
import tempfile,subprocess,os
root=Path(__file__).resolve().parent
book=root.parent/'parallel'
desk="""<script>
window.addEventListener('load',async()=>{
  async function check(route,n) {
    location.hash=route
    await new Promise(done=>setTimeout(done,100))
    for(let i=0;i<200 && document.body.dataset.ready==='loading';i++) await new Promise(done=>setTimeout(done,100))
    if(document.body.dataset.ready!=='true')throw Error('load '+route)
    const current=document.querySelector('main>section:not([hidden])')
    if(current.querySelectorAll('canvas').length!==n)throw Error('cards '+route)
    if(document.documentElement.scrollWidth>innerWidth)throw Error('width '+route)
    if(!n)return
    const a=current.querySelector('.symbols a')
    if(route.startsWith('label/')){
      const expected=[162310001,162309001,184027001,195036011][Number(route.slice(-1))-1]
      if(Number(a.hash.split('/')[2])!==expected)throw Error('wrong selection '+route)
    }
    a.focus()
    if(current.querySelector('.highlight').hidden)throw Error('focus '+route)
  }
  try{
    for(const [route,n] of [['label/1',2],['label/2',2],['label/3',2],['label/4',2],['line',3],['readers',3],['test',0]])await check(route,n)
    for(const [i,n] of [1,2,17].entries()) {
      document.querySelectorAll('[data-mode]')[i].click()
      if(get('values').rows[0].cells[1].textContent!==n+' / 47')throw Error('count')
    }
    document.title='PASS '+innerWidth
  }catch(e){document.title='FAIL '+e.message}
})
</script>"""
ink="""<script src="../readings-g7/data.js"></script><script>
window.addEventListener('load',async()=>{
  for(let i=0;i<100 && (!scene || !$('status').hidden);i++) await new Promise(resolve=>setTimeout(resolve,100))
  if(!(scene && straight && document.body.innerText.includes('162310001'))) {document.title='FAIL link';return}
  let count=0
  for(const n of new Set(comparisons.map(c=>c.scan))) {
    await go(n,0,false)
    for(const c of comparisons.filter(c=>c.scan===n)) {
      for(const [id,part,code,sign,...rect] of c.marks) {
        const m=scene.marks.find(m=>m.id===id && (m.part||1)===part)
        if(!m || [m.l,m.t,m.r,m.b].join()!==rect.join() || m.token!==sign){document.title='FAIL ink '+id+'/'+part;return}
        count++
      }
    }
  }
  document.title='PASS link '+count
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
    for route,name in [('label/1','pair'),('line','line'),('label/4','stems'),('test','tests'),('readers','readers')]:
        chrome('--window-size=1280,875','--screenshot='+str(root/(name+'.png')),(root/'index.html').as_uri()+'#'+route)
    for path,code,widths,route in [(root,desk,[1280,500],''),(book,ink,[1280],'?lines#162/0/162310001/1')]:
        with tempfile.NamedTemporaryFile(dir=path,mode='w',suffix='.html') as page:
            page.write((path/'index.html').read_text().replace('</body>',code+'</body>'))
            page.flush()
            for width in widths:
                dom=chrome(f'--window-size={width},850','--dump-dom',Path(page.name).as_uri()+route)
                title=dom.partition('<title>')[2].partition('</title>')[0][:400]
                print(title,flush=True)
                assert title.startswith('PASS ')

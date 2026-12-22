"""Smoke-test the local review, ID navigation and links to the live edition."""
from pathlib import Path
import tempfile,subprocess,os
root=Path(__file__).resolve().parent
book=root.parents[1]/'parallel'
desk="""<script>
window.addEventListener('load',async()=>{
try{
  const check=(test,why)=>{if(!test)throw Error(why)}
  const counts={latest:17,recheck:148,pending:42,raised:19,controls:44,revised:41,passage:28,page:479,comparison:202,open:45,retained:23,agree:572,all:681}
  for(const [tab,n] of Object.entries(counts)){
    history.replaceState(null,'','#'+tab)
    render()
    check(get('summary').textContent.endsWith('of '+n+' locations'),tab)
    check(document.documentElement.scrollWidth<=innerWidth,'width '+tab)
    if(tab==='passage'){
      const list=[...document.querySelectorAll('article')].map(a=>a.dataset.ink)
      check(list.slice(0,3).join()==='195036019,195037019,195038015','first three')
    }
    const a=document.querySelector('.chosen')
    a.focus()
    check(!a.closest('article').querySelector('.highlight').hidden,'highlight')
  }
  get('search').value='195037043'
  render()
  check(get('gallery').firstChild.dataset.ink==='195037042','alias')
  get('search').value=''
  let n=0
  for(const [i,c] of cupCases.entries()){
    if(i%6===0){
      history.replaceState(null,'','#all/'+(1+i/6))
      render()
    }
    const article=get('gallery').children[i%6]
    check(article.dataset.ink===c.ids[0],'order')
    const links=[...article.querySelectorAll('.symbols a')]
    check(links.length===c.marks.length,'guides')
    for(const [j,m] of c.marks.entries()){
      check(links[j].hash==='#'+c.scan+'/0/'+m[0]+'/'+m[1],'URL')
      n++
    }
  }
  const images=await Promise.all(Array.from({length:32},(_,i)=>new Promise(resolve=>{
    const im=new Image()
    im.onload=()=>resolve(im.naturalWidth)
    im.onerror=()=>resolve(0)
    im.src='plates/panel'+(i+1)+'.png'
  })))
  check(images.every(w=>w===1554),'missing panel '+images)
  const guided=await Promise.all(Array.from({length:16},(_,i)=>new Promise(resolve=>{
    const im=new Image()
    im.onload=()=>resolve(im.naturalWidth)
    im.onerror=()=>resolve(0)
    im.src='recheck/sheets/'+(1+Math.floor(i/2))+'-'+(i%2+1)+'.png'
  })))
  check(guided.every(w=>w===1541),'missing dictionary panels '+guided)
  document.title='PASS '+innerWidth+' '+n+' links'
}catch(e){document.title='FAIL '+e.message}
})
</script>"""
ink="""<script src="../alternation/cups/data.js"></script><script>
window.addEventListener('load',async()=>{
try{
  for(let i=0;i<200 && (!scene || !$('status').hidden);i++)await new Promise(r=>setTimeout(r,100))
  if(!scene||!pinned||focus.id!==195037042)throw Error('old number')
  let n=0
  for(const scan of new Set(cupCases.map(c=>c.scan))){
    await go(+scan,0,false)
    for(const c of cupCases.filter(c=>c.scan===scan)){
      for(const id of c.ids){
        if(!scene.marks.some(m=>m.id===+id || m.aliases?.includes(+id)))throw Error('alias '+id)
      }
      for(const [id,part,code,sign,x,y,r,b,selected] of c.marks) {
        const m=scene.marks.find(m=>m.id===+id && (m.part||1)===part)
        if(!m || [m.l,m.t,m.r,m.b].join()!==[x,y,r,b].join() || m.token!==sign)throw Error('ink '+id+'/'+part)
        if(selected && c.action==='revised' && page.inkNotes?.[id]){
          showPair(m)
          if(!$('construction').textContent.includes(c.note))throw Error('note '+id)
        }
        n++
      }
    }
  }
  document.title='PASS book '+n
}catch(e){document.title='FAIL '+e.message}
})
</script>"""
with tempfile.TemporaryDirectory(dir=root.parents[2]) as tmp:
    def chrome(*args):
        p=subprocess.run(['/usr/bin/google-chrome-stable','--headless','--disable-background-networking',
                         '--no-first-run','--disable-gpu','--no-default-browser-check','--disable-dev-shm-usage',
                         '--user-data-dir='+tmp,'--virtual-time-budget=180000',*args],env=dict(os.environ,TMPDIR=tmp),
                         capture_output=True,text=True,timeout=195)
        if p.returncode: print(p.stderr[-700:])
        p.check_returncode()
        return p.stdout
    for route in ['revised','passage','latest','pending']:
        chrome('--window-size=1280,920','--screenshot='+str(root/(route+'.png')),(root/'index.html').as_uri()+'#'+route)
    for path,code,widths,route in [(root,desk,[1280,500],''),(book,ink,[1280],'?lines#195/0/195037043/1')]:
        with tempfile.NamedTemporaryFile(dir=path,mode='w',suffix='.html') as page:
            page.write((path/'index.html').read_text().replace('</body>',code+'</body>'))
            page.flush()
            for width in widths:
                dom=chrome(f'--window-size={width},850','--dump-dom',Path(page.name).as_uri()+route)
                title=dom.partition('<title>')[2].partition('</title>')[0][:400]
                print(title,flush=True)
                assert title.startswith('PASS ')

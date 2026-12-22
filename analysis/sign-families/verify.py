"""Offline gallery checks and a compact photographic comparison."""
from make import *
import os,subprocess,tempfile
src=(HERE/'index.html').read_text()
check="""<script>
async function ready(){
 for(let k=0;k<200&&!document.body.dataset.ready;k++)await new Promise(r=>setTimeout(r,60))
 if(!document.body.dataset.ready)throw Error('Missing photograph '+location.hash)
}
async function test(){
 try{
  await ready()
  if(document.documentElement.scrollWidth>innerWidth)throw Error('layout')
    if(document.querySelectorAll('.keys a').length!==28)throw Error('signs')
  for(const [g,f,h,s,count] of [['exact','','','',98],['exact','△','firm','',16],['exact','■','','test',24],['exact','△','','test',18],['short','△','','',0],['without','△','','',0],['with','△','','',49],['rare','△','','',3],['longer','','','',1]]){
    filters.forEach((v,i)=>el(v).value=[g,f,h,s][i]);start=0;render()
    await ready()
    if(!el('summary').textContent.endsWith(count?'of '+count:'0 matches'))throw Error(g+' mismatch')
    if(g==='exact'&&!f){
      el('more').click();await ready()
      if(!el('summary').textContent.startsWith('5–8'))throw Error('next')
      el('prev').click();await ready()
    }
  }
  document.title='Verified '+innerWidth
 }catch(e){document.title='Failed '+e.message}
}
test()
</script>"""
with tempfile.TemporaryDirectory(dir=A.parent) as tmp,tempfile.NamedTemporaryFile(dir=HERE,suffix='.html',mode='w') as f:
    env=dict(os.environ,TMPDIR=tmp)
    f.write(src.replace('</body>',check+'</body>'));f.flush()
    args=['/usr/bin/google-chrome-stable','--headless','--disable-gpu','--disable-dev-shm-usage','--disable-background-networking','--no-default-browser-check','--no-first-run','--hide-scrollbars','--user-data-dir='+tmp,'--virtual-time-budget=90000']
    def chrome(argv):
        s=subprocess.run(args+argv,env=env,capture_output=True,text=True,timeout=100)
        if s.returncode:raise ValueError(s.stderr[-380:])
        return s.stdout
    for name,offset in [('pair',0),('comparison',4)]:
        chrome(['--window-size=1060,835','--screenshot='+str(HERE/(name+'.png')),(HERE/'index.html').as_uri()+'#examples////'+str(offset)])
    for w in [1060,480]:
        doc=chrome(['--window-size='+str(w)+',960','--dump-dom',Path(f.name).as_uri()])
        title=doc.partition('<title>')[2].partition('</title>')[0][:130]
        print(title,flush=True)
        assert title.startswith('Verified'),title
    book=A/'parallel'
    inspect="""<script>
    window.addEventListener('load',async()=>{
      const byId=id=>document.getElementById(id)
      for(let k=0;k<200&&!byId('peek').classList.contains('pinned');k++)await new Promise(r=>setTimeout(r,60))
      if(!byId('peek').textContent.includes('199004025')){document.title='Missing ink';return}
      byId('choose').click()
      const a=byId('pages').querySelector('a[href="../sign-families/index.html"]')
      if(!byId('pages').open||!a||!a.getBoundingClientRect().width)document.title='Missing link'
      else document.title='Verified ink and menu'
    })
    </script>"""
    with tempfile.NamedTemporaryFile(dir=book,suffix='.html',mode='w') as probe:
        probe.write((book/'index.html').read_text().replace('</body>',inspect+'</body>'));probe.flush()
        doc=chrome(['--window-size=1280,920','--dump-dom',Path(probe.name).as_uri()+'#199/0/199004025'])
        title=doc.partition('<title>')[2].partition('</title>')[0][:130]
        print(title,flush=True)
        assert title=='Verified ink and menu',title

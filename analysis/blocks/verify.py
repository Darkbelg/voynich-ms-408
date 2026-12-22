"""Offline gallery smoke tests, including link targets in the parent book."""
import os, subprocess, tempfile
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote
here=Path(__file__).resolve().parent
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for k,s in attrs:
            if k in ('href','src') and not s.startswith(('https:','#')):
                assert (here/unquote(s.split('#')[0])).is_file(),s
html=(here/'index.html').read_text()
Links().feed(html)
test="""<script>
window.addEventListener('load',async()=>{
  const ready=async()=>{
    for(let i=0;i<500 && document.body.dataset.ready==='loading';i++) await new Promise(resolve=>setTimeout(resolve,100))
    if(document.body.dataset.ready!=='true') throw Error('loading')
    if(document.documentElement.scrollWidth>innerWidth) throw Error('overflow')
  }
  const eq=(actual,expected)=>{if(actual!==expected)throw Error([actual,expected].join(' vs '))}
  try{
    await ready()
    for(let n=0;n<pairs.length;n++) {
      if(n>0) { get('next').click(); await new Promise(r=>setTimeout(r,100));await ready() }
      eq(pos,n)
      eq(document.querySelectorAll('#cards canvas').length,4)
      eq(document.querySelectorAll('#cards .symbols a').length,16)
      const first=document.querySelector('.symbols .chosen')
      const left=pairs[n].cards[0]
      eq(first.hash,'#'+left.scan+'/0/'+left.marks[left.focus-1][0]+'/1')
      first.focus()
      eq(document.querySelector('.highlight').hidden,false)
    }
    get('all').click()
    await ready()
    eq(document.querySelectorAll('.symbols a').length,pairs.at(-1).cards.reduce((k,c)=>k+c.marks.length,0))
    location.hash='stars'
    await new Promise(r=>setTimeout(r,100))
    await ready()
    eq(document.querySelectorAll('.tiles canvas').length,128)
    get('colour').click()
    eq(getComputedStyle(document.querySelector('.tiles small')).display,'block')
    get('phase').value='fit'
    get('phase').dispatchEvent(new Event('change'))
    await ready()
    eq(document.querySelectorAll('.tiles canvas').length,171)
    location.hash='history'
    await new Promise(r=>setTimeout(r,100))
    await ready()
    eq(get('history').hidden,false)
    eq([...document.images].every(img=>img.naturalWidth>0),true)
    document.title='PASS '+innerWidth
  }catch(e){document.title='FAIL '+e.message+' '+location.hash+' '+document.body.dataset.ready}
})
</script>"""
with tempfile.TemporaryDirectory(dir=here.parents[1]) as tmp, tempfile.NamedTemporaryFile(
        dir=here,mode='w',suffix='.html') as page:
    page.write(html.replace('</body>',test+'</body>'))
    page.flush()
    def chrome(*args):
        p=subprocess.run(['/usr/bin/google-chrome-stable','--headless','--disable-background-networking',
                         '--no-first-run','--disable-gpu','--no-default-browser-check','--disable-dev-shm-usage',
                         '--user-data-dir='+tmp,'--virtual-time-budget=120000', *args], env=dict(os.environ,TMPDIR=tmp),
                         capture_output=True,text=True,timeout=140)
        if p.returncode: print(p.stderr[-700:])
        p.check_returncode()
        return p.stdout
    for pair,name in [(1,'compare'),(7,'interior')]:
        chrome('--window-size=1280,765','--screenshot='+str(here/(name+'.png')),(here/'index.html').as_uri()+'#pair/'+str(pair))
    for width in [1280,425]:
        dom=chrome(f'--window-size={width},850','--dump-dom',Path(page.name).as_uri())
        title=dom.partition('<title>')[2].partition('</title>')[0][:400]
        print(title,flush=True)
        assert title.startswith('PASS ')
    book=here.parent/'parallel'
    assert '../blocks/index.html' in (book/'index.html').read_text()
    with tempfile.NamedTemporaryFile(dir=book,mode='w',suffix='.html') as page2:
        page2.write((book/'index.html').read_text().replace('</body>',"""<script src="../blocks/examples.js"></script><script>
window.addEventListener('load',async()=>{
  for(let i=0;i<100 && (!scene || !$('status').hidden);i++) await new Promise(resolve=>setTimeout(resolve,100))
  if(!(scene && straight && document.body.innerText.includes('200007001'))) {document.title='FAIL link';return}
  let count=0
  for(const n of new Set(pairs.flatMap(p=>p.cards.map(c=>c.scan)))) {
    await go(n,0,false)
    for(const c of pairs.flatMap(p=>p.cards).filter(c=>c.scan===n)) {
      for(const [id,code,variant,sign,doubt,rect,part] of c.marks) {
        const m=scene.marks.find(m=>m.id===id && (m.part||1)===part)
        if(!m || [m.l,m.t,m.r,m.b].join()!==rect.join()){document.title='FAIL ink '+id+'/'+part;return}
        count++
      }
    }
  }
  document.title='PASS link '+count
})
</script></body>"""))
        page2.flush()
        dom=chrome('--window-size=1280,850','--dump-dom',Path(page2.name).as_uri()+'?lines#200/0/200007001/1')
        title=dom.partition('<title>')[2].partition('</title>')[0][:300]
        print(title,flush=True)
        assert title.startswith('PASS link ')

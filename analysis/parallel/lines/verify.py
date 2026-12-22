"""Exercise the local viewer in a clean Chrome profile and save a block example."""
import os
from pathlib import Path
import subprocess
import tempfile

here = Path(__file__).resolve().parent
book = here.parent
with tempfile.TemporaryDirectory(dir=book.parents[1]) as tmp, tempfile.NamedTemporaryFile(
        dir=book, mode='w', suffix='.html') as page:
    html = (book/'index.html').read_text()
    test = """<script>
window.addEventListener('load',async()=>{
  for(let i=0;i<60 && (!scene || !$('status').hidden);i++) await new Promise(resolve=>setTimeout(resolve,100))
  if(!scene) return
  openKey(false)
  render()
  if(!straight || $('blocks').value!=='6') { document.title='Missing block'; return }
  const ends=scene.lines.filter(r=>r.block===6)
  const min=Math.min(...ends.map(row=>row.l))*scale+camera.ox
  const max=Math.max(...ends.map(row=>row.r))*scale+camera.ox
  const tools=[$('straight'),$('blocks'),$('choose'),$('fullscreen')]
  const visible=tools.every(el=>{
    const r=el.getBoundingClientRect()
    return !el.hidden && r.x>=0 && r.right<=innerWidth &&
       el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))
  })
  document.title=(visible && min>=0 && max<=getSize().w?'READY ':'FAILED ')+
    [innerWidth,min,max,getSize().w,visible].join(' ')
  const query=new URLSearchParams(location.search)
  if(query.has('close')) {
    zoom=+query.get('close')
    camera={x: +query.get('x'),y: +query.get('y')}
    render()
  }
})
</script>"""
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
    for name,args,dimensions in [('overview','#203/0/block/6','1360,852'),
                                 ('example','?close=4.4&x=603&y=1320#203/0/block/6','1360,730')]:
        chrome('--window-size='+dimensions,'--screenshot='+str(here/(name+'.png')),Path(page.name).as_uri()+args)
        print(name,flush=True)

    for width in [1360,980,425]:
        dom=chrome(f'--window-size={width},850','--dump-dom',Path(page.name).as_uri()+'#203/0/block/6')
        title=dom.partition('<title>')[2].partition('</title>')[0][:400]
        print(title,flush=True)
        assert title.startswith('READY ')
    with tempfile.NamedTemporaryFile(dir=book, mode='w', suffix='.html') as test_page:
        test_page.write(html.replace('</body>', '<script defer src="check.js"></script></body>'))
        test_page.flush()
        for first,last in [(5,5),(81,81),(158,158),(202,203)]:
            url=Path(test_page.name).as_uri()+f'?start={first-1}&end={last}#{first}'
            dom=chrome('--window-size=980,720','--dump-dom',url)
            title=dom.partition('<title>')[2].partition('</title>')[0][:500]
            print(title,flush=True)
            assert title.startswith('PASS ')

"""Check the offline comparison, including the switch between details and full pages."""
import os,subprocess,tempfile,hashlib,csv,re
from pathlib import Path
here=Path(__file__).resolve().parent
src=(here/'index.html').read_text()
check="""<script>
window.addEventListener('load',async()=>{
try{
 for(let i=0;i<25&&!document.body.dataset.ready;i++)await new Promise(r=>setTimeout(r,100))
 if(!document.body.dataset.ready)throw Error('Missing photographs')
 if(document.querySelectorAll('canvas').length!==10||document.querySelectorAll('.glyphs a').length!==16)throw Error('Missing comparison')
 const f41=Array.from(document.querySelectorAll('#main article:nth-child(2) .glyphs a'))
 if(f41.map(a=>a.textContent).join(' ')!=='★G64 ✦G57 □G54 ✦G57 [▼]G8 ▷G9a')throw Error('Incorrect f41r reading')
 if(f41[4].hash!=='#81/0/81010022/2'||f41[5].hash!=='#81/0/81010022/3')throw Error('Part links')
 const pic=document.querySelector('.plant'),w=pic.width
 el('toggle').click()
 if(pic.width===w)throw Error('Full page')
 el('toggle').click()
 if(pic.width!==w)throw Error('Detail')
 if(document.documentElement.scrollWidth>innerWidth)throw Error('Width')
 document.title='Verified '+innerWidth
}catch(e){document.title='Failed '+e.message}
})
</script>"""
with tempfile.TemporaryDirectory(dir=here.parent.parent.parent) as folder,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
    page.write(src.replace('</body>',check+'</body>'));page.flush()
    env=dict(os.environ,TMPDIR=folder)
    args=['/usr/bin/google-chrome-stable','--headless','--disable-background-networking','--no-default-browser-check','--no-first-run','--disable-dev-shm-usage','--disable-gpu','--hide-scrollbars','--user-data-dir='+folder,'--virtual-time-budget=20000']
    for w in [1170,425]:
        dom=subprocess.run(args+['--window-size='+str(w)+',974','--dump-dom',Path(page.name).as_uri()],env=env,capture_output=True,text=True,check=False,timeout=60)
        if dom.returncode:print(dom.stderr[-1500:])
        dom=dom.stdout
        title=dom.partition('<title>')[2].partition('</title>')[0]
        print(title,flush=True)
        assert title.startswith('Verified'),title
        for href in re.findall(r'href="([^"]+)"',dom.partition("<script>")[0]):
            if href.startswith('http'):continue
            assert (here/href.split('#')[0]).exists(),href
    subprocess.run(args+['--window-size=1170,688','--screenshot='+str(here/'compare.png'),(here/'index.html').as_uri()],env=env,check=True,timeout=60)
    subprocess.run(args+['--window-size=1020,315','--screenshot='+str(here/'ending/compare.png'),(here/'ending/index.html').as_uri()],env=env,capture_output=True,check=True,timeout=60)
    for part, label in [(2,'G8 Slant · Tentative'),(3,'G9a Return')]:
        url=(here/'../../parallel/index.html').resolve().as_uri()+'#81/0/81010022/'+str(part)
        dom=subprocess.run(args+['--window-size=1170,880','--dump-dom',url],env=env,capture_output=True,text=True,check=True,timeout=60).stdout
        group=re.search(r'id="group"[^>]*>([^<]*)<',dom).group(1)
        assert label in group,group
        assert all('Copy ink number '+i in dom for i in ['81010021','81010022'])
        print(group,flush=True)

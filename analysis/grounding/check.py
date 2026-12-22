"""Verify sources, test every offline gallery tab and check the manuscript links."""
from study import *
import tempfile, json, os
from urllib.parse import unquote
def sources():
    inventory=list(read(ROOT.parent/'dictionary/10-review/corpus/sources.csv',','))
    included=set(int(r['scan']) for r in read(WORDS))
    selected=[r for r in inventory if int(r['order']) in included]
    assert len(selected)==len(included)
    for r in selected:
        path=ROOT.parents[1]/r['file']
        assert path.stat().st_size==int(r['bytes'])
        assert INDEX[int(r['order'])]['sha256']==r['sha256']
        r['file']='../../'+r['file']
    save(ROOT/'sources.tsv',selected)
    small=json.loads((ROOT/'cards.js').read_text().removeprefix('const cards=').removesuffix(';\n'))
    from packet import page_rows
    @lru_cache(None)
    def ids(n):
        return {r[0] for r in page_rows(n)}
    for group in small.values():
        for c in group:
            assert all(int(s[0]) in ids(c['n']) for s in c['signs'])
            assert c['source']==INDEX[c['n']]['file']
    for scan in sorted(set(c['n'] for group in small.values() for c in group)):
        photo=INDEX[scan]
        with open(ROOT.parents[1]/photo['file'],'rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==photo['sha256']
        assert (ROOT.parent/f'parallel/plates/{scan:03}.jpg').exists()
    for f in ROOT.glob('*.md'):
        for n,i in re.findall(r'parallel/index.html#(\d+)/\d+/(\d+)',f.read_text()):
            assert int(i) in ids(int(n)),(n,i)
        for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
            if not link.startswith('http'):
                assert (ROOT/unquote(link.split('#')[0])).exists(),link
    print('Local references and gallery originals verified')

def chrome(width,start):
    script="""<script>
    window.addEventListener('load',async()=>{
      try{
        let total=0
        const tests=Object.entries(cards).slice(START,START+2).flatMap(([k,examples])=>k==='opening'?
          Array.from({length:examples.length/2},(_,i)=>['opening/'+(i+1),examples.slice(i*2,i*2+2)]):[[k,examples]])
        for(const [k,list] of tests){
          history.replaceState(null,'','#'+k)
          loadTopic()
          for(let t=0;t<400&&!document.querySelector('.error')&&document.querySelectorAll('article[data-loaded]').length<list.length;t++)await new Promise(r=>setTimeout(r,50))
          if(document.querySelectorAll('article[data-loaded]').length!==list.length)throw Error('missing '+k)
          if(document.documentElement.scrollWidth>innerWidth)throw Error('width '+k)
          for(const [i,el] of [...document.querySelectorAll('article')].entries()){
            if(el.querySelectorAll('.signs a').length!==list[i].signs.length) throw Error('signs '+k)
            if(!el.querySelector('.signs a').hash.endsWith('/'+list[i].signs[0][0]))throw Error('wrong link '+k)
            if(k.startsWith('opening/')&&el.querySelectorAll('details p').length!==2)throw Error('reports '+k)
            if([...el.querySelectorAll('canvas')].some(c=>c.width<200||c.height<70))throw Error('image '+k)
            total++
          }
          $('bounds').click();$('turn').click();$('bounds').click();$('turn').click()
        }
        document.title='OK '+total
      }catch(e){document.title='FAIL '+e.message}
    })
    </script>"""
    with tempfile.NamedTemporaryFile(dir=ROOT,mode='w',suffix='.html') as page, tempfile.TemporaryDirectory(dir=ROOT) as user:
        script=script.replace('START',str(start))
        page.write((ROOT/'index.html').read_text().replace('</body>',script+'</body>'));page.flush()
        env=dict(os.environ,TMPDIR=user)
        args=['/usr/bin/google-chrome-stable','--headless','--disable-gpu','--disable-background-networking',
              '--disable-dev-shm-usage','--no-first-run','--no-default-browser-check','--user-data-dir='+user,'--disk-cache-size=1',
              f'--window-size={width},995','--virtual-time-budget=120000']
        p=subprocess.run(args+['--dump-dom',Path(page.name).as_uri()],capture_output=True,check=True,text=True,timeout=105,env=env)
        title=p.stdout.partition('<title>')[2].partition('</title>')[0]
        print(width,title,flush=True)
        assert title.startswith('OK '),title
        if width>1000 and not start:
            subprocess.run(args+['--screenshot='+str(ROOT/'preview.png'),(ROOT/'index.html').as_uri()],check=True,env=env,timeout=50)
            assert (ROOT/'preview.png').stat().st_size>10000
def example():
    snippet="""<style>
    header,nav,#lead,.controls,footer,details,.meta a{display:none}
    body{padding-top:12px}main{width:97%}.scene{height:265px}.strip{height:105px}
    </style>
    <script>
    window.addEventListener('load',()=>{
      $('cases').replaceChildren()
      views=[[14910601,'Beside a falling stream',[1480,2700]],[17510301,'Above branching roots',[773,326]]].map(([r,label,xy])=>{
        const c=cards.opening.find(x=>x.r===r)
        document.body.dataset.topic='example'
        return makeView({...c,label,xy,span:895},'G64 G57 G63 G57 G63')
      })
    })
    </script>"""
    with tempfile.NamedTemporaryFile(dir=ROOT,mode='w',suffix='.html') as page, tempfile.TemporaryDirectory(dir=ROOT) as user:
        page.write((ROOT/'index.html').read_text().replace('</body>',snippet+'</body>'));page.flush()
        subprocess.run(['/usr/bin/google-chrome-stable','--headless','--disable-gpu','--disable-background-networking',
              '--no-first-run','--no-default-browser-check','--user-data-dir='+user,'--disk-cache-size=1',
              '--window-size=1060,548','--virtual-time-budget=10000','--hide-scrollbars',
              '--screenshot='+str(ROOT/'example.png'),Path(page.name).as_uri()],env=dict(os.environ,TMPDIR=user),check=True,timeout=60)
if __name__=='__main__':
    if 'example' in sys.argv:example()
    elif 'browser' in sys.argv:
        for w in [1280,425]:
            for i in [0,2,4,6]:chrome(w,i)
    else:sources()

from inventory import *
import tempfile,re,sys
from html.parser import HTMLParser
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k not in ('href','src') or v.startswith('https://'):continue
            path=v.split('#')[0].split('?')[0]
            if path:assert Path(path).exists(),v
            if 'parallel/index.html?lines#' in v:
                n,_,ink,part=v.split('#')[1].split('/')
                assert (n,ink,part) in guides,v
guides={(str(m['scan']),m['ink'],str(m['part'])) for m in load('results/live.tsv')}
for p in ('index.html','findings.html'):
    Links().feed(Path(p).read_text())
for v in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
    if not v.startswith('https://'):assert Path(v.split('#')[0].split('?')[0]).exists(),v
print('Local links and ink numbers verified.',flush=True)
if '--files' in sys.argv:sys.exit(0)
script="""<script>
window.addEventListener('load',async()=>{
try{
 const pics=[...document.querySelectorAll('img')]
 if(pics.some(p=>!p.complete||!p.naturalWidth))throw Error('missing image')
 if(pics.length!==11)throw Error('pictures')
 if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow')
 if(document.querySelectorAll('.pair a small').length!==26)throw Error('guide columns')
 if([...document.querySelectorAll('.pair .symbols')].some(s=>s.scrollWidth>s.clientWidth+1))throw Error('pair width')
 document.title='PASS '+innerWidth+' '+pics.length+' images'
}catch(e){document.title='FAIL '+e.message}
})
</script>"""
with tempfile.TemporaryDirectory(dir=ROOT.parents[1]) as tmp:
    def chrome(*args):
        p=subprocess.run(['/usr/bin/google-chrome-stable','--headless','--disable-background-networking',
                         '--no-first-run','--disable-gpu','--no-default-browser-check','--disable-dev-shm-usage',
                         '--user-data-dir='+tmp,'--virtual-time-budget=10000',*args],env=dict(os.environ,TMPDIR=tmp),
                         capture_output=True,text=True,timeout=60)
        p.check_returncode()
        return p.stdout
    with tempfile.NamedTemporaryFile(dir=ROOT,mode='w',suffix='.html') as pair:
        pair.write((ROOT/'findings.html').read_text().replace('</head>','<style>body{width:98%}main{padding-top:5px}header,.lead,h1,.call,.pair~*{display:none!important}.line h2{font-size:23px}</style></head>'))
        pair.flush()
        chrome('--window-size=1260,386','--hide-scrollbars','--screenshot='+str(ROOT/'pair.png'),Path(pair.name).as_uri())
    chrome('--window-size=1280,950','--screenshot='+str(ROOT/'findings.png'),(ROOT/'findings.html').as_uri())
    chrome('--window-size=1280,1050','--screenshot='+str(ROOT/'revisions.png'),(ROOT/'index.html').as_uri()+'#revised')
    with tempfile.NamedTemporaryFile(dir=ROOT,mode='w',suffix='.html') as page:
        page.write((ROOT/'findings.html').read_text().replace('</body>',script+'</body>'))
        page.flush()
        for width in [1280,500]:
            dom=chrome(f'--window-size={width},850','--dump-dom',Path(page.name).as_uri())
            title=dom.partition('<title>')[2].partition('</title>')[0][:400]
            print(title,flush=True)
            assert title.startswith(f'PASS {width} ')
    # Chrome enforces a minimum outer window width in headless mode.
    from html import escape
    with tempfile.NamedTemporaryFile(dir=ROOT,mode='w',suffix='.html') as page:
        content=(ROOT/'findings.html').read_text().replace('</body>',script.replace('document.title','parent.document.title')+'</body>')
        page.write('<!doctype html><meta charset="utf-8"><title>loading</title><iframe width="375" height="850" srcdoc="'+escape(content,quote=True)+'"></iframe>')
        page.flush()
        dom=chrome('--window-size=700,900','--dump-dom',Path(page.name).as_uri())
        title=dom.partition('<title>')[2].partition('</title>')[0][:400]
        print(title,flush=True)
        assert title.startswith('PASS 375 ')

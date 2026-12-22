"""Check the zodiac guide, captions in the visual book and offline navigation."""
import os,subprocess,re,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
book=here.parents[1]/'parallel'
with tempfile.TemporaryDirectory(dir=here.parents[2]) as user:
    def chrome(url,w=1180,h=880,snap=None):
        output='--screenshot='+str(here/snap) if snap else '--dump-dom'
        args=['/usr/bin/google-chrome-stable','--headless','--disable-background-networking','--no-default-browser-check','--no-first-run','--disable-dev-shm-usage','--disable-gpu','--hide-scrollbars','--user-data-dir='+user,'--virtual-time-budget=120000','--window-size='+str(w)+','+str(h),output,url]
        result=subprocess.run(args,env=dict(os.environ,TMPDIR=user),capture_output=True,text=True,timeout=85,check=True)
        return result.stdout
    def test(root,body,suffix='',w=1180):
        with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root) as page:
            page.write((root/'index.html').read_text().replace('</body>',body+'</body>'));page.flush()
            dom=chrome(Path(page.name).as_uri()+suffix,w)
            title=dom.partition('<title>')[2].partition('</title>')[0][:400]
            print(title,flush=True)
            assert title.startswith('PASS'),title
    script="""<script>
window.addEventListener('load',()=>{
 try{
 if([...document.images].some(m=>!m.naturalWidth))throw Error('Missing photograph')
 if(document.querySelectorAll('#guide figure').length!==12 || document.querySelectorAll('#compare figure').length!==3)throw Error('Counts')
 if(document.documentElement.scrollWidth>innerWidth)throw Error('Overflow')
 document.title='PASS '+innerWidth+' / 12 wheels and 3 passages'
 }catch(e){document.title='Failed '+e.message}
})
</script>"""
    for w in [1100,390]:test(here,script,w=w)
    def photo(name,css,w,h):
        with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
            page.write((here/'index.html').read_text().replace('</head>','<style>body{width:98%;margin:8px auto}'+css+'</style></head>'));page.flush()
            chrome(Path(page.name).as_uri(),w,h,name)
    photo('guide.png','body>*:not(#guide),details,.sub{display:none}#guide{gap:9px}.photo img{height:195px;object-fit:cover}.label{padding:4px 10px}.label img{height:43px}figcaption{padding:4px 10px}',970,870)
    photo('pair.png','body>*:not(#bulls),#bulls>*:not(#compare){display:none}#compare{gap:8px}.under a{color:inherit;text-decoration:none}',1120,327)
    import json
    ms=json.loads((here/'wheels.js').read_text()[13:-2])
    for m in ms:
        assert (here/'../../../images'/m['source']).is_file()
        dom=chrome((book/'index.html').as_uri()+f"#{m['scan']}/0/{m['ink']}")
        assert m['name']+' picture · Later month label · '+m['month'] in dom and 'centres/index.html#f'+m['folio'] in dom,m['folio']
        print('Verified pop-up',m['folio'],flush=True)
    for scan,ink in [(130,130034005),(130,130077004),(125,125004011)]:
        dom=chrome((book/'index.html').as_uri()+f"#{scan}/0/{ink}")
        assert 'Copy ink number '+str(ink) in dom
        print('Verified passage',ink,flush=True)

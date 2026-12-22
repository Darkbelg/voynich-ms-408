"""Exercise the lookup, deep links and original book in temporary offline pages."""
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
const checks=Object.keys(atlas.sites).map(run=>{const img=new Image();img.src='examples/'+run+'.png';return img})
window.addEventListener('load',()=>{
if(checks.some(im=>!im.naturalWidth)){document.title='Failed images';return}
try{
if(document.body.scrollWidth>innerWidth) throw Error('Overflow '+document.body.scrollWidth)
if(document.querySelectorAll('.cell').length!==10) throw Error('Ten signs')
const seen=new Set()
for(const b of $('choose').children){
 b.click()
 for(const firm of [false,true]){
 if($('firm').checked!==firm)$('firm').click()
 const expected=tests.get(b.dataset.test).sites.split(' ').map(id=>atlas.sites[id]).filter(r=>!firm||!r.gaps.includes('possible'))
 if($('gallery').querySelectorAll('figure').length!==expected.length)throw Error('Count '+b.dataset.test)
 const images=[...document.images]
 if(images.some(im=>!im.naturalWidth))throw Error('Missing photograph')
 for(const im of images)seen.add(im.src)
 }
}
if(seen.size!==67)throw Error('Total '+seen.size)
document.title='PASS '+innerWidth+' / 67 photos, 10 signs, 6 tests, 2 filters'
}catch(e){document.title='Failed '+e.message}
})
</script>"""
    for w in [1100,390]:test(here,script,w=w)
    with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
        css='body{width:98%;margin:8px auto}body>*:not(#pair){display:none}#pair{gap:10px}.signs{font-size:23px}.foot{padding:5px 13px}.foot a,figcaption a{text-decoration:none}figcaption{font-size:16px}'
        page.write((here/'index.html').read_text().replace('</head>','<style>'+css+'</style></head>'));page.flush()
        chrome(Path(page.name).as_uri(),1010,338,'comparison.png')
    with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
        css='body{width:98%;margin:7px auto}body>*:not(#spacing),#spacing>*:not(#four){display:none}#spacing{margin:0;padding:0;border:none}#four{gap:9px}#four img{height:166px;object-fit:cover}figcaption{font-size:15px;padding:7px 12px}.line a{text-decoration:none}'
        page.write((here/'index.html').read_text().replace('</head>','<style>'+css+'</style></head>'));page.flush()
        chrome(Path(page.name).as_uri(),960,525,'spacing.png')
    with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
        # Emulate a narrow layout in a same-document frame below Chrome's minimum window width.
        html=(here/'index.html').read_text()
        import html as escape
        page.seek(0)
        page.write('<!doctype html><title>wait</title><iframe width="390" height="800" srcdoc="'+escape.escape(html,quote=True)+'"></iframe><script>window.onload=()=>{const f=document.querySelector("iframe");const b=f.contentDocument.documentElement;document.title="Mobile "+b.scrollWidth+" "+b.clientWidth}</script>');page.truncate();page.flush()
        title=chrome(Path(page.name).as_uri()).partition('<title>')[2].partition('</title>')[0]
        print(title,flush=True)
        assert title=='Mobile 390 390',title
    for scan,ink in [(127,127009013),(130,130228001),(129,129024006),(130,130011001),(152,152004011),(119,119003024),(132,132052001)]:
        dom=chrome((book/'index.html').as_uri()+f"#{scan}/0/{ink}")
        assert 'Copy ink number '+str(ink) in dom
        assert 'Compare the seven shapes with and without a gap' in dom
        print('Verified placement',ink,flush=True)
    for scan,ink in [(128,128005007),(128,128005013),(134,134044001),(134,134045001),(134,134009017),(127,127023006),(130,130154006)]:
        dom=chrome((book/'index.html').as_uri()+f"#{scan}/0/{ink}")
        assert 'Copy ink number '+str(ink) in dom
        assert 'Compare lunar rules across ten signs' in dom
        print('Verified passage',ink,flush=True)

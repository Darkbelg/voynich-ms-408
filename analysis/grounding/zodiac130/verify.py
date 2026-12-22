"""Smoke-test all positions and the book card, then capture the comparison."""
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
 if(document.body.dataset.ready!=='true')throw Error('Missing local plate')
 if([...document.images].some(m=>!m.naturalWidth))throw Error('Missing comparison image')
 if(spaces.length!==90 || spaces.filter(r=>others(r).length).length!==11)throw Error('Counts')
 for(let r of spaces){
    show(r)
    if(document.querySelectorAll('#glyphs a').length!==r[0].groups.split(' ').filter(Boolean).length)throw Error(site(r))
    if(document.documentElement.scrollWidth>innerWidth)throw Error('Overflow at '+site(r))
 }
 $('tabs').children[2].click()
 if(active!==bySeg(99))throw Error('Gemini selection')
 $('matches').querySelector('button').click()
 if(active!==bySeg(70))throw Error('Repeat selection')
 $('next').click(); $('prev').click()
 if(active!==bySeg(70))throw Error('Next/back')
 document.title='PASS '+innerWidth+' / 90 positions'
 }catch(e){document.title='Failed '+e.message}
})
</script>"""
    for w in [1180,500]:test(here,script,w=w)
    test(book,'<script defer src="check.js"></script>','?start=129&end=130#5',980)
    dom=chrome((book/'index.html').as_uri()+'#130/0/130099006')
    assert 'A short right leg descends' in dom and 'Copy ink number 130099006' in dom
    print('Ink link verified',flush=True)
    chrome((here/'index.html').as_uri(),1200,850,'preview.png')
    with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
        page.write((here/'index.html').read_text().replace('</head>','<style>body{width:98%}body>*:not(#repeat),#repeat>*:not(#two){display:none}#repeat{margin-top:9px}#two img{object-fit:cover;height:157px}#two .signs a{font-size:23px}</style></head>'));page.flush()
        chrome(Path(page.name).as_uri(),924,286,'repeat.png')

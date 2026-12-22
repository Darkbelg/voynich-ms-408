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
window.addEventListener('load',()=>{
 try{
 const check=(v,t)=>{if(!v)throw Error(t)}
 check(Object.values(pics).every(p=>p.naturalWidth>0),'photos')
 check(wheels.length===13&&$('summary').children.length===13,'13 rings')
 check($('verdict').textContent.startsWith('8 of 13'),'primary scores')
 let sum=0
 for(let i=0;i<13;i++){
   choose(i);const t=wheels[i],n=t.data.length;sum+=n
   check(n===$('bars').children.length&&n===$('points').children.length,'gap count')
   $('next').click();check(offset===n-1,'rotation')
   $('prev').click();check(offset===0,'reverse rotation')
   $('reverse').click();$('best').click();check($('rank').textContent.startsWith('Rank 1 '),'best reversed')
   $('reset').click();$('best').click();check($('rank').textContent.startsWith('Rank 1 '),'best')
   $('reset').click()
   for(let j=0;j<n;j++){
     $('bars').children[j].click()
     check(slot===j,'wrong caption')
     const r=t.data[j]
     if(r.ink)check($('ink').href.endsWith('/'+r.ink),'ink')
   }
 }
 check(sum===137,'total openings')
 $('unit').value='inks';$('unit').onchange()
 check($('verdict').textContent.startsWith('7 of 13'),'ink results')
 $('unit').value='n';$('unit').onchange()
 choose(11,3);$('alternate').click();check($('ink').textContent.includes('134034001'),'border')
 $('alternate').click();$('goBlank').click();check(w===5&&slot===11&&$('signs').textContent.includes('Open'),'empty')
 check(document.documentElement.scrollWidth<=innerWidth,'overflow')
 document.title='PASS '+innerWidth+' / 137 gaps, both counts, rotation, reverse, frozen inputs'
 }catch(e){document.title='FAIL '+e.message}
})
</script>"""
    for w in [1140,510]:test(here,script,w=w)
    chrome((here/'index.html').as_uri(),1230,990,'preview.png')
    with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
        css='body{margin:8px auto;width:98%}body>*:not(#examples),#examples>*:not(#comparison){display:none}#examples{margin:0;padding:0;border:0}#comparison{gap:9px}#comparison a{text-decoration:none}#comparison figcaption{font-size:23px}'
        page.write((here/'index.html').read_text().replace('</head>','<style>'+css+'</style></head>'));page.flush()
        chrome(Path(page.name).as_uri(),1140,305,'comparison.png')
    with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
        import html
        s=html.escape((here/'index.html').read_text(),quote=True)
        page.write('<!doctype html><title>wait</title><iframe width="390" height="800" srcdoc="'+s+'"></iframe><script>window.onload=()=>{const f=document.querySelector("iframe");const b=f.contentDocument.documentElement;document.title="Mobile "+b.scrollWidth+" "+b.clientWidth}</script>');page.flush()
        title=chrome(Path(page.name).as_uri()).partition('<title>')[2].partition('</title>')[0]
        print(title,flush=True)
        assert title=='Mobile 390 390',title
    for scan,ink,run in [(130,130098001,13009801),(130,130109001,13010901),(130,130107001,13010701),(133,133030001,13303001),(134,134034001,13403401)]:
        dom=chrome((book/'index.html').as_uri()+f"#{scan}/0/{ink}")
        assert 'Copy ink number '+str(ink) in dom
        assert 'dial/index.html#'+str(run) in dom
        print('Verified placement',ink,flush=True)

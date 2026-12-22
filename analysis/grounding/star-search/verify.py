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
            print(title,dom.count('data-ready='),flush=True)
            assert title.startswith('PASS'),title
    script="""<script>
window.addEventListener('load',async()=>{
 try{
 const check=(v,t)=>{if(!v)throw Error(t)}
 check(selected.id==='S28'&&target(results[pos])[0]==='f34r','f34r')
 check(document.documentElement.scrollWidth<=window.innerWidth,'viewport')
 check(catalogRows.length===514&&$('signList').children.length===190,'inventory')
 check($('missing').children.length===43&&$('doubt').children.length===6,'absences')
 check($('changes').children.length===7,'history')
 for(const a of document.querySelectorAll('a[href^="#"]')){if(!a.hash.includes('/'))continue;const [k,v]=a.hash.slice(1).split('/');check(catalog[k][3].some(h=>parseInt(h[1])===Number(v)),'link '+k+' '+v)}
 $('next').click();$('prev').click();check(target(results[pos])[0]==='f34r','pagination')
 selectSite('S28','8201004');check($('mode').value==='8'&&target(results[pos])[0]==='f41v','lost')
 selectSite('S31','7101503');check(results.length===22&&target(results[pos])[0]==='f36r'&&$('note').textContent.includes('[G3]'),'source gap')
 $('section').value='plant';changeSection();check(results.length===7,'plant')
 selectSite('S58','10800501');check(results.length===8&&target(results[pos])[0]==='f54v','one gap')
 selectSite('S30','19301303');check(results.length===1&&$('mode').value==='6','wide space')
 $('firm').click();check(!results.length,'firm')
 $('firm').click();$('find').value='G87 G3 G87 G54';filter();check($('site').children.length>=2,'codes')
 $('find').value='123028001';filter();check(selected.id==='S28','ink')
 $('find').value='Z110';filter();check(!selected.ws.length,'empty')
 $('find').value='xxx';filter();check(!selected,'none')
 $('find').value='';filter()
 selectSite('V40','12800603');check(results.length===1&&target(results[pos])[0]==='f70v1','pair')
 check(document.documentElement.scrollWidth<=window.innerWidth,'pair width')
 await window.paintDone
 check(document.querySelectorAll('canvas[data-ready]').length===2,'images')
 document.title='PASS '+window.innerWidth
 }catch(e){document.title='FAIL '+e.message}
})
</script>"""
    for w in [1180,390]:test(here,script,w=w)
    chrome((here/'index.html').as_uri(),1230,1150,'preview.tmp.png')
    gallery="""<script>
window.addEventListener('load',()=>{
 const pics=Array.from(document.images)
 const pass=pics.length===31&&pics.every(e=>e.complete&&e.naturalWidth>0)
    &&document.querySelectorAll('figure .signs').length===31
    &&document.querySelector('#extra figure .signs').textContent==='●●'
    &&document.querySelector('#side figure .signs').textContent==='✦▼▼◈'
    &&document.querySelector('#ending figure:last-child .codes').textContent==='G9a'
    &&document.documentElement.scrollWidth<=window.innerWidth
 document.title=(pass?'PASS ':'FAIL ')+pics.length+' plate images at '+window.innerWidth
})
</script>"""
    for w in [1180,390]:test(here/'return',gallery,w=w)
    for n,ink in [(123,123031002),(67,67022001),(82,82010011),(128,128006006),(197,197003028),(130,130034002),(200,200002019)]:
        dom=chrome((book/'index.html').as_uri()+f"#{n}/0/{ink}")
        assert 'Copy ink number '+str(ink) in dom
        assert 'grounding/star-search/index.html' in dom
        if ink==197003028:
            assert 'thick scoop turns upward' in dom and 'G9a' in dom
        if ink==130034002: assert 'Two free cups follow' in dom
        if ink==200002019: assert 'dark foot' in dom
        print('Verified placement',ink,flush=True)

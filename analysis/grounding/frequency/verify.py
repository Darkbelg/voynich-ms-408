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
 check(selected.id===22&&$('cards').children.length===4,'first')
 check(catalog.length===1296&&catalog.reduce((a,f)=>a+f.sky,0)===2830,'counts')
 check(document.documentElement.scrollWidth<=window.innerWidth,'viewport')
 for(const [key,n] of Object.entries({match:528,rare:83,firm:21,strict:11,missing:768})){
   $('subset').value=key;filter()
   check($('list').children.length===n,'count '+key)
 }
 document.querySelector('[data-pick="7"]').click()
 check($('total').textContent==='1–6 of 10 locations','extra')
 $('next').click();check($('cards').children.length===4,'page')
 $('extra').click();check($('cards').children.length===3,'regular')
 $('where').value='2';reset();check($('cards').children.length===1,'section')
 $('find').value='123033001';filter();check(selected.id===22,'ink')
 $('firm').click();check($('cards').children.length===3,'firm')
 $('find').value='G87 G3 G5 G87 G63';filter();check($('list').children.length===2,'codes')
 $('find').value='★✦▼▼▷';filter();choose(87);check(selected.rows.length===874,'frequency')
 document.querySelector('[data-pick="22"]').click()
 document.title="Drawing"
 await window.paintDone
 check(document.querySelectorAll('canvas[data-ready]').length===4,'images')
 document.title='PASS '+window.innerWidth
 }catch(e){document.title='FAIL '+e.message}
})
</script>"""
    for w in [1180,390]:test(here,script,w=w)
    chrome((here/'index.html').as_uri(),1230,1250,'preview.tmp.png')
    for n,ink in [(123,123033001),(44,44014001),(46,46010001),(130,130067001)]:
        dom=chrome((book/'index.html').as_uri()+f"#{n}/0/{ink}")
        assert 'Copy ink number '+str(ink) in dom
        assert 'grounding/frequency/index.html' in dom
        print('Verified placement',ink,flush=True)

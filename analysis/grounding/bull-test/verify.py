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
 if([...document.images].some(m=>!m.naturalWidth))throw Error('Missing photograph')
 if(records.length!==381||document.querySelectorAll('#examples figure').length!==4)throw Error('Counts')
 document.querySelector('details').open=true
 if(document.documentElement.scrollWidth>innerWidth)throw Error('Overflow')
 for(const [sym,len,strict] of [['a',344,132],['b',37,14],['c',8,2]]){
   $(sym).click()
   const seen=new Set()
   while(true){
     for(const image of document.querySelectorAll('#gallery img'))seen.add(image.src)
     if($('next').disabled)break
     $('next').click()
   }
   if(seen.size!==len)throw Error('Page count')
   $('strict').click()
   if(!$('total').textContent.includes('of '+strict+' matches'))throw Error('Strict filter')
   $('strict').click()
 }
 $('b').click();$('area').value=4;$('area').onchange()
 if($('gallery').children.length)throw Error('Body section')
 $('a').click()
 if(!$('total').textContent.includes('of 40 matches'))throw Error('Body section A')
 document.title='PASS '+innerWidth+' / 389 photographs and both filters'
 }catch(e){document.title='Failed '+e.message}
})
</script>"""
    for w in [1110,500]:test(here,script,w=w)
    with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
        css='body{width:98%;margin:8px auto}body>*:not(#examples){display:none}#examples{gap:9px}.signs{font-size:23px}.meta{justify-content:center}figcaption a{text-decoration:none}#examples img{height:165px;object-fit:cover}'
        page.write((here/'index.html').read_text().replace('</head>','<style>'+css+'</style></head>'));page.flush()
        chrome(Path(page.name).as_uri(),1010,585,'comparison.png')
    for scan,ink in [(130,130034005),(130,130077004),(125,125004011),(48,48002021),(48,48002026)]:
        dom=chrome((book/'index.html').as_uri()+f"#{scan}/0/{ink}")
        assert 'Copy ink number '+str(ink) in dom
        assert 'Compare the two bulls, f69r and f24v' in dom
        print('Verified passage',ink,flush=True)

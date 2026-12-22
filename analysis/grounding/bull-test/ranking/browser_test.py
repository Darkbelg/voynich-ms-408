"""Offline DOM and layout smoke tests with temporary pages beside index.html."""
from pathlib import Path
import tempfile, subprocess, re, os
here=Path(__file__).parent.resolve()
test="""<script>
window.addEventListener('load',()=>{
 try {
   const target=Number(location.search.slice(1));
   document.body.style.width=target+'px';
   const check=(test,why)=>{if(!test)throw Error(why)}
   const choices=[...document.querySelectorAll('#matrix button')]
   check(choices.length===100,'matrix')
   check(document.querySelectorAll('#single button').length===10,'terms')
   check(document.querySelectorAll('#mainPair img').length===3,'top')
   check([...document.querySelectorAll('#mainPair img')].every(i=>i.naturalWidth>0),'image')
   for(const button of choices){
     button.click();
     const m=pair(button.dataset.a,button.dataset.b);
     check($('#a').value===m.A && $('#b').value===m.B,'pick')
     check($('#standing').innerText.startsWith(m.errors+' mismatches'),'score')
     check($('#examples').children.length===8,'key')
     check($('#examples .words').innerText.includes('B · '+m.B),'substitution')
     check(root.scrollWidth<=target,'pair overflow')
   }
   for (const q of document.querySelectorAll('#single button')){
     q.click()
     check($('#a').value==='' && $('#b').value===q.dataset.b,'single assignment')
   }
   choose('favourable','planting')
   check($('#source').innerText.includes('H54b'),'citation')
   $('#reverse').click()
   check($('#a').value==='planting'&&$('#b').value==='favourable','reverse')
   $('#solo').click()
   check($('#a').value===''&&$('#b').value==='favourable','solo')
   for(const [k,n] of Object.entries({B:36,A:344,firm:14,plant:28,bands:17,key:8})){
     $('#scope').value=k;$('#scope').dispatchEvent(new Event('change'))
     check($('#examples').children.length===n,'locations '+k)
     check(root.scrollWidth<=target,'overflow '+k)
   }
   document.title='PASS '+target
 } catch(err){document.title='FAIL '+err.message}
});
</script>"""
with tempfile.TemporaryDirectory() as work:
    def chrome(file,width,snap=None):
        opts=['--screenshot='+snap] if snap else ['--dump-dom']
        url=file.as_uri()+('' if snap else '?'+str(width))
        result=subprocess.run(['/usr/bin/google-chrome-stable','--headless','--disable-background-networking','--no-default-browser-check','--no-first-run','--disable-dev-shm-usage','--disable-gpu','--hide-scrollbars','--user-data-dir='+work,'--virtual-time-budget=9000',f'--window-size={width},1250',*opts,url],capture_output=True,timeout=60)
        if result.returncode:raise SystemExit(result.stderr.decode()[-1500:])
        if not snap:
            title=re.search('<title>(.*?)</title>',result.stdout.decode()).group(1)
            print(title,flush=True)
            assert title.startswith('PASS')
    with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=here) as page:
        page.write((here/'index.html').read_text().replace('</html>',test+'</html>'))
        page.flush()
        for w in [1100,390,320]:chrome(Path(page.name),w)
    for w in [1100,390]:chrome(here/'index.html',w,f'/tmp/voynich-bull-ranking-{w}.png')

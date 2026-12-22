"""Offline gallery smoke checks at both screen sizes. Does not modify the gallery."""
from pathlib import Path
import tempfile,subprocess,re
root=Path(__file__).parent.resolve()
test="""<script>
window.addEventListener("load",()=>{
 try{
 const w=Number(location.search.slice(1));document.body.style.width=w+'px';
 const check=(v,s)=>{if(!v)throw Error(s)};
 const fitting=()=>{check(document.querySelector('main').scrollWidth<=w,'overflow '+w)};
 const pick=(k,s)=>{$(k).value=s;$(k).onchange()};
 const counts=(a,b)=>{check($('counts').textContent.includes(a)&&$('counts').textContent.includes(b),'counts '+$('counts').textContent)};
 check([...document.images].every(p=>p.naturalWidth),'missing picture');
 counts('115 / 277','57 / 224'); fitting();
 $('right').click();counts('138 / 332','63 / 253');
 $('right').click();pick('sample','extraA');counts('96 / 235','52 / 234');
 $('firm').click();counts('38 / 85','11 / 89');
 $('firm').click();pick('sample','extraB');counts('14 / 27','11 / 23');
 pick('sample','B');counts('17 / 30','11 / 23');
 pick('sample','all');pick('prefix','all');$('right').click();check($('status').textContent.includes('1708'),'full');
 $('next').click();check($('status').textContent.startsWith('9–'),'next');
 $('prev').click();check($('status').textContent.startsWith('1–'),'prev');
 pick('tip','-');check($('status').textContent.endsWith('37'),'disagree');
 pick('folio','f107r');pick('tip','');fitting();
 $('reset').click();counts('115 / 277','57 / 224');
 for(const d of document.querySelectorAll('details'))d.open=true;
 fitting();
 for(let i=0;i<15;i++){$('again').click();fitting()}
 check($('jump').value==='10'&&$('pairbox').innerText.includes('191034032'),'repeats');
 document.title='PASS '+w;
 }catch(e){document.title='FAIL '+e.message}
});
</script>"""
with tempfile.TemporaryDirectory() as work,tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=root) as page:
 page.write((root/'index.html').read_text().replace('</html>',test+'</html>'));page.flush()
 for width in [1050,390,320]:
  args=['/usr/bin/google-chrome-stable','--headless','--disable-background-networking','--no-default-browser-check','--no-first-run','--disable-dev-shm-usage','--disable-gpu','--hide-scrollbars','--user-data-dir='+work,'--virtual-time-budget=3000',f'--window-size={width},1050']
  result=subprocess.run(args+['--dump-dom',Path(page.name).as_uri()+'?'+str(width)],capture_output=True,timeout=60)
  if result.returncode:raise SystemExit(result.stderr.decode()[-800:])
  title=re.search('<title>(.*?)</title>',result.stdout.decode()).group(1)
  print(title,flush=True)
  assert title.startswith('PASS')
  if width==1050:subprocess.run(args+['--screenshot=/tmp/ms408-leftloop.png',(root/'index.html').as_uri()],check=True,capture_output=True,timeout=60)

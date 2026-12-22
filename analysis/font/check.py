"""Check rendered glyph coverage, offline sources and the typeset editing controls."""
from pathlib import Path
import argparse, csv, hashlib, re, base64, tempfile, subprocess
from PIL import ImageFont
P=Path(__file__).resolve().parent
def read(p):
    with open(P/p) as f:return list(csv.DictReader(f,delimiter='\t'))
codes={r['code']:r['symbol'] for r in read('../parallel/groups.tsv') if r['symbol']}
expected=set(codes.values())|set('◬₁₂⚀⚁⚂')
assert len(codes)==34
def chars(text):
    return {chr(i) for lo,hi in re.findall(r'([0-9a-f]+)(?:-([0-9a-f]+))?',text.lower()) for i in range(int(lo,16),int(hi or lo,16)+1)}
font=P/'MS408Forms.ttf'
assert chars(subprocess.check_output(['fc-query','-f','%{charset}',font],text=True))==expected|{' '}
assert chars((P/'forms.css').read_text().split('unicode-range:')[1].split(';')[0])==expected
f=ImageFont.truetype(str(font),128)
for base in '■△◬◣◤':
    forms=[base+d for d in ('','₁','₂')]
    assert len({f.getlength(k) for k in forms})==1
    assert len({bytes(f.getmask(k)) for k in forms})==3
assert len({(f.getbbox(k),bytes(f.getmask(k))) for k in expected})==len(expected)
refs=read('references.tsv')
assert {s['code'] for s in refs}==set(codes)|{'G7b'}
for path,digest in {(P/r['file'],r['sha256']) for r in refs}:
    with open(path,'rb') as stream:assert hashlib.file_digest(stream,'sha256').hexdigest()==digest
for page in ('../dictionary/10-review/visual/symbols/index.html',):
    text=(P/page).read_text()
    assert base64.b64encode(font.read_bytes()).decode() in text
print('Verified all assigned signs, 10 tip substitutions, reference photos and the embedded gallery font.')
def browser(chrome):
    html=(P/'index.html').read_text().replace('</html>', '''<script>
window.onload=async()=>{
 const check=(v,m)=>{if(!v)throw Error(m)};
 try {
  await document.fonts.ready;
  check((await document.fonts.load('60px "MS 408 Forms"','◢■₁')).length,'font');
  check(Array.from(document.images).every(i=>i.complete&&i.naturalWidth),'photos');
  check(document.documentElement.scrollWidth<=innerWidth,'overflow');
  const keys=Array.from(document.querySelectorAll('button[data-key]'));
  check(keys.length===35,'key count');
  $('clear').click();
  for(const key of keys)key.click();
  check(input.value===keys.map(k=>k.dataset.key).join(''),'insert');
  $('clear').click();keys[2].click();$('loop').click();check(input.value==='■₂','loop');
  $('bare').click();check(input.value==='■₁','bare');
  $('restore').click();check(input.value===document.querySelector('.line').textContent,'restore');
  document.title='PASS';
 }catch(e){document.title='FAIL '+e}
}
</script></html>''')
    with tempfile.NamedTemporaryFile(mode='w',suffix='.html',dir=P) as tmp:
        tmp.write(html);tmp.flush()
        for w in [390,950]:
            with tempfile.TemporaryDirectory() as profile:
                report=subprocess.run([chrome,'--headless','--disable-gpu','--no-first-run','--disable-background-networking','--user-data-dir='+profile,'--window-size='+str(w)+',1300','--virtual-time-budget=5000','--dump-dom',Path(tmp.name).as_uri()],check=True,stdout=subprocess.PIPE,text=True,timeout=60)
                title=report.stdout.partition('<title>')[2].partition('</title>')[0]
                assert title=='PASS',title
                print('Passed browser checks at',w)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--browser')
    args=parser.parse_args()
    if args.browser:browser(args.browser)

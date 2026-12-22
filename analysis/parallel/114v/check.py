"""Cross-check the 41 lines against its sources and optionally exercise the viewer."""
import csv
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
raw = (here.parent/'data/202.js').read_text().removeprefix('receive(202,').removesuffix(');\n')
boxes = {str(r[0]):r for r in json.loads(raw)}
with (here/'runs.tsv').open() as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
assert len(rows) == 358
assert [i for r in rows for i in r['ink'].split()] == list(boxes) and len(boxes)==1653
lines = (here/'transcription.txt').read_text().splitlines()
assert len(lines)==41 and sum(line.count('·') for line in lines)==308
assert lines[0].count('?')==1 and lines[0].count('[')==2 and lines[0].count('·')==8
assert sum(line.count('?') for line in lines)==5
for n, line in enumerate(lines, 1):
    assert line.split()[0]==f'{n:02}'
    assert len(line.split())-1==sum(r['line']==str(n) for r in rows)
with (here/'decisions.tsv').open() as f:
    decisions = {r['ink']:r for r in csv.DictReader(f, delimiter='\t')}
members = {r['foot'] for r in decisions.values() if r['foot']}
assert not members.intersection(decisions)
targets = {i for i,r in boxes.items() if r[3]=='?' and r[2]!='Group 13'
           and (int(i)>=202002000 or i=='202001023')}
assert len(targets)==140 and targets <= decisions.keys()|members
checked = set()
for n in range(1,8):
    def ids(name):
        with (here/'readers'/name).open() as f:
            return [r['ink'] for r in csv.DictReader(f,delimiter='\t')]
    observed=ids(f'raw{n}.tsv')
    assert observed == ids(f'read{n}.tsv') and len(observed)==len(set(observed))
    if n<=5:
        assert observed == ids(f'opus/raw{n}.txt') and not checked.intersection(observed)
        checked.update(observed)
    else:
        assert set(observed) <= checked
assert checked==targets
secondary = {r['foot']:r for r in decisions.values() if r['foot']}
outcomes = Counter()
for ink in targets:
    value = (decisions.get(ink) or secondary[ink])['reading']
    outcomes['open' if value=='?' else 'tentative' if '[' in value else 'working'] += 1
assert outcomes == {'open':5, 'tentative':42, 'working':93}

for row, reading in zip(rows, [v for line in lines for v in line.split()[1:]], strict=True):
    assert reading == row['reading'] + ('·' if row['after']=='possible' else '')
    ids = row['ink'].split()
    assert all(str(boxes[i][1])==row['run'] for i in ids)
    l,t,r,b = zip(*(boxes[i][5:9] for i in ids))
    assert [min(l),min(t),max(r),max(b)] == list(map(int,row['box'].split()))
for path in [*here.rglob('*.md'), here/'index.html']:
    for href in re.findall(r'(?:\]\(|(?:href|src)=")([^")]+)',path.read_text()):
        if '#' in href and (path.parent / href.split('#')[0]).resolve() == here/'index.html':
            assert href.split('#')[-1] in {row['run'] for row in rows}, href
        if not href.startswith(('https:', '#')):
            assert (path.parent / href.split('#')[0]).exists(), href
print('Checked 358 runs, 1,653 original ink numbers, 140 reviewed locations, 308 doubtful breaks and local references')

if len(sys.argv)>1:
    script = """<script>
    window.addEventListener('load',async()=>{
      try {
        const check=(v,name)=>{if(!v) throw Error(name)}
        const faces=await document.fonts.load('28px "MS 408 Forms"','■')
        const usesForms=el=>getComputedStyle(el).fontFamily.startsWith('"MS 408 Forms"')
        check(faces.length && usesForms(current) && usesForms(get('reading')),'study font')
        check(!usesForms(document.querySelector('.star')),'margin star')
        check(links.size===358 && photo.naturalWidth===2671 && photo.naturalHeight===3697,'scan')
        check(get('reading').textContent==='◆▲★✦□◈','hook')
        for(const [i,[num,id,text]] of runs.entries()){
          // Exercise half the hash changes per visit, below Chrome's navigation limit.
          if ((i % 2) !== Number(location.search.slice(1))) continue
          history.replaceState(null,'','#'+id)
          select()
          check(current===links.get(id) && get('reading').textContent===text,'selection '+id)
          check(get('prev').disabled===(i===0) && get('next').disabled===(i===runs.length-1),'navigation '+id)
          check(get('parts').hidden===!crossings[id],'guides '+id)
          if(crossings[id]) {
            check(get('parts').children.length===4,'guides')
            for(const b of get('parts').children) b.click()
          }
        }
        check(document.documentElement.scrollWidth<=innerWidth,'overflow')
        document.title='PASS '+innerWidth
      }catch(e){document.title='FAIL '+e.message}
    })
    </script>"""
    html = (here/'index.html').read_text().replace('</html>',script+'</html>')
    with tempfile.NamedTemporaryFile(dir=here, suffix='.html',mode='w') as f:
        f.write(html)
        f.flush()
        for size, batch in [(size, i) for size in ('1280,950','500,844') for i in (0,1)]:
            with tempfile.TemporaryDirectory() as profile:
                result = subprocess.run([sys.argv[1],'--headless','--disable-gpu','--no-first-run',
                    '--disable-background-networking','--no-default-browser-check','--user-data-dir='+profile,
                    '--window-size='+size,'--virtual-time-budget=5000','--dump-dom',Path(f.name).as_uri()+'?'+str(batch)],
                    check=True, stdout=subprocess.PIPE, text=True, timeout=35)
                title = result.stdout.partition('<title>')[2].partition('</title>')[0]
                assert title.startswith('PASS'),title
                print(title, "batch", batch)

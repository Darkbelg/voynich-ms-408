"""Audit the local reading, including the correspondence of displayed runs with their ink."""
import csv
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from transcribe import HERE, saved

locations = {str(r[0]):r for r in saved('data/203.js', 'receive(203,', ');')}
with (HERE / 'runs.tsv').open() as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
lines = (HERE / 'transcription.txt').read_text().splitlines()
seen = set()
assert len(lines) == 45 and len(rows) == 450
assert next(r['reading'] for r in rows if r['run']=='20301411') == '[✦][◈]'
assert next(r['reading'] for r in rows if r['run']=='20301911') == '◈✦▽'
for run, suffix, code in [('20301110','●▼▼▷','G9a'), ('20303601','●▼▼[▷]','G9b')]:
    row = next(r for r in rows if r['run']==run)
    assert row['reading'].endswith(suffix) and code in row['note']
for i, line in enumerate(lines, 1):
    groups = [r for r in rows if int(r['line']) == i]
    assert line.split()[0] == f'{i:02}'
    for word, r in zip(line.split()[1:], groups, strict=True):
        assert word.rstrip('·^') == r['reading']
        assert ('^' in word) == r['after'].endswith('^')
        assert ('·' in word) == r['after'].startswith('possible')
        ids = r['ink'].split()
        assert not seen.intersection(ids)
        seen.update(ids)
        boxes = []
        for n in ids:
            mark = locations[n]
            assert mark[1] == int(r['run'])
            boxes.append(mark[5:9])
        x, y, u, v = zip(*boxes)
        assert [min(x),min(y),max(u),max(v)] == list(map(int,r['box'].split())), r
assert set(locations) - seen == {'203901001','203901002','203901003'}
run_ids = {row['run'] for row in rows}
for path in [*HERE.rglob('*.md'), HERE / 'index.html']:
    for href in re.findall(r'(?:\]\(|(?:href|src)=")([^")]+)',path.read_text()):
        if href.startswith(('index.html#', '#')):
            assert href.split('#')[-1] in run_ids, (path,href)
        if not href.startswith(('https:', '#')):
            assert (path.parent / href.split('#')[0]).exists(), (path,href)
print('Checked 45 lines, 450 run boxes,',len(seen),'ink locations and local references')

if len(sys.argv) > 1:
    script = """<script>
    window.addEventListener('load',async()=>{
      try {
        const check=(b,msg)=>{if(!b)throw Error(msg)}
        const faces=await document.fonts.load('28px "MS 408 Forms"','■')
        const usesForms=el=>getComputedStyle(el).fontFamily.startsWith('"MS 408 Forms"')
        check(faces.length && usesForms(current) && usesForms(get('reading')),'study font')
        check(!usesForms(document.querySelector('.star')),'margin star')
        check(links.size===450 && document.querySelectorAll('.line').length===45,'lines')
        check(document.querySelectorAll('.star').length===13,'stars')
        check(photo.naturalWidth===2584 && photo.naturalHeight===3786,'photo')
        check(Object.keys(crossings).length===11,'crossings')
        for(const id of Object.keys(crossings)) {
          history.replaceState(null,'','#'+id)
          select()
          check(!get('parts').hidden && get('parts').children.length===4,'guides '+id)
          const ret=['20301310','20303511'].includes(id)
          const labels=Array.from(get('parts').children,b=>b.textContent)
          check(labels[1]===(ret?'◤ G6':'◣ G4') &&
            labels[2]===(ret?'△ G7':'■ G3') && labels[3]==='◆ G2 Bare','parts '+id)
          check(get('reading').textContent.includes(ret?'◤':'◣'),'crossing sign '+id)
          for(const button of get('parts').children) {
            button.click()
            check(button.getAttribute('aria-pressed')==='true','outline '+id)
          }
        }
        for(const [id,txt] of [[20303710,'△◆●✦◈'],[6,'▲◈▲▼▼◈'],[20304008,'✦▼▼◈'],[20304505,'◆▲□◈'],[20300901,'★?●★✦▼▼▷']]) {
          history.replaceState(null,'','#'+id)
          select()
          check(current===links.get(id) && get('reading').textContent===txt,'selection '+id)
          check(get('parts').hidden,'previous guides '+id)
          const b=current.getBoundingClientRect()
          check(b.top>=get('inspect').getBoundingClientRect().bottom && b.bottom<=innerHeight,'visibility '+id+' '+b.top)
          check(document.elementFromPoint(b.x+5,b.y+5)===current,'obscured '+id)
        }
        check(document.documentElement.scrollWidth<=innerWidth,'overflow')
        document.title='PASS '+innerWidth
      }catch(e){document.title='FAIL '+e.message}
    })
    </script>"""
    html = (HERE/'index.html').read_text().replace('</html>',script+'</html>')
    with tempfile.NamedTemporaryFile(dir=HERE,suffix='.html',mode='w') as tmp:
        tmp.write(html)
        tmp.flush()
        for size in ['1280,950','390,844']:
            with tempfile.TemporaryDirectory() as profile:
                result = subprocess.run([sys.argv[1],'--headless','--disable-gpu','--no-first-run',
                    '--disable-background-networking','--no-default-browser-check','--user-data-dir='+profile,
                    '--window-size='+size,'--virtual-time-budget=5000','--dump-dom',Path(tmp.name).as_uri()],
                    check=True,stdout=subprocess.PIPE,text=True,timeout=35)
                title = result.stdout.partition('<title>')[2].partition('</title>')[0]
                assert title.startswith('PASS'),title
                print(title)

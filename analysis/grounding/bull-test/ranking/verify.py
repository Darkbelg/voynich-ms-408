"""Cross-check the archived trial against the independent records, without rebuilding."""
from collections import Counter
import hashlib, json, math, re, subprocess
from itertools import product, combinations
from urllib.parse import unquote
from trials import A, B, here, base, rows, allrows, byid, known, bands, glosses, families, hist

def table(name, size=None):
    data = list(rows(here/(name+'.tsv')))
    if size is not None:
        assert len(data)==size, (name,len(data))
    return data

def local(folder, link):
    if link.startswith(('http:', 'https:', '#')):
        return
    path = folder / unquote(link.split('#')[0])
    assert path.is_file() and path.stat().st_size>0, str(path)
    return path

def subsets(words):
    return {t for n in range(1,len(words)+1) for t in combinations(words,n)}

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

for line in (here/'qualities/inputs.sha256').read_text().splitlines():
    sha, rel = line.split()
    assert digest(here/'qualities'/rel)==sha, rel
assert digest(here/'runs.tsv')=='093a980c2cc6f64248ad4cc2bf594e797417d52dd64f61b95c387ea2ecebd7e7'
projection = subprocess.check_output(['node', base/'display.cjs',*map(str,range(1,214))])
assert hashlib.sha256(projection).hexdigest()==(here/'projection.sha256').read_text().split()[0]
assert len(allrows)==len(byid)==39494 and len(known)==37347
assert len(bands)==998 and sum(r['use']=='1' for r in bands)==883
sites={r['run']:('A' if r['signs']==A else 'B') for r in known if r['signs'] in (A,B)}
assert Counter(sites.values())=={'A':344,'B':36}
assert Counter(k for i,k in sites.items() if byid[i]['firm']=='1')=={'A':132,'B':14}
photos={r['order']:r for r in rows(base/'sources.tsv')}
windows=table('windows',380)
assert {w['run'] for w in windows}==set(sites)
for w in windows:
    assert all(w[k]==v for k,v in byid[w['run']].items())
    assert w['slot']==sites[w['run']]
    ids=w['ids'].split()
    assert len(ids)==5 and ids[2]==w['run'] and all(i=='-' or i in byid for i in ids)
    assert w['codes'].split()==[sites.get(i, '-' if i=='-' else '?') for i in ids]
    assert local(here,w['photo']).read_bytes()[:2]==b'\xff\xd8'
    x,y,a,b=map(int,w['box'].split())
    src=photos[w['scan']]
    assert 0<=x<a<=int(src['width']) and 0<=y<b<=int(src['height'])
for scan in ('48','55','125','126','130','131'):
    src=photos[scan]
    assert digest(base/src['file'])==src['sha256'],scan
links=table('adjacent',19)
assert Counter(r['pattern'] for r in links)=={'AA':15,'AB':3,'BB':1}
assert {r['panel'] for r in links if r['pattern']=='AB'}=={'f69r','f71v','f72r1'}
assert all(r['firm']=='0' for r in links if r['pattern']=='AB')
assert {(r['first'],r['second']) for r in links}=={(w['run'],w['ids'].split()[3]) for w in windows if w['ids'].split()[3] in sites}
print('PASS  Source hashes, 39,494 groups, 380 locations, photographs and all adjacent pairs')

sub=table('substitutions',120)
assert {(r['A'],r['B']) for r in sub}==set(product(['']+glosses,repeat=2))-{('','')}
for trial in sub:
    assert set(trial)=={'A','B'}|{i for i,k in sites.items() if k=='B'}
    for w in windows:
        if w['slot']=='B':
            words=['|' if i=='-' else (trial[sites[i]] or '·') if i in sites else '·' for i in w['ids'].split()]
            assert trial[w['run']]==' '.join(words)
single=table('singles',20)
pairs=table('pairs',100)
scores={(r['slot'],r['term']):int(r['errors']) for r in single}
assert set(scores)==set(product('AB',glosses))
assert [scores['B',g] for g in glosses]==[0,0,0,0,9,5,1,4,4,0]
assert {r['term'] for r in single if r['slot']=='A' and r['rank']=='1'}=={'favourable'}
for r in table('sensitivity',228):
    actual=set(r['found'].split())-{'Taurus'}
    predicted=set(r['expect'].split())-{'Taurus'}
    if r['scope']!='all nine':
        for s in (actual,predicted):s.difference_update({'Gemini','Libra'})
    assert int(r['errors'])==len(actual^predicted)
    assert int(r['hits'])==len(actual&predicted)
    for i in r['locations'].split():
        if r['bands']=='embedded':
            assert byid[i]['use']=='1' and {'A':A,'B':B}[r['slot']] in byid[i]['signs']
        else:
            assert sites[i]==r['slot']
assert {(r['A'],r['B']) for r in pairs}==set(product(glosses,repeat=2))
for r in pairs:
    assert int(r['errors'])==scores['A',r['A']]+scores['B',r['B']]
    assert int(r['rank'])==1+sum(int(t['errors'])<int(r['errors']) for t in pairs)
    assert r['AB_other_subjects']=='0'
assert len([r for r in pairs if r['rank']=='1'])==5
assert [(r['A'],r['B'],r['in_order']) for r in pairs if r['rank']=='1' and r['in_order']]==[('favourable','planting','H54b')]
assert {(r['A'],r['B']) for r in table('seven-rows',49)}==set(product(families[:-1],repeat=2))
assert {tuple(r['rows'].split(' + ')) for r in table('original-sets',127)}==subsets(families[:-1])
sets=table('sets',1023)
assert {tuple(r['terms'].split(' + ')) for r in sets}==subsets(glosses)
lengths=table('lengths',10)
assert sum(int(r['orders']) for r in lengths)==9864100
assert [int(r['direct']) for r in lengths]==[9,18,7,1,0,0,0,0,0,0]
for r in lengths:
    n=int(r['length'])
    assert int(r['orders'])==math.perm(10,n)==sum(int(r[s]) for s in ('direct','with_skips','other'))
assert [(r['length'],r['B_position'],r['shared']) for r in table('extensions',54) if int(r['both_bulls'])]==[('2','2',A+' '+B)]
print('PASS  4,320 substitutions, single and pair scores, all subsets, order counts and shared extensions')

assert [(r['as_close_or_closer'],r['total']) for r in table('reassign',40) if r['rule']=='all' and r['term']=='favourable']==[('9792','40320')]
assert {r['signs'] for r in table('bull-groups',15) if r['bulls_only']=='1'}=={B,'▲■●▲◈✦◈'}
plants={k:{w['panel'] for w in windows if w['section']=='plant' and w['slot']==k} for k in 'AB'}
assert (len(plants['A']),len(plants['B']),len(plants['A']&plants['B']))==(50,23,15)
assert any((r['sample'],r['matching'],r['observed'],r['expected'])==('all','region+length','15','9.269') for r in table('overlap'))
assert {r['rule']:int(r['zeros']) for r in table('within-panel',2) if r['observed']=='0'}=={'segment':4796,'adjacent':15728}
table('qualities/comparisons',72)
assert Counter(r['scope'] for r in hist)==dict(direct=19,context=4,control=9)
for r in hist:local(here/'history',r['offline'])
print('PASS  Reassignments, competing forms, plant overlap, historical and quality comparisons')

for f in here.rglob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',f.read_text()):local(f.parent,path)
for path in re.findall(r'(?:href|src)="([^"]+)"',(here/'index.html').read_text()):local(here,path)
app=json.loads((here/'results.js').read_text().split(' = ',1)[1].strip().rstrip(';'))
assert app['terms']==glosses and app['singles']==single and app['pairs']==pairs
assert len(app['windows'])==len(windows)
assert app['sources']==[dict(r,offline='history/'+r['offline']) for r in hist]
for obj,w in zip(app['windows'],windows):
    assert all(obj[k]==v for k,v in w.items())
    for k in ('local','link','detail'):
        if k in obj:local(here,obj[k])
    assert obj['yale']==photos[w['scan']]['yale_original_url']
print('PASS  Offline report links, viewer inputs, image references and source records')

"""Rebuild complete runs and mapped rows. Keep missing and uncertain ink in place."""
from inventory import *
from collections import Counter,defaultdict
from dataclasses import dataclass
folds={int(d['scan']):int(d['component']) for d in read('design/folds.tsv')}
layout=json.loads(Path('../parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
stars={(int(d['scan']),int(d['row'])):d for d in read('../blocks/tests/lines.tsv')}
symbols={m['code']:m['symbol'] for m in read('../parallel/groups.tsv')}
def shown(seq):return ''.join(symbols.get(c,c) for c in seq)
def mask():
    prior={id for d in read('../alternation/cups/recheck/results/verdicts.tsv') if d['action']=='open' for id in d['ids'].split()}
    accepted={d['site'] for d in read('results/verdicts.tsv') if d['outcome']=='revised'}
    obs=read('results/observations.tsv')
    clear={d['site'] for d in obs if d['case']=='support'} | accepted
    # Until paired review finishes, mask unreviewed as well as disputed ink.
    dubious={id for d in read('design/sites.tsv') if d['site'] not in clear for id in d['ids'].split()}
    return prior|dubious
@dataclass(slots=True)
class Mark:
    id:str
    part:int
    c:str
    l:int
    r:int
    y:int
    @property
    def ref(self):
        return self.id+('.'+str(self.part) if self.part!=1 else '')
def source(edition):
    if edition=='pre':
        original=load('../alternation/cups/results/start.tsv')
        old=load('../alternation/design/pre-division-195.tsv')
        return [r for r in original if r['scan']<195]+old+[r for r in original if r['scan']>195]
    if edition=='guided':return load()
    return load('results/live.tsv')
def capture():
    subprocess.run(['sha256sum','-c','--quiet','design/tests.sha256'],check=True)
    Path('results/live.tsv').write_bytes(emitted())
    q=read('../parallel/review/queue.tsv'); before=read('design/queue-before.tsv')
    assert all(all(x[k]==y[k] for k in x if k!='first_pass') for x,y in zip(q,before,strict=True))
    print('Question identities, classifications and coordinates agree.',sum(x!=y for x,y in zip(q,before)),'screening flags changed.')
def corpus(ed='live'):
    runs=defaultdict(list)
    exclude=mask() if ed=='strict' else set()
    for r in source(ed):
        code='?' if r['tentative'] or r['feature'] or r['ink'] in exclude else r['code']
        m=Mark(r['ink'],r['part'],code,r['left'],r['right'],r['top'])
        runs[r['scan'],int(r['run'])].append(m)
    lines={}
    seen=set()
    for scan,page in layout.items():
        n=int(scan)
        for k,words in page['rows'].items():
            ms=[]
            for w in words:
                assert (n,w) not in seen
                seen.add((n,w))
                ms.extend(runs.get((n,w),[]))
            if ms:lines[n,int(k)]=ms
    assert set(stars)<=lines.keys()
    return dict(runs),lines
def codes(ms):return tuple(m.c for m in ms)
def collapse(seq):
    return tuple(k for c in seq for k in (('G296','G296') if c=='G2' else (c,)))
if __name__=='__main__':
    capture()
    for ed in ['pre','guided','live','strict']:
        a,b=corpus(ed)
        print(ed,len(a),sum(map(len,a.values())),len(b),sum(map(len,b.values())),Counter(m.c for v in b.values() for m in v).most_common(3))

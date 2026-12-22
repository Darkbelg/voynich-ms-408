"""Cross-check the six focal windows and original Yale metadata against local files."""
from audit import *
from hashlib import sha256
from sensitivity import distance
import re
pick=[88012005,178017032,34013006,93007012,53012003,178011004]
pp=c.pages()
def chosen(mode):
    return {w.id:w for w in windows(pp,mode) if w.id in pick}
index,trial=chosen('index'),chosen('trial')
assert set(index)==set(trial)==set(pick)
locations={int(r['ink']):r for r in c.rows(c.VIS/'locations.tsv') if r['ink'].isdigit() and int(r['ink']) in {m.ink for w in index.values() for g in w.marks for m in g}}
ids={m.word for w in index.values() for g in w.marks for m in g}
runs={int(r['word']):r for r in c.rows(c.VIS/'words.tsv') if int(r['word']) in ids}
held={r['ink'] for r in c.rows(c.VIS/'held.tsv')}
key={r['code'] for r in c.rows(c.VIS/'key.tsv')}
evidence={int(r['id']):r for name in ['evidence','extra-evidence'] for r in c.rows(D/(name+'.tsv'))}
result=[]
for k in pick:
    x,y=index[k],trial[k]
    assert x.evidence()['ink']==y.evidence()['ink']==evidence[k]['ink']
    for group in x.marks:
        ref=runs[group[0].word]
        assert list(map(int,ref['ink'].split()))==[m.ink for m in group]
        for m in group:
            row=locations[m.ink]
            assert m.base==row['code'] and m.base in key and str(m.ink) not in held
            assert row['box']==' '.join(map(str,m.box))
            assert row['tentative']=='0' and m.certain
        result.append(dict(window=k,folio=x.evidence()['folio'],word=ref['word'],ink=ref['ink'],box=ref['box'],
                           before=ref['before'],after=ref['after'],trial_same=1,status=ref['status'],held=0))
for i in [0,2,4]:
    a,b=index[pick[i]],index[pick[i+1]]
    a.assign('strict');b.assign('strict')
    score=[distance(x,y) for x,y in zip(a.codes,b.codes)]
    assert sum(n for n,v in score)==2 and -sum(v for n,v in score)==(16 if i==4 else 11)
put('focus',result)
def digest(p):
    with open(p,'rb') as f:
        h=sha256()
        for block in iter(lambda:f.read(1024**2),b''):h.update(block)
    return h.hexdigest()
for s in {w.scan for w in index.values()}:
    r=photos[s]
    assert digest(D/r['file'])==r['sha256']
for r in c.rows(D/'sources.tsv'):
    assert (D/r['file']).stat().st_size==int(r['bytes'])
for page in D.glob('*.md'):
    for path in re.findall(r'\]\(([^)#]+)',page.read_text()):
        if not path.startswith('https://'): assert (D/path).exists(),path
paths=[c.ROOT/'analysis/reading-book/readings.js',c.ROOT/'PLANTS.md',D.parent/'contexts.tsv',D.parent/'drawings.tsv',D.parent/'corpus.py',D.parent/'crowns'/'comparison.tsv',D.parent/'crowns'/'double.py',D.parent/'crowns'/'double-plan.md',*(c.VIS/f'{k}.tsv' for k in ('words','locations','key','held'))]
put('inputs',[dict(path='../../../'+str(p.relative_to(c.ROOT)),sha256=digest(p)) for p in paths])
print('All six focal windows agree with both divisions and current ink. Five TIFF hashes and source manifest sizes verified.')

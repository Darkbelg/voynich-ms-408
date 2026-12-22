"""Check the frozen comparisons and reader IDs against the book and its source register."""
from corpus import *
from search import build_groups,consider,changes,holes
from pathlib import Path
import os
D=build_groups()
assert len(sites)==370 and len(D)==514
assert len(marks)==39506 and sum(1 for _ in read('aside.tsv'))+sum(not r['skip'] for r in words)==len(marks)
assert sum(m[5]=='?' for ms in marks.values() for m in ms)==2841
assert set(marks)-{int(r['run']) for r in read('aside.tsv')}=={r['w'] for r in words if not r['skip']}
assert len([p for p in read('absences.tsv')])==17*233-sum(1 for z in read('sign-pages.tsv'))
bytag=defaultdict(set)
for z in read('matches.tsv'):
    ws=D[z['site']];vs=[int(v) for v in z['runs'].split()];kind=z['mode']
    assert sig(ws)==z['source'] and sig(vs)==z['target'] and not set(ws)&set(vs)
    assert int(z['different_scan'])==(index[ws[0]]['n']!=index[vs[0]]['n'])
    assert all(not index[v]['skip'] and index[v]['p']==z['panel'] for v in vs)
    if len(vs)>1:
        seg=segments[int(z['scan']),index[vs[0]]['s']];i=seg.index(vs[0]);assert seg[i:i+len(vs)]==vs
    a,b=[z[x].replace(' ','') for x in ('source','target')]
    if kind=='inside':
        j=int(z['detail'])-1
        assert b[j:j+len(a)]==a and a!=b
    elif kind=='lookalike':
        assert (b,z['detail']) in set(changes(a))
    elif 'gap' in kind:
        if kind!='source gap':a,b=b,a
        c=iter(z['detail'].split('+'))
        assert ''.join(next(c) if x=='?' else x for x in a)==b
    else:assert a==b
    if int(z['different_scan']):bytag[z['site'],kind.replace(' ','_')].add(z['runs'])
for r in read('summary.tsv'):
    for kind in list(r)[9:20]:assert int(r[kind])==len(bytag[r['site'],kind])
verified={int(x['scan']) for f in ('cups.tsv','near.tsv','spacing.tsv','south.tsv','arc.tsv',*[f'ink-{j}/locations.tsv' for j in 'abcd']) for x in read(f)}
sources={int(x['order']):x for x in read('../sources.tsv')}
for n in {r['n'] for r in words}:
    src=sources[n];p=root.parent/src['file']
    assert p.exists() and (root/f'../../parallel/plates/{n:03}.jpg').exists()
    if n in verified:
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==src['sha256']
for r in read('readings.tsv'):assert r['ink'] in ink(int(r['run'])).split()
print('All comparisons, locations and summary counts verified. Verified ordinary TIFF checksums for',len(verified),'scans.')
print('Snapshot',hashlib.sha256((root/'book.tsv.tmp').read_bytes()).hexdigest())

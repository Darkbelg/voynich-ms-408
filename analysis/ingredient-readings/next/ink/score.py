"""Reconcile the two reader files for each packet, preserving both reports."""
from collections import Counter, defaultdict
from argparse import ArgumentParser
import hashlib
from prepare import here, a, band, book, read, emit, photos


def compute(check):
    locations = {r['id']: r for r in read(here/'locations.tsv')}
    key = {r['id']: r for r in read(here/'selection.tsv')}
    folios = {r['runs']: r['panel'] for r in read(band/'rivals.tsv') if r['mode']=='whole'}
    source = next(n for n, k in key.items() if k['use']=='source')
    readers = defaultdict(list)
    for packet in 'abcd':
        for reader in '12':
            file = packet+reader+'.tsv'
            for r in read(here/file):
                n = r['id']
                assert r['middle_ink']==locations[n]['ink'].split()[2] and len(r['groups'].split())==5
                assert r['tip'] in ['G3a','G3b','G3u','other'] and r['observation']
                assert all(r[side] in ('supported','possible','joined') for side in ('left','right'))
                readers[n].append((file,r))
    assert readers.keys()==key.keys()==locations.keys() and len(key)==33
    signatures = {r['groups'] for _,r in readers[source]}
    assert len(signatures)==1
    target = signatures.pop().split()
    assert '?' not in ''.join(target)
    rows = []
    sites = {}
    boxes = {i for x in locations.values() for i in x['ink'].split()}
    positions = {r['ink']:r for r in read(book/'locations.tsv') if r['ink'] in boxes}
    assert len(positions)==len(boxes)==165
    for n,loc in locations.items():
        (p,r),(q,t) = readers[n]
        assert p[0]==q[0] and p[1]=='1' and q[1]=='2'
        both = r,t
        tip = r['tip'] if r['tip']==t['tip'] else 'split'
        confirmed = []
        differences = []
        for j,(u,v,w) in enumerate(zip(r['groups'].split(),t['groups'].split(),target),1):
            if u==v==w:confirmed.append(str(j))
            if u==v!=w and '?' not in u and u!='G3u':differences.append(str(j))
        result = 'same' if len(confirmed)==5 else 'different' if differences else 'open'
        edges = all(j[k]=='supported' for j in both for k in ('left','right'))
        meta = key[n]
        panel = folios.get(meta['run'],loc['folio'])
        scan=loc['scan']
        middle=loc['ink'].split()[2]
        fourth=loc['ink'].split()[3]
        box=positions[fourth]['box']
        assert all(positions[i]['word']==meta['run'] for i in loc['ink'].split())
        rows.append([n,meta['use'],panel,loc['segment'],p,q,middle,meta['book_tip'],tip,
                     fourth,box,r['groups'].split()[3],t['groups'].split()[3],result,
                     ','.join(confirmed) or '-',','.join(differences) or '-',int(edges)])
        sites[n]=dict(n=n,panel=panel,result=result,tip=tip,edges=edges,loc=loc,readers=readers[n],fourth=box,meta=meta)
    emit('scores.tsv','id use panel segment reader1 reader2 middle_ink book_tip tip fourth_ink fourth_box fourth1 fourth2 full same_positions different_positions both_edges',rows,check)
    originals = {r['scan']:r for r in read(photos)}
    restored = {10,14,17,21,29,49,72,73,167}
    hashes=[]
    for n,loc in locations.items():
        s=loc['scan']
        image=here/'windows'/(n+'.png')
        src=originals[s]
        when='2026-12-25' if int(s) in restored else src['retrieved']
        hashes.append([n,s,loc['file'],src['original'],src['institution'],when,src['version'],src['sha256'],
                       image.relative_to(here),hashlib.sha256(image.read_bytes()).hexdigest()])
    emit('sources.tsv','id scan original_path url institution retrieved version original_sha256 crop crop_sha256',hashes,check)
    plants = [s for s in sites.values() if s['meta']['use'] in ('other','comparison')]
    assert len(plants)==26
    for kind in ['tip','result']:
        print(kind,Counter(s[kind] for s in plants))
        for value in sorted({s[kind] for s in plants}):
            selected=[s for s in plants if s[kind]==value]
            print(value, sorted({s['panel'] for s in selected}),[s['n'] for s in selected])
    print('All remaining possible panels',sorted({s['panel'] for s in plants if s['result']!='different'}))
    print('Both edges at positive sites', [s['n'] for s in plants if s['result']=='same' and s['edges']])
    print('Book tip agreements on six comparison runs',sum(s['tip']==s['meta']['book_tip'] for s in sites.values() if s['meta']['use']=='control'))
    return sites


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    compute(parser.parse_args().check)

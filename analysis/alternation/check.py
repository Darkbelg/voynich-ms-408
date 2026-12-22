"""Recalculate the comparisons printed in the gallery and check local citations."""
from corpus import *
def main():
    run(['sha256sum','-c','--quiet',*['design/'+name+'.sha256' for name in ('current','check','second','eyes','heading','original-counts')]])
    for p in [ROOT/'README.md',ROOT/'index.html',*READ.glob('*.md')]:
        for m in re.finditer(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"',p.read_text()):
            rel=(m[1] or m[2]).split('#')[0].split('?')[0]
            if rel and not rel.startswith('https://'):assert (p.parent/rel).exists(),(p,rel)
    a=list(read(OUT/'audit.tsv'))
    assert len(a)==34 and len({d[k+'_ink'] for d in a for k in 'ab'})==68
    assert all(r['shafts']=='1' for r in a)
    assert sum(int(r['counts']) for r in a)==29
    firm=[r for r in a if int(r['strict'])]
    assert len(firm)==17 and leaves([d['scan'] for d in firm])==12 and all(r['direction']=='1' for r in firm)
    assert not any(int(d['reversed']) for d in a)
    pairs=[p for p in read(OUT/'pairs.tsv') if p['sample']!='fit' and p['axis']=='link' and p['fixed']=='2']
    for k,target in {'local':(218,27,7),'run':(215,27,7),'flat':(219,27,7),'unshared':(216,27,7),
                     'internal':(202,21,3),'plain':(202,27,5),'both':(55,3,0)}.items():
        policy,rule=(k,'all') if k in ('local','flat','run') else ('local',k)
        cases=[d for d in pairs if d['policy']==policy and d['rule']==rule]
        counts=Counter(d['direction'] for d in cases)
        assert (len(cases),counts['1'],counts['-1'])==target
        if k=='both':
            assert {d['a_ink'] for d in cases if d['direction']!='0'}=={d['a_ink'] for d in a if d['pair'] in ('9','20','25')}
        if k=='local':
            assert Counter(d['direction'] for d in cases if d['a_ink'][:-3]==d['b_ink'][:-3])=={'1':24,'-1':7,'0':173}
            for sample,expected in zip(['transfer','early','anatomy','late'],[(35,8,2,4),(72,8,4,2),(29,7,0,7),(48,4,1,4)]):
                c=Counter(d['direction'] for d in cases if d['sample']==sample)
                assert (c['0'],c['1'],c['-1'],sum(d['sample']==sample for d in firm))==expected
    masked=list(read(OUT/'masked.tsv'))
    for k,values in [('correct_count',(76,2,2)),('correct_bar',(55,4,21))]:
        c=Counter(d[k] for d in masked if d['sample']!='example')
        assert tuple(c[v] for v in ['yes','no','?'])==values
    for d in masked:
        if d['sample']=='example':assert int(d['count'])==(4 if d['row']=='38' else 3)
    rules={d['rule']:tuple(int(d[k]) for k in ['blocks','initial','repeat_line','alone']) for d in read(OUT/'heading.tsv')}
    assert rules['G7_alone']==(109,44,31,10) and rules['G7_joined']==(109,20,8,12)
    assert rules['G7_joined_plus_one']==(109,9,4,5) and rules['G7/G3_separate_allowed']==(109,32,32,0)
    print('Checksums, offline links, paired contrasts, masked details and interval counts agree.')
if __name__=='__main__':main()

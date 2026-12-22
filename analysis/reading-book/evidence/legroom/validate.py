"""Run from analysis/reading-book with python3 -B -m evidence.legroom.validate."""
from statistics import median, mean
from collections import Counter
from ..model import HERE, table, write

OUT = HERE/'legroom'


def validate(sites):
    # Existing readings only. Retain the readers' qualifications.
    pairs = []
    for path in ('cupend/parallel-observations.tsv','cupend/observations.tsv',
                 'cupend/probe-sites.tsv','pockets/observations.tsv'):
        for r in table(HERE/path):
            if r['ink'] in sites:
                assert sites[r['ink']]['scan']==r['scan'] and sites[r['ink']]['left_box']==r['box']
                pairs.append((path,r['ink'],r['first'],r['second'],r.get('gap1',r.get('vote1')),
                              r.get('gap2',r.get('vote2')),r['px1'],r['px2']))
    for path in ('pockets/adjacent','isolation/repeats','isolation/lateline','pivot/pairA'):
        for a,b in zip(table(HERE/path/'1.tsv'),table(HERE/path/'2.tsv'),strict=True):
            assert a['ink']==b['ink']
            if a['ink'] in sites:
                pairs.append((path,a['ink'],a['reading'],b['reading'],a['gap'],b['gap'],a['px'],b['px']))
    assert len({p[1] for p in pairs})==len(pairs)
    for path,ink,i,j,a,b,x,y in pairs:
        t = sites[ink]
        m = (int(x)+int(y))/2
        yield dict(source=path,scan=t['scan'],left=ink,right=t['right'],reader1=i,reader2=j,
                   gap1=a,gap2=b,px1=x,px2=y,status=t['status'],optical=t['optical'],box_gap=t['box_gap'],
                   optical_error=abs(int(t['optical'])-m),box_error=abs(int(t['box_gap'])-m))


def main():
    rows = list(table(OUT/'sites.tsv'))
    sites = {r['left']:r for r in rows}
    assert len(rows)==len(sites)
    validation = list(validate(sites))
    write(OUT/'validation.tsv',validation)
    for group in ('parallel','more','all'):
        vs = [r for r in validation if group=='all' or ('parallel' in r['source'])==(group=='parallel')]
        print(group, len(vs), Counter(r['status'] for r in vs))
        for key in ('optical_error','box_error'):
            errors = [r[key] for r in vs]
            print(key,'abs median / mean / max',median(errors),mean(errors),max(errors))
    stable = [r for r in rows if r['status']=='stable']
    print('stable optical minus box, median',median(int(r['optical'])-int(r['box_gap']) for r in stable))
    print('stable gaps',Counter((int(r['box_gap'])>=20,int(r['optical'])>=20) for r in stable))
    print('stable box up to 6',Counter((int(r['optical'])<=6,int(r['optical'])>=20)
                                         for r in stable if int(r['box_gap'])<=6))
    print('stable controls',Counter((int(r['low'])>=20,int(r['high'])>=20) for r in stable))
    print('stable box up to 6, all settings at most 6',sum(int(r['high'])<=6 for r in stable
                                                          if int(r['box_gap'])<=6))
    print('stable box under 20, all settings at least 20',sum(int(r['low'])>=20 for r in stable
                                                              if int(r['box_gap'])<20))
    print('all small box',sum(int(r['box_gap'])<=6 for r in rows))
    print('stable',len(stable),'full',len(rows))


if __name__=='__main__':
    main()

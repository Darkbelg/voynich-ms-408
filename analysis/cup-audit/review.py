"""Reconcile both independent readings of each packet. Never publish from votes alone."""
from inventory import *
from check_reader import check
import sys
def saved(allow_partial=False):
    pairs=collections.defaultdict(dict)
    for p in sorted(Path('readers').glob('*.tsv')):
        try:
            values=check(p)
        except AssertionError:
            if not allow_partial:raise
            print('not ready',p)
            continue
        for d in values:
            pairs[d['site']][p.stem[3]]=d
    return pairs
def compare(partial=False):
    pairs=saved(partial)
    out=[];yes=set()
    for r in read('results/screen.tsv'):
        site=r['site']
        if site not in pairs:continue
        row=dict(site=site,scan=r['scan'],ink=r['ink'],part=r['part'],book=r['book'],screen=r['priority'])
        for side in 'ab':
            d=pairs[site].get(side)
            row.update({side+'_'+k:d[k] if d else '' for k in ('reading','confidence','observation')})
        a,b=[row[c+'_reading'] for c in 'ab']
        same=a==b and a not in ('?','')
        sure=same and all(row[c+'_confidence']!='unsure' for c in 'ab')
        row['case']='single' if not (a and b) else 'different' if a!=b else 'tentative' if not sure else 'support' if a==r['book'] else 'inspect'
        out.append(row)
        if a and b:yes.add((int(site)-1)//96+1)
    if not partial:
        assert len(out)==21739 and len(yes)==227 and not any(d['case']=='single' for d in out)
        codes={d['code'] for d in read('../parallel/groups.tsv')}|{'NONE','?','G9a','G9b'}
        assert all(c in codes for d in out for k in ('a_reading','b_reading') for c in d[k].split('+'))
    if out:save('results/observations.tsv',out)
    print(len(out),'locations',sum(len(p) for p in pairs.values()),'readings')
    print('paired packets',sorted(yes))
    print(collections.Counter((r['screen'],r['case']) for r in out))
    return out
if __name__=='__main__':compare('--partial' in sys.argv)

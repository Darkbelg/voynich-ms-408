"""Build separate sheets of disagreements and possible misidentifications."""
from prepare import *
from plates import sheet,check,v
def read(name):
    with open(HERE/name) as f:return list(csv.DictReader(f,delimiter='\t'))
def compare(complete=True):
    items=read('inventory.tsv')
    votes={}
    for path in sorted((HERE/'readers').glob('*.tsv')):
        name=path.stem
        original=read('packets/'+name[:2]+'.tsv')
        observations=read(path)
        assert len(observations)<=len(original) and (not complete or len(observations)==len(original)),name
        for o,ref in zip(observations,original):
            assert all(o[k]==ref[k] for k in ref) and o['note'].strip() and o['vote'] in set('CEMUX'),o
            votes[o['ink'],name[-1]]=o
    for r in items:
        for reader in 'ab':
            vote=votes.get((r['ink'],reader))
            if vote:
                r[reader]=vote['vote']
                r[reader+'_note']=vote['note']
            elif complete:raise ValueError(r)
    return [r for r in items if 'a' in r and 'b' in r]
def review(items):
    return [r for r in items if r['a']!=r['b'] or r['a'] in 'UX']
if __name__=='__main__':
    items=compare(False)
    print(len(items),Counter(r['a']+r['b'] for r in items))
    if '--sheets' in sys.argv:
        check(v.vips_init(b'g7-check'))
        v.vips_cache_set_max(25)
        checks=review(compare())
        write(HERE/'checks.tsv',checks)
        for i in range(0,len(checks),12):
            sheet(('check',f'{i//12+1:02}'),[dict(r,serial=j) for j,r in enumerate(checks[i:i+12],i+1)])
        print(len(checks))

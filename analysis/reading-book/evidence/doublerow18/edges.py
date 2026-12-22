"""Preserve readings at the same sites in larger passages from a second team."""
from .select import O,table,write,HERE
def edges():
    ids={t['ink']:t for t in table(O/'reading-check.tsv')}
    out=[]
    for t in table(HERE/'restart18/observations.tsv'):
        if not t['area'].startswith('plum') or t['ink'] not in ids:continue
        row=ids[t['ink']]
        assert row['box']==t['box']
        r={k:row[k] for k in ('ink','box','area','x1','reading1','x2','reading2','local','size','joint')}
        r.update({'long_'+k:t[k] for k in ('area','x1','reading1','x2','reading2')})
        out.append(r)
    assert len(out)==3
    write(O/'edges.tsv',out)
if __name__=='__main__':edges()

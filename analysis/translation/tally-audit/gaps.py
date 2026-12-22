"""Outer boundaries, continuous pairs, and location checks."""
from local import *
def summary(db,label):
    pm=Counter({0:1});n=k=changed=0
    for v in db.values():
        idx=phi(v,select)
        n+=len(v)
        k+=len(idx)
        changed+=sum(v[i]['count']!=v[j]['count'] for i,j in idx)
        if idx:pm=join(pm,graph(v,idx))
    return dict(sample=label,sites=n,pairs=k,changed=changed,expected=round(sum(i*m for i,m in pm.items())/pm.total(),4),
                p=round(sum(m for x,m in pm.items() if x<=changed)/pm.total(),7))
def main():
    pp=c.pages()
    words={r['word']:r for r in c.rows(c.VIS/'words.tsv') if int(r['scan'])>=183}
    lookup={r['ink']:r for r in c.rows(c.VIS/'locations.tsv') if int(r['scan'])>=183 and r['code'] in ('G63','G13')}
    open_ids={r['ink'] for r in c.rows(c.VIS/'held.tsv')}
    assert {'G13','G63'}<={r['code'] for r in c.rows(c.VIS/'key.tsv')}
    ds=target('index')
    cross={r['ink']:r for v in ds.values() for r in v}
    v=[]
    for s,ll in pp.items():
        if s<183 or s in known:continue
        for line in ll:
            if line[0].kind!='line':continue
            for a,b in zip(line,line[1:]):
                if a.strict!='G63' or b.strict not in ('G13.1','G13.2') or not (a.certain and b.certain):continue
                pair=c.addr([a,b])
                counted=pair in cross
                assert counted==(a.before and not a.after and b.after)
                if counted:
                    assert words[str(a.word)]['ink']==pair
                    for m in (a,b):
                        assert str(m.ink) not in open_ids and lookup[str(m.ink)]['code']==m.base
                    assert lookup[str(b.ink)]['slants']==b.strict[-1]
                before=words[str(a.word)]['before'] if a.before else 'inside'
                after=words[str(b.word)]['after'] if b.after else 'inside'
                v.append(dict(scan=s,row=a.line,entry=star.get((s,a.line),''),count=int(b.strict[-1]),
                            ink=pair,box=c.boxes([a,b]),before=before,after=after,between=int(a.after),indexed=int(counted),
                            left_clear=int(before in ('clear','start')),right_clear=int(after in ('clear','end')),
                            aliases=str([a.aliases,b.aliases])))
    tests=[('indexed',lambda r:r['indexed']),('both clear',lambda r:r['indexed'] and r['left_clear'] and r['right_clear']),
           ('left clear',lambda r:r['indexed'] and r['left_clear']),('right clear',lambda r:r['indexed'] and r['right_clear']),
           ('either clear',lambda r:r['indexed'] and (r['left_clear'] or r['right_clear'])),
           ('all adjacent',lambda r:True),('outside indexed',lambda r:not r['indexed']),
           ('without internal division',lambda r:not r['between']),('internal division',lambda r:r['between']),
           ('longer indexed groups',lambda r:not r['indexed'] and not r['between'])]
    result=[summary(group([r for r in v if fn(r)],lambda r:r['scan']),name) for name,fn in tests]
    put('gap-check',result);put('continuous',v)
    hashes=['../tally/compare.py','../tally/positions.tsv','../formulas/stars.tsv','../outlets/returns.tsv','../corpus.py','../../reading-book/readings.js','../../sentences/intervals.tsv','../../blocks/tests/stars.tsv']
    hashes+=['../../dictionary/10-review/visual/symbols/current/'+k+'.tsv' for k in ('words','locations','held','key')]
    put('inputs',[dict(path=k,sha256=sha256((D/k).read_bytes()).hexdigest()) for k in hashes])
    for r in read('sources.tsv'):
        if int(r['order']) in (190,194):assert sha256((D/r['file']).read_bytes()).hexdigest()==r['sha256']
if __name__=='__main__':main()

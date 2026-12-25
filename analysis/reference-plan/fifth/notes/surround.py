"""Find left and right neighbours of the doubled pair on f78r and the single one on f66r."""
from check import *
X=('G2','G296','G296','G3','G75')
Y=('G75','G3','G296','G296','G63')
S=('G2','G87','G54')
P=('G2','G3','G13.2')
def key(r):
    return tuple(m.strict if m.base=='G13' else m.base for m in r) if certain(r) else ()
def item(mode,pattern,r):
    return dict(mode=mode,query=pattern,**rec(r))
allruns=[];marked=[];results=[];longer=[]
for mode in ('index','trial'):
    for s,ll in book.items():
        for line in ll:
            if not line or line[0].kind!='line': continue
            runs=list(c.units([line],mode)); keys=[key(r) for r in runs]
            for i,run in enumerate(runs):
                if not keys[i]:continue
                k=keys[i]
                if k==X or k[:5]==Y:
                    m=run[3] if k==X else run[1]
                    x=item(mode,'X' if k==X else 'Y',run)
                    x.update(tip=m.strict,tip_ink=m.ink,left=out(runs[i-1]) if i else '',right=out(runs[i+1]) if i+1<len(runs) else '',prev=out(runs[i-2]) if i>1 else '',next=out(runs[i+2]) if i+2<len(runs) else '')
                    marked.append(x)
                for n,t in [('XA',[X,A]),('XAA',[X,A,A]),('XAB',[X,A,B]),('SA',[S,A]),('SAP',[S,A,P]),('SAA',[S,A,A]),('SAAB',[S,A,A,B]),('AA',[A,A]),('AP',[A,P]),('AB',[A,B])]:
                    if keys[i:i+len(t)]==t:
                        results.append(item(mode,n,sum(runs[i:i+len(t)],[])))
                for n,t in [('AY',[A]),('AAY',[A,A]),('ABY',[A,B]),('BY',[B]),('XY',[X]),('XAY',[X,A]),('XAAY',[X,A,A]),('XABY',[X,A,B])]:
                    if keys[i:i+len(t)]==t and i+len(t)<len(keys) and keys[i+len(t)][:5]==Y:
                        results.append(item(mode,n,sum(runs[i:i+len(t)],[])+runs[i+len(t)][:5]))
            for i,mark in enumerate(line):
                if mode!='index' or mark.base not in ('G2','G75','G64'):continue
                for n,t in [('XA',X+A),('AY',A+Y),('AAY',A+A+Y),('ABY',A+B+Y),('BY',B+Y),('X',X),('Y',Y),('AP',A+P),('SAP',S+A+P),('SAAB',S+A+A+B)]:
                    if key(line[i:i+len(t)])==t:
                        longer.append(item('continuous',n,line[i:i+len(t)]))
for name,rows in [('marked',marked),('results',results),('longer',longer)]:
    c.save(d/(name+'.tsv'),rows)
    print(name,len(rows),Counter((r['mode'],r['query']) for r in rows))
print('tips',Counter((r['query'],r['tip']) for r in marked if r['mode']=='index'))
rows=[]
for s in sorted({r['scan'] for r in results+marked+longer}):
    r=source[s];p=a.parent/r['file']
    if p.exists():
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
    rows.append(dict(scan=s,original=r['yale_original_url'],local='../../../../'+r['file'],institution=r['institution'],version=r['image_id'],retrieved=r['retrieved'],sha256=r['sha256'],checked=int(p.exists())))
c.save(d/'sources-extra.tsv',rows)

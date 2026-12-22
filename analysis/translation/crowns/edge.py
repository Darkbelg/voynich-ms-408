"""Does a free left point at the start predict a loop at the end?"""
from change import *
def count(pp):
    tests=[];allr=[]
    for mode in ['index','trial']:
        rr=[]
        for s,ll in pp.items():
            for l in ll:
                if l[0].kind!='line':continue
                U=list(units([l],mode))
                if len(U)<2:continue
                for i,u in enumerate(U):
                    if len(u)<3 or not clean(u):continue
                    a=int(u[0].base=='G1')
                    if len(u)<=a+1 or word(u)[a:a+2]!=('G87','G3'):continue
                    r=dict(mode=mode,where='first' if not i else 'last' if i==len(U)-1 else 'inside',tip=u[a+1].strict,prefix=a,
                        code=string(word(u)),held=int(s in {72,88,186,196}),**location(u))
                    rr.append(r)
        allr+=rr
        for cond,prefix in product(['scan','both'],['ordinary','G1','all']):
            rows0=[r for r in rr if r['where']!='inside' and not r['held'] and (prefix=='all' or int(prefix=='G1')==r['prefix'])]
            tagged=[r for r in rows0 if r['tip'] in ['G3a','G3b']]
            d=Counter((r['where'],r['tip']) for r in tagged)
            r=assess(tagged,lambda r:r['scan'] if cond=='scan' else (r['scan'],r['code']),lambda r:r['where']=='last',lambda r:r['tip']=='G3b')
            tests.append(dict(mode=mode,control=cond,prefix=prefix,total=len(rows0),reviewed=len(tagged),first_point=d['first','G3a'],
                first_loop=d['first','G3b'],last_point=d['last','G3a'],last_loop=d['last','G3b'],**r))
    put('edge-tips',tests);put('edge-ink',allr)
if __name__=='__main__':count(pages())

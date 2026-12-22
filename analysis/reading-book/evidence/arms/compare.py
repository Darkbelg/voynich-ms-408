"""Reconcile the shuffled body-order tasks against the frozen reading book."""
from .prepare import base,DIR
from ..model import table,write,HERE
from collections import Counter
from itertools import groupby
import csv,hashlib,gzip

def compare():
    assert hashlib.sha256(gzip.decompress((DIR/'before.js.gz').read_bytes())).hexdigest()=='87a079f54c10efcd0dd80f9c777924f6a84040bf00dbb552d5ceee053b8bdea4'
    pages=base()
    runs={str(m[0]):run[0] for pg in pages for n,k,rr in pg['lines'] for run in rr for m in run[-1]}
    results=[]
    orders=[]
    for batch,rows in groupby(table(DIR/'selection.tsv'),lambda t:t['batch']):
        inputs=[table(DIR/batch/(k+'.tsv')) for k in ('locations','1','2')]
        for item,loc,*readers in zip(rows,*inputs,strict=True):
            left,right=item['first'],item['second']
            assert {left,right}=={loc['a'],loc['b']} and runs[left]==runs[right]
            points={left:[],right:[]}
            firm=True
            for r in readers:
                assert r['first'] in (*points,'?') and r['observation']
                for k in ('a','b'):
                    ink=r[k]
                    assert ink==loc[k]
                    l,t,u,v=map(int,loc['box_'+k].split())
                    x,y=int(r[k+'x']),int(r[k+'y'])
                    assert l<=x<=u and t<=y<=v
                    points[ink].append((x,y))
                    firm &= r['g'+k]==('G7' if ink==item['shaft'] else 'G87')
            a,b=(r['first'] for r in readers)
            verdict='uncertain' if a!=b or '?' in (a,b) else 'same' if a==left else 'reverse' if firm else 'hold'
            results.append(dict(**item,run=runs[left],left1=a,left2=b,firm=int(firm),verdict=verdict))
            if verdict=='reverse':
                assert all(x[0]<y[0] for x,y in zip(points[right],points[left]))
                assert item['ring']==right
                x,y,u,v=[sum(z)//2 for ink in (right,left) for z in zip(*points[ink])]
                orders.append(dict(scan=item['scan'],run=runs[left],first=right,second=left,first_x=x,first_y=y,second_x=u,second_y=v,
                       note=f'Both readers place the separate oval left of the tall shaft at writing height. See reading-book evidence, arms/{batch}, inks {left} and {right}.'))
    print(Counter((r['role'],r['verdict']) for r in results))
    assert len(results)==288
    write(DIR/'results.tsv',results)
    write(DIR/'orders.tsv',orders)

def correct(ps):
    pairs={int(t['second']):int(t['first']) for t in table(DIR/'orders.tsv')}
    for pg in ps:
        for _,k,rr in pg['lines']:
            for *_,ms in rr:
                for i,m in enumerate(ms):
                    if m[0] in pairs:
                        assert ms[i+1][0]==pairs.pop(m[0])
                        ms[i],ms[i+1]=ms[i+1],m
    assert not pairs
    return ps
if __name__=='__main__': compare()

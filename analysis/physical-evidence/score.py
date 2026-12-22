from present import *
from collections import Counter
import itertools
def verdict(a,b):
    if a==b:return 'both unclear' if a=='U' else 'agree'
    if a=='U':return 'resolved'
    if b=='U':return 'lost clarity'
    return 'opposite'
def main():
    loc=read('locations.csv')
    chosen=[r for r in loc if r['probe'][0] in [t['id'] for t in selected()]]
    for src in ['y1','y2','m1','m2']:
        rows=read(src+'.csv')
        assert [r['probe'] for r in rows]==[r['probe'] for r in (loc if src[0]=='y' else chosen)]
        for t in rows:
            assert None not in t and t['call'] in ['Y','N','U'] and t['note'],t
        d={t['probe']:t for t in rows}
        for r in chosen:
            t=d[r['probe']]
            r[src]=t['call'];r[src+'_note']=t['note']
    for r in chosen:
        r['available']='no' if r['kind']=='colour' and r['probe'][0] in 'ACDE' else 'yes'
        r['transition']=r['y1']+r['m1']
        r['primary']=verdict(r['y1'],r['m1']) if r['available']=='yes' else 'no RGB'
        r['replicated']=r['primary'] if r['y1']==r['y2'] and r['m1']==r['m2'] else 'reader split'
    write('comparisons.csv',chosen)
    base=[t for t in chosen if t['available']=='yes']
    out=[]
    for group,rows in [('all',chosen),('paired',base)]+[(r['folio'],[t for t in chosen if t['folio']==r['folio']]) for r in selected()]+[(k,[t for t in chosen if t['kind']==k]) for k in dict.fromkeys(t['kind'] for t in chosen)]:
        cnt=Counter(t['primary'] for t in rows)
        out.append(dict(group=group,total=len(rows),**{x:cnt[x] for x in ['agree','opposite','resolved','lost clarity','both unclear','no RGB']},unanimous_opposite=sum(t['replicated']=='opposite' for t in rows)))
    write('totals.csv',out)
    pairs=[]
    for a,b in [('y1','m1'),('y2','m2'),('y1','m2'),('y2','m1'),('y1','y2'),('m1','m2')]:
        d=Counter(r[a]+r[b] for r in base)
        pairs.append(dict(first=a,second=b,**{x+y:d[x+y] for x in 'YNU' for y in 'YNU'},opposite=d['YN']+d['NY'],both_definite=sum(d[x+y] for x in 'YN' for y in 'YN')))
    write('reader-pairs.csv',pairs)
    print(Counter(r['replicated'] for r in base))
    for t in chosen:
        if t['primary'] not in ['agree','no RGB'] or t['replicated']=='reader split':
            print(t['probe'],''.join(t[k] for k in ['y1','y2','m1','m2']),t['question'])
            if t['primary']!='agree':print('  ',*[t[k+'_note'] for k in ['y1','y2','m1','m2']],sep=' | ')
if __name__=='__main__':main()

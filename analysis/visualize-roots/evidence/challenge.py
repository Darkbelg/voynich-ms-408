"""Retrospective checks of the strongest-looking results."""
from controls import *
from collections import Counter
def pooled(s):
    return tuple(g for x in s for g in (['G296','G296'] if x=='G2' else [x]))
def identity(s):return s
def strings(ws,mode):
    d=defaultdict(list)
    for w,v in tandem(ws):
        d[(mode(w.seq),mode(v.seq))].append((w,v))
    return d
def score_check():
    data=[]
    for name,mode in [('literal',identity),('pooled',pooled)]:
        D={p:strings(ws,mode) for p,ws in large.items()}
        s={i:strings(adjacent(i),mode) for i in pairs}
        for i in pairs:
            for p in pages:
                hit=sorted(D[p].keys() & s[i].keys())
                if not hit:continue
                data.append(dict(test=name,drawing=i,page=p[1],scan=p[0],saved=int(target(i)==p),distinct=len(hit),longest=max(len(x)+len(y) for x,y in hit),pairs=' / '.join(ids2(s[i][h])+' → '+ids2(D[p][h]) for h in hit)))
    save('pair-check.tsv',data)
    for name in ['literal','pooled']:
        print(name,[(r['page'],r['distinct']) for r in data if r['test']==name and r['drawing']==212])
        print('at least two',[(r['drawing'],r['page']) for r in data if r['test']==name and r['distinct']>=2 and r['saved']])
    # The earlier four best visual parallels are an inherited subset, useful only for sensitivity.
    checks=[]
    for name in ['firm','loose']:
        scores=defaultdict(dict)
        for r in read('scores.tsv'):
            if r['test']==name:scores[int(r['drawing'])][int(r['scan']),r['page']]=float(r['score'])
        for subset,group in [('four prior', [203,206,212,240]),('one per block',[min(i for i in pairs if (pairs[i]['n'],blocks[i][0])==block) for block in sorted(set((pairs[i]['n'],blocks[i][0]) for i in pairs))])]:
            checks.append(shuffle(name,scores,group,subset))
    save('sensitivity.tsv',checks)
    # A previous root-led alternative for #93, excluded from tests of the selected foliage.
    rec=[]
    for q in [('G64','G57','G799'),('G64','G57','G63')]:
        for w in byform[q]:
            if w.n in [73,107]:rec.append(details(w))
    save('rivals.tsv',rec)
    # First panel placements in fixed set and all five original alternatives.
    rr=read('rank.tsv')
    print('strict',[(x['test'],x['drawing']) for x in rr if x['last']=='1'])
    print('five',[(x['test'],x['drawing']) for x in rr if x['five_last']=='1'])
if __name__=='__main__':score_check()


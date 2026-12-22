"""Cases from the #212 follow-up, including near repetitions elsewhere."""
from follow import *
A=runs[3600902].seq
B=runs[3600903].seq
if __name__=='__main__':
    pool=[(w,v) for w,v in tandem(runs.values()) if w.seq in (A,B) and v.seq in (A,B)]
    random.Random(408).shuffle(pool)
    coords=[]; allcases=[]
    for j,(w,v) in enumerate(pool):
        x,y,a,b=box(w)
        l,t,r,d=box(v)
        coords.append(dict(id=j+1,scan=w.n,left=x,top=min(y,t),right=r,bottom=max(b,d)))
        allcases.append(dict(**coords[-1],page=panel(w),one=w.r,two=v.r,signs=symbols(w)+' '+symbols(v),ink=' '.join(m[2] for m in w.items+v.items),firm=int(w.strict and v.strict)))
    save('readers/checks.tsv',coords)
    save('echoes.tsv',allcases)
    print(Counter(r['signs'] for r in allcases))

    # Search within lines without assuming a boundary at either end. Require consecutive source runs.
    streams=defaultdict(list)
    for w in runs.values():streams[(w.n,panel(w),w.segment)].append(w)
    windows=[]
    for (n,f,seg),ws in streams.items():
        tail=[]
        prev=None
        for w in sorted(ws,key=lambda w:w.r):
            if not prev or w.r!=prev.r+1 or not valid(w):tail=[]
            prev=w
            if not valid(w):continue
            for m,q in zip(w.items,w.seq):
                tail.append((w,m,q))
                tail=tail[-len(A+B):]
                if tuple(z[2] for z in tail)==A+B:
                    windows.append(dict(scan=n,folio=f,segment=seg,ink=' '.join(z[1][2] for z in tail),runs=' '.join(map(str,dict.fromkeys(z[0].r for z in tail)))))
    save('windows.tsv',windows)
    print('windows',[(r['scan'],r['runs']) for r in windows])
    # Look at the other joint passage on f18v, and the same two-run cue in the middle panel.
    output=[]
    for start in [18003404,18003608,18002102]:
        q=key(runs[start],runs[start+1])
        for a,b in linked(runs.values())[q]:
            output.append(dict(query=start,page=panel(a),plant=int((a.n,panel(a)) in pages),bothfirm=int(a.strict and b.strict),one=a.r,two=b.r,ink=' '.join(m[2] for m in a.items+b.items),signs=symbols(a)+' '+symbols(b)))
    save('other-pairs.tsv',output)
    # Controls with the same shape projection and the gallery default part.
    pool=[]
    for k,d in atlas['ink'].items():
        if d['place']!='clear' or len(d['runs'])!=1:continue
        w=runs.get(int(d['runs'][0]['id']))
        if not w or not ok(w):continue
        part=next(t for t,x in top[k].items() if x['main'])
        pool.append(dict(id=k,part=part,selected=int(int(k) in pairs),**details(w)))
    save('controls.tsv',pool)
    for p in ['root','leaf']:
        for name,seqs in [('main',[captions[i][0].seq for i in pairs if main(i) and pairs[i]['part']==p]),('all',[r['seq'].split() for r in pool if r['part']==p])]:
            print(name,p,len(seqs),sum('G87' in s for s in seqs),sum(s[0]=='G87' for s in seqs))


from study import *
subprocess.run(['sha256sum','-c','--quiet','design/transfer.sha256'],cwd=ROOT,check=True)
OTHER=list(range(135,155))
# Some earlier leaves list interleaved columns. Initialize row flags in physical row number order.
for n in OTHER:
    rowmap=MAP[str(n)]['rows']
    MAP[str(n)]['rows']=dict(sorted(rowmap.items(),key=lambda item:int(item[0])))
def eligible(pg):
    for r in pg.values():
        u=r.prev
        if not u or r.right-r.x<900 or abs(u.x-r.x)>120 or not 35<=r.y-u.y<=110:continue
        overhead=[m.box[3] for m in u.m if m.box[0]<r.x+100 and m.box[2]>r.x]
        r.clearance=r.y-max(overhead) if overhead else None
        r.delta=(r.right-u.right)/(r.right-r.x)
        r.restart=r.delta>=.15
        yield r
def matches(rows):
    for n in sorted(set(r.n for r in rows)):
        some=[r for r in rows if r.n==n and r.clearance is not None]
        edges=sorted((abs(a.clearance-b.clearance),a.i,b.i,a,b) for a in some if a.restart for b in some if not b.restart)
        used=set()
        for d,i,j,a,b in edges:
            if d>15 or i in used or j in used:continue
            yield a,b
            used.update([i,j])
def desc(r):
    return dict(scan=r.n,folio=FACES[r.n]['yale_label'],row=r.i,x=r.x,y=r.y,prev_right=r.prev.right,right=r.right,
        increase=round(r.delta,4),restart=int(r.restart),clearance=r.clearance,ink=r.m[0].id,
        previous_ink=r.prev.m[-1].id,signs=''.join('?' if m.code=='?' else m.sign for m in r.m),
        codes=' '.join(code(r.m)))
def counts(group,kind,cases):
    tests={f'G7_{j+1}':(j,('G7',)) for j in range(6)}
    tests.update(G3=(0,('G3',)),opening=(0,('G7','G2','G296')),pair=(1,('G2','G296')))
    for name,(i,needle) in tests.items():
        def hit(r):return code(r.m)[i:i+len(needle)]==needle
        def count(rows):return sum(map(hit,rows)),len(rows)
        yes=[r for r in cases if r.restart];no=[r for r in cases if not r.restart]
        h,p=count(yes);f,q=count(no)
        total=favour=0
        def leaf(r):return FACES[r.n]['yale_label'][:-1]
        for k in set(map(leaf,cases)):
            a,b=count([r for r in yes if leaf(r)==k]);c,d=count([r for r in no if leaf(r)==k])
            if b*d:
                total+=1
                favour+=a*d>b*c
        yield dict(sample=group,subset=kind,pattern=name,hits=h,restarts=p,false_hits=f,controls=q,
            ratio=round(h*q/(p*f),3) if p*f else '',leaves_hit=len(set(leaf(r) for r in yes if hit(r))),
            leaves_favour=favour,leaves_both=total)
def main():
    stats=[];allrows=[];partners=[];gallery=[]
    for group,scans in [('other',OTHER),('late',TEST)]:
        data=pages(scans)
        cases=[r for n in scans for r in eligible(data[n])]
        small=[r for r in cases if r.prev.right-r.prev.x>=900 and (r.restart or abs(r.delta)<=.10)]
        pairs=list(matches(cases))
        for kind,subset in [('main',cases),('similar',small),('matched',[r for pair in pairs for r in pair])]:
            stats.extend(counts(group,kind,subset))
        for a,b in pairs:
            partners.append(dict(sample=group,scan=a.n,row=a.i,other=b.i,clearance=a.clearance,other_clearance=b.clearance,
                 first=a.m[0].code,other_first=b.m[0].code))
        allrows.extend(desc(r) for r in cases)
        if group=='other':
            for start in [True,False]:
                for yes in [True,False]:
                    gallery.extend(desc(r) for r in [r for r in cases if r.restart==start and (r.m[0].code=='G7')==yes][:5])
    save(OUT/'transfer.tsv',stats)
    save(OUT/'transfer-rows.tsv',allrows)
    save(OUT/'pairs.tsv',partners)
    save(OUT/'review.tsv',gallery)

def blind():
    def votes(reader):
        t=''.join(line for line in (ROOT/f'readers/blind-{reader}.txt').read_text().splitlines() if not line.startswith('#'))
        assert len(t)==160 and set(t)<=set('RPU')
        return t
    tests=list(read(OUT/'shuffle.tsv'))
    for r,x,y in zip(tests,votes('x'),votes('y'),strict=True):
        r.update(vote_x=x,vote_y=y,consensus=x if x==y else 'U')
    save(OUT/'blind.tsv',tests)
    d=[r for r in tests if int(r['scan']) in TEST]
    print('order blind on test',len(d),Counter((r['fill'],r['consensus']) for r in d))
    counts=Counter()
    for n in TEST:
        group=sorted([r for r in d if int(r['scan'])==n],key=lambda r:int(r['order']))
        for u,v in zip(group,group[1:]):
            a,b=u['consensus'],v['consensus']
            counts['unclear' if 'U' in (a,b) else 'same' if a==b else 'change']+=1
    print(counts)
if __name__=='__main__':
    blind()
    main()

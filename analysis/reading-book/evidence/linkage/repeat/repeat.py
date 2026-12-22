import sys,csv
from collections import defaultdict
from pathlib import Path
D=Path(__file__).resolve().parent
ROOT=D.parents[4]
sys.path.insert(0,str(D.parents[1]))
import model

with (ROOT/'index.csv').open() as f:
    source={int(r['order']):r for r in csv.DictReader(f)}

def location(r,sites):
    box=' '.join(str(fn(a.box[i] for a in sites)) for i,fn in enumerate((min,min,max,max)))
    s=source[r.s]
    assert (ROOT/s['file']).is_file()
    return dict(scan=r.s,folio=s['yale_label'],row=r.n,inks=' '.join(str(a.ink) for a in sites),box=box,
        link=f"{ROOT}/analysis/reading-book/index.html#{r.s}/{sites[0].ink}/{sites[0].ms[0][3]}",
        local=ROOT/s['file'],yale=s['yale_original_url'])

def firm(seq):
    return len(seq)==4 and len({a.seg for a in seq})==1 and all(a.codes for a in seq)

def key(seq):
    return tuple(a.codes for a in seq)

def stretch(test,train):
    j=0
    for a,b in zip(test,train):
        if a.seg!=test[0].seg or b.seg!=train[0].seg or not a.codes or a.codes!=b.codes:
            break
        j+=1
    return j

def tagged(seq):
    return tuple(tuple(m[2] for m in a.ms) for a in seq)

def columns(prefix,d):
    return {prefix+k:v for k,v in d.items()}

pools=defaultdict(list)
windows=defaultdict(list)
for s,rr in model.rows(model.book()).items():
    if s in model.PARTS|{129,130} or not 3<=s<=206:continue
    for r in rr:
        if r.kind!='line' or r.bad:continue
        if s in model.RESERVE:
            if model.trans(r) and firm(r.sites[-4:]) and firm(r.next.sites[:4]):
                pools[s,'entry' if r.end else 'wrap'].append(r)
        else:
            for i in range(4,len(r.sites)-3):
                w=r.sites[i-4:i+4]
                if w[0].seg==w[4].seg and firm(w[:4]) and firm(w[4:]):
                    windows[key(w)].append((r,i))
print('Development windows',sum(map(len,windows.values())),len(windows))
def matches(a,b):
    for train,i in windows.get(key(a.sites[-4:]+b.sites[:4]),()):
        l=stretch(a.sites[::-1],train.sites[:i][::-1])
        r=stretch(b.sites,train.sites[i:])
        assert min(l,r)>=4
        yield train,i,l,r

trials=[]
parallels=[]
for (s,kind),pool in sorted(pools.items()):
    for a in pool:
        real=list(matches(a,a.next))
        best=max((l+r for _,_,l,r in real),default=0)
        alternates=[list(matches(a,b.next)) for b in pool if abs(a.n-b.n)>1]
        controls=[max((l+r for _,_,l,r in alt),default=0) for alt in alternates]
        balanced=lambda alt: max((min(l,r) for _,_,l,r in alt),default=0)
        trials.append(dict(kind=kind,**location(a,a.sites[-4:]),**columns('next_',location(a.next,a.next.sites[:4])),
                           matches=len(real),best=best,swaps=len(controls),hits=sum(x>=8 for x in controls),longer=sum(x>8 for x in controls),fifteen=sum(x>=15 for x in controls),balanced=balanced(real),seven_both=sum(balanced(t)>=7 for t in alternates)))
        for train,i,l,r in real:
            test=a.sites[-l:]+a.next.sites[:r]
            ref=train.sites[i-l:i+r]
            assert key(test)==key(ref)
            parallels.append(dict(kind=kind,length=l+r,left=l,right=r,same_tags=int(tagged(test)==tagged(ref)),
                             **location(a,a.sites[-l:]),**columns('next_',location(a.next,a.next.sites[:r])),
                             **columns('match_',location(train,ref))))
out=[]
for kind in ['wrap','entry']:
    sample=[r for r in trials if r['kind']==kind]
    paired=[r for r in sample if r['swaps']]
    for cutoff,stat in [(8,'hits'),(9,'longer'),(15,'fifteen'),('7+7','seven_both')]:
        success=lambda r: r['balanced']>=7 if cutoff=='7+7' else r['best']>=cutoff
        out.append(dict(kind=kind,minimum=cutoff,all_sites=len(sample),all_hits=sum(success(r) for r in sample),
                    eligible=len(paired),scans=len(set(r['scan'] for r in paired)),actual=sum(success(r) for r in paired),
                    expected=round(sum(r[stat]/r['swaps'] for r in paired),3),swapped=sum(r[stat] for r in paired),
                    swaps=sum(r['swaps'] for r in paired)))
model.write(D/'sites.tsv',trials)
model.write(D/'summary.tsv',out)
if parallels:model.write(D/'parallels.tsv',sorted(parallels,key=lambda r:-r['length']))

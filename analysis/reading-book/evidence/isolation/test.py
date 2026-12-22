"""Find detached sequences whose two parts survive independent changes of neighbour."""
from collections import defaultdict, Counter
from itertools import groupby
from statistics import mean
from ..model import book, rows, HERE, PARTS, write, table, distance
from evidence.arms.prepare import base as archived

OUT=HERE/'isolation'
LEADS={121,123,129,133,136,150,162,176}

def distinct(choices,used=frozenset()):
    if not choices:return True
    a,*rest=sorted(choices,key=len)
    return any(distinct(rest,used|{s}) for s in a-used)

def find(pages,rr,exact=False,exclude=frozenset()):
    labels=defaultdict(list)
    spans=defaultdict(list)
    def key(a):
        return tuple((z.codes,tuple(m[2] for m in z.ms) if exact else ()) for z in a)
    for scan,rs in rr.items():
        if scan in PARTS|exclude:continue
        for r in rs:
            if r.kind=='label' and all(t.codes for t in r.sites):
                labels[key(r.sites)].append(r)
            if r.kind!='line' or r.bad:continue
            for _,g in groupby(r.sites,key=lambda a:a.seg):
                a=list(g)
                for i in range(1,len(a)-2):
                    if not 20<=a[i].box[0]-a[i-1].box[2]<=150:continue
                    for j in range(i+1,min(len(a),i+9)):
                        d=a[j].box[0]-a[j-1].box[2]
                        if 20<=d<=150 and j>=i+2 and all(u.codes for u in a[i-1:j+1]):
                            spans[key(a[i:j])].append((scan,a[i-1].codes,a[j].codes))
                        if not -25<=d<20:break
    for word,src in labels.items():
        if not 4<=len(word)<=10:continue
        for r in src:
            for i in range(2,len(word)-1):
                a,b=r.sites[i-1:i+1]
                left,right=word[:i],word[i:]
                choices=[{t.s for t in labels.get(w,[]) if abs(t.s-r.s)>1} for w in (left,right)]
                choices.append({s for s,p,n in spans[left] if abs(s-r.s)>1 and n!=b.codes})
                choices.append({s for s,p,n in spans[right] if abs(s-r.s)>1 and p!=a.codes})
                yield dict(scan=r.s,row=r.n,ink=a.ink,cut=i,sites=len(word),period='early' if r.s<=134 else 'late',
                           form=word,pair=(a.last,b.first),gap=distance(a,b,'label'),
                           recorded=int(a.reason in ('clear','possible')),trial=int(pages[r.s-1]['evidence'][a.idx][0]=='space'),
                           labels=int(distinct(choices[:2])),text=int(distinct(choices[2:])),joint=int(distinct(choices)))

def summarize(tests,mode):
    for phase in ('early','late'):
        phase_rows=[t for t in tests if t['period']==phase]
        for kind in ('labels','text','joint'):
            controls=defaultdict(list)
            for t in phase_rows:
                if not t[kind]:controls[t['pair']].append(t)
            positive=[t for t in phase_rows if t[kind]]
            paired=[t for t in positive if controls[t['pair']]]
            yield dict(mode=mode,period=phase,test=kind,n=len(phase_rows),dots=sum(t['recorded'] for t in phase_rows),
                       positive=len(positive),recorded=sum(t['recorded'] for t in positive),visible_box_gap=sum(t['gap']>0 for t in positive),
                       matched=len(paired),hits=sum(t['recorded'] for t in paired),
                       expected=round(sum(mean(v['recorded'] for v in controls[t['pair']]) for t in paired),4))

def main():
    pages=archived()
    rr=rows(pages)
    data=list(find(pages,rr))
    audit={(int(t['scan']),int(t['ink'])):t for t in table(OUT/'audit/cuts.tsv')}
    for t in data:
        c=audit.pop((t['scan'],t['ink']))
        for k in ('joint','text','labels','cut','sites'):assert str(t[k])==c[k]
        assert t['recorded']==(c['earlier'] in ('clear','possible'))
        assert t['trial']==(c['trial']=='space')
    assert not audit
    records=list(summarize(data,'pooled'))
    unique={}
    for t in sorted(data,key=lambda a:a['scan']):
        unique.setdefault((t['period'],t['form'],t['cut']),t)
    records.extend(summarize(unique.values(),'first'))
    records.extend(summarize(list(find(pages,rr,True)),'exact'))
    records.extend(summarize(list(find(pages,rr,exclude=LEADS)),'without_leads'))
    write(OUT/'tests.tsv',records)
    del rr,pages
    live=book()
    current=list(find(live,rows(live)))
    changed=[]
    for a,b in zip(data,current,strict=True):
        assert (a['scan'],a['ink'])==(b['scan'],b['ink'])
        for k in ('text','joint','trial'):
            if a[k]!=b[k]:
                changed.append((a['ink'],k,a[k],b[k]))
    print('Changes in live edition',changed)
    write(OUT/'current.tsv',list(summarize(current,'pooled')))

if __name__=='__main__':main()

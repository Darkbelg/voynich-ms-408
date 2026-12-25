"""Look up f1r and early plant comparisons against the same target pages."""
import csv,sys,re
from collections import defaultdict, Counter
from pathlib import Path
import hashlib
d=Path(__file__).resolve().parent
a=d.parents[2]
sys.path.insert(0,str(a/'translation'))
import corpus as c
book=c.pages()
sources={int(r['order']):r for r in c.rows(a/'dictionary/10-review/corpus/sources.csv')}
# Group views that may share a leaf, including facing pages.
block={}
prev=set()
for s in range(3,207):
    names=set(re.findall(r'(\d+)[rv]',sources[s]['yale_label']))
    if 155<=s<=158:names={'85','86'}
    assert names
    block[s]=block[s-1] if prev&names else s
    prev=names
def area(ms):
    s=ms[0].scan
    if 127<=s<=134:return 3
    if 135<=s<=154:return 4
    if 155<=s<=158:return 5
    if 121<=s<=126 or s==114:return 2
    if s in [115,116] or 183<=s<=205:return 7
    if 161<=s<=163 or 175<=s<=182:return 6
    if s==164:return 6 if max(m.box[2] for m in ms)<2957 else 1
    if 4<=s<=113 or s in [117,118,120,159,160] or 165<=s<=174:return 1
    return 8
def material(s,div):
    for line in book[s]:
        if not line or (s<=22 and line[0].kind!='line'):continue
        for g in c.units([line],div):
            if len(g)>=4 and all(m.certain and m.seg<900 for m in g):yield g
def chain(ls,p=0):
    best=[]
    for i,(par,t) in enumerate(ls):
        best.append(1+max([0]+[best[j] for j,(f,u) in enumerate(ls[:i]) if t>u and (not p or f<par)]))
    return max(best,default=0)
sites=[];scores=[];used={3,23,29,56,69,98,124,135,175,201}
for div in ['index','trial']:
  for strict in [1,0]:
    for cutoff in [4,23]:
        targets=defaultdict(list)
        for s in range(cutoff,207):
            if block[s]==block[cutoff-1]:continue
            for g in material(s,div):
                targets[c.seq(g,strict)].append(g)
        expansions=defaultdict(list)
        for k,r in targets.items():
            for i in range(3,len(k)-1):expansions[k[:i]].append(k)
        for met in ['unchanged','curl']:
          for s in ([3] if cutoff==4 else range(3,23)):
            groups=list(material(s,div))
            leads=[]
            tried=0
            for q in groups:
                k=c.seq(q,strict)
                if met=='curl' and k[-1]!='G75':continue
                tried+=1
                eligible=expansions[k[:-1]] if met=='curl' else [k]
                hits=set();counted=[]
                for x in eligible:
                    tgt=targets[x]
                    if not tgt:continue
                    leaves={block[r[0].scan] for r in tgt}
                    ar={area(r) for r in tgt}
                    if len(leaves)>=2:
                        hits.update(ar)
                        if len(ar)==1:counted.append((x,tgt))
                if len(hits)!=1 or 8 in hits:continue
                loc=next(iter(hits))
                row=q[0].line
                leads.append((1+sum(row>i for i in [5,8,18]),loc))
                if s!=3:continue
                for x,tgt in counted:
                    used.update(m[0].scan for m in tgt)
                    sites.append(dict(cuts=div,strict=strict,first_target=cutoff,mode=met,row=row,ink=c.addr(q),box=c.boxes(q),source=' '.join(k),area=loc,candidate=' '.join(x),donors=' | '.join(c.addr(m) for m in tgt),donor_boxes=' | '.join(c.boxes(m) for m in tgt)))
            scores.append(dict(cuts=div,strict=strict,first_target=cutoff,mode=met,scan=s,eligible=tried,hits=len(leads),order=' '.join(str(t) for _,t in leads),distinct=len(set(t for _,t in leads)),growing=chain(leads),decreasing=chain([(p,-t) for p,t in leads]),separate=chain(leads,1) if s==3 else ''))
c.save(d/'scores.tsv',scores)
c.save(d/'sites.tsv',sites)
rr=[]
for s in sorted(used):
    r=sources[s]
    p=a.parent/r['file']
    status='unextracted in local checkout'
    if p.exists():
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
        status='verified'
    rr.append(dict(scan=s,original=r['yale_original_url'],local='../../../../'+r['file'],institution=r['institution'],retrieved=r['retrieved'],version=r['image_id'],sha256=r['sha256'],state=status))
c.save(d/'sources.tsv',rr)

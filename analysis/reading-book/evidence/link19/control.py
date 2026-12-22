"""Does the previous sign change the *far* interval even with identical facing forms?"""
from .base import *
def main():
    ps=edition()
    triples=[]
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        for r in rr:
            if not eligible(r,ps[s-1]):continue
            for _,members in groupby(r.sites,key=lambda a:a.seg):
                u=list(members)
                for a,b,c in zip(u,u[1:],u[2:]):
                    if not (a.codes and b.codes and c.codes):continue
                    y=full(b)
                    if full(c) not in ('G2','G57'):continue
                    triples.append(dict(scan=s,row=r.n,ink=b.ink,panel=panel(s),pre=full(a),middle=y,post=full(c),width=b.box[2]-b.box[0],left=gap(a,b),right=gap(b,c)))
    write(OUT/'controls.tsv',triples)
    answer=[]
    for post in ('G2','G57'):
        for mode in ('all','reserve','development'):
            v=[a for a in triples if a['post']==post and (mode=='all' or (a['panel']==0)==(mode=='reserve'))]
            for label in ('G63','others'):
                w=[a for a in v if (a['middle']=='G63')==(label=='G63')]
                for key in ('scan','width','left'):
                    for m in (10,15,20):
                        def mates(a,b):
                            return a['scan']==b['scan'] and a['middle']==b['middle'] and (key=='scan' or abs(a['width']-b['width'])<=5) and (key!='left' or abs(a['left']-b['left'])<=5)
                        byscan=defaultdict(list)
                        for b in w:
                            if b['pre']!='G75':byscan[b['scan']].append(b)
                        xs=[]
                        for a in w:
                            if a['pre']!='G75':continue
                            bs=[b for b in byscan[a['scan']] if mates(a,b)]
                            if bs:xs.append((a['scan'],int(a['right']>=m),mean(b['right']>=m for b in bs),int(a['left']>=m),mean(b['left']>=m for b in bs)))
                        if xs:
                            cols=list(zip(*xs))
                            diffs=[mean(c-b for s,b,c,*_ in xs if s==scan) for scan in set(cols[0])]
                            answer.append(dict(post=post,mode=mode,middle=label,match=key,threshold=m,n=len(xs),scans=len(diffs),left75=mean(cols[3]),leftOther=mean(cols[4]),right75=mean(cols[1]),rightOther=mean(cols[2]),rightDifferenceByScan=mean(diffs),positive=sum(d>0 for d in diffs),negative=sum(d<0 for d in diffs)))
    write(OUT/'control.tsv',answer)
if __name__=='__main__':main()

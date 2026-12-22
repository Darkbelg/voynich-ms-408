"""Starting at a proposed internal break, walk out in both directions."""
from .base import *
def main():
    ps=edition()
    targets={int(t['cut']):t for t in table(OUT/'family.tsv') if t['clean']=='1' and t['doubt']=='0'}
    trains=defaultdict(Counter)
    subjects=[]
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        for r in rr:
            if not eligible(r,ps[s-1]):continue
            for _,members in groupby(r.sites,key=lambda a:a.seg):
                u=list(members)
                def context(j,k):
                    if j<k or j+k>len(u):return ()
                    seq=u[j-k:j+k]
                    return tuple(map(full,seq)) if all(a.codes for a in seq) else ()
                data=[]
                for j in range(1,len(u)):
                    a=u[j-1]
                    wide=gap(a,u[j])>=15
                    mark=ps[s-1]['evidence'][a.idx][0]=='space'
                    near,long=context(j,1),context(j,2)
                    data.append((a.ink,near,long,wide,mark))
                    for key in (near,long):
                        if key and panel(s):trains[key][panel(s),wide]+=1
                    if a.ink in targets:subjects.append((targets.pop(a.ink),j-1,data))
    assert not targets
    out=[]
    for t,i,data in subjects:
        band=int(t['band'])
        def predict(j,method):
            ink,near,long,wide,dot=data[j]
            if method=='px':return wide
            if method=='book':return dot
            for key in ([long,near] if method=='four' else [near]):
                if not key:continue
                tot=sum(n for (b,z),n in trains[key].items() if b!=band)
                if tot<(5 if len(key)==4 else 1):continue
                return 2*sum(n for (b,z),n in trains[key].items() if b!=band and z)>tot
            return False
        rec={k:t[k] for k in ['scan','row','cut','question','order','edges','box']}
        decl=[3,2] if t['order']=='AB' else [2,3]
        rec['fixed']=text(map(str,decl))
        for method in ('two','four','px','book'):
            def length(sign):
                for d in range(1,8):
                    j=i+sign*d
                    if j<0 or j>=len(data):break
                    if predict(j,method):return str(d)
                return '-'
            rec[method]=length(-1)+' '+length(1)
        out.append(rec)
    write(OUT/'edges.tsv',out)
    for question in (False,True):
        sub=[r for r in out if r['edges']=='2' and bool(r['question'])==question]
        for ref in ('px','book'):
            for method in ('fixed','two','four'):
                print('holes' if question else 'known',ref,method,len(sub),sum('-' not in r[ref] for r in sub),sum('-' not in r[method] for r in sub),sum('-' not in r[ref] and r[ref]==r[method] for r in sub))
if __name__=='__main__':main()

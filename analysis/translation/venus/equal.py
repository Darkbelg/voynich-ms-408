"""Equal numbers of repeated pairs around short passages. Match each row independently."""
from common import *
target=('G57','G54')
bridge=('G75','G64')
def copies(z,i,w):
    n=0
    while z[i+2*n:i+2*n+2]==w:n+=1
    return n
def main():
    pp=pages()
    pairs=[];separators=[]
    for scan,ll in pp.items():
        for l in ll:
            z=seq(l)
            for i in range(len(l)-4):
                w=z[i:i+2]
                if i>=2 and z[i-2:i]==w:continue
                a=copies(z,i,w)
                j=i+2*a
                if w==target and z[j:j+2]==bridge and clean(l[i:j+2]):
                    separators.append(dict(source='seen' if scan==115 else 'other',left=a,right=copies(z,j+2,w),
                        divided=int(l[j].after),other=string(z[j+2:j+8]),**location(l[i:j+2])))
                for k in range(j+1,min(len(l)-1,j+5)):
                    if z[k:k+2]!=w:continue
                    b=copies(z,k,w);m=k+2*b
                    if clean(l[i:m]):
                        nxt=z[m:m+2] if clean(l[m:m+2]) else ()
                        gaps=lambda mode:string(str(u-i) for u in range(i,m-1) if (l[u].after if mode=='index' else l[u].trial!='none'))
                        pairs.append(dict(source='seen' if scan==115 else 'other',pair=string(w),left=a,right=b,between=string(z[j:k]),after=string(nxt),**location(l[i:m]),
                            same_before=int(i>0 and z[i-1]==z[k-1]),prior=string(z[max(i-3,0):i]),index=gaps('index'),trial=gaps('trial')))
                    break
    groups=[];hits=[]
    for use_end in (1,0):
        by=defaultdict(list)
        for r in pairs:
            if r['source']=='seen' or use_end and len(r['after'].split())!=2:continue
            by[r['pair'],r['between'],r['after'] if use_end else ''].append(r)
        for (pair,middle,last),ls in sorted(by.items()):
            counts=Counter((r['left'],r['right']) for r in ls)
            if pair==string(target) or counts[2,2]:
                groups.append(dict(end_fixed=use_end,pair=pair,between=middle,after=last,one=counts[1,1],two=counts[2,2],mixed=sum(n for (a,b),n in counts.items() if a!=b),total=len(ls)))
            if counts[2,2] and counts[1,1]:
                for r in ls:hits.append(dict(end_fixed=use_end,**r))
    for title,r in [('equal',groups),('equal-ink',pairs),('equal-open',separators)]:
        save(D/(title+'.tsv'),r)
    print('Independent double and single in same context',len(hits))
    if hits:save(D/'equal-positive.tsv',hits)
if __name__=='__main__':main()

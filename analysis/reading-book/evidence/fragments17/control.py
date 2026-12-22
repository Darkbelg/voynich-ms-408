"""Conceal an observable width, then exchange resume points within a scan."""
from .test import *

def bucket(v):
 return '0' if not v else '1' if v==1 else '2_3' if v<4 else '4plus'
def controls(data,k):
 one,two,pairs,segs,targets=build(data,k)
 cp=Counter();cpL=Counter();cw=Counter();cwL=Counter();cs=Counter();csL=Counter()
 for w,vals in one.items():
  for r,*_ in vals:cw[w]+=1;cwL[leaf(r.s),w]+=1
 for w,vals in two.items():
  for r,*_,h in vals:cs[w,h]+=1;csL[leaf(r.s),w,h]+=1
 for p,vals in pairs.items():
  for s,d in vals:cp[p,d>=k]+=1;cpL[leaf(s),p,d>=k]+=1
 def measure(s,L,R):
  w=L+R;h=len(L);p=w[h-1:h+1];l=leaf(s)
  a=cw[w]-cwL[l,w];b=cs[w,h]-csL[l,w,h]
  u,v=[cp[p,i]-cpL[l,p,i] for i in [False,True]]
  return dict(whole=a,split=b,tight=u,wide=v,both_halves=int(cw[L]>cwL[l,L] and cw[R]>cwL[l,R]))
 def stats(t):
  a,b,u,v=t['whole'],t['split'],t['tight'],t['wide']
  return 'none' if not a+b else 'split' if b>a else 'tie' if a==b else 'mixed' if b else bucket(a)
 out=[]
 for r,u,d,a,i,b in targets:
  L,R=tuple(map(full,u[a:i])),tuple(map(full,u[i:b]))
  t=measure(r.s,L,R)
  out.append(dict(cut=k,scan=r.s,row=r.n,left=u[i-1].ink,right=u[i].ink,L=len(L),R=len(R),gap=d[i],joined=int(d[i]<k),prediction=stats(t),**t))
 win=windows(data,k)
 alt=[]
 for t,L,R in win:
  for q,Q,S in win:
   if q['scan']!=t['scan'] or q['row']==t['row'] and q['left']!=t['left']:continue
   alt.append(dict(cut=k,scan=t['scan'],left=t['left'],right=q['right'],here=int(t['left']==q['left']),row=t['row'],other=q['row'],L=len(L),R=len(S),same=int(len(R)==len(S)),same_head=int(R[0]==S[0]),same_text=int(R==S),**measure(t['scan'],L,S)))
 return out,alt

def summary(out,k):
 def credit(a,b,y):
  return .5 if a==b else int((a>b)==bool(y))
 for panel in ('all','reserve','early'):
  z=[t for t in out if panel=='all' or panel=='reserve' and t['scan'] in RESERVE or panel=='early' and 5<=t['scan']<=113]
  for name in ['all','attested','1','2_3','4plus','mixed','split','tie','none','one_both_halves','one_pair_rejects','4plus_pair_rejects']:
   g=[t for t in z if name=='all' or name==t['prediction'] or (name=='attested' and t['prediction']!='none')
     or name=='one_both_halves' and t['prediction']=='1' and t['both_halves']
     or name=='one_pair_rejects' and t['prediction']=='1' and t['wide']>t['tight']
     or name=='4plus_pair_rejects' and t['prediction']=='4plus' and t['wide']>t['tight']]
   if not g:continue
   n=len(g);j=sum(t['joined'] for t in g)
   pair=sum(credit(t['tight'],t['wide'],t['joined']) for t in g)
   whole=sum(credit(t['whole'],t['split'],t['joined']) for t in g)
   yield dict(cut=k,panel=panel,subset=name,n=n,joined=j,wide=n-j,pair=pair,whole=whole)

def exchange(alt,k):
 orig={t['left']:t for t in alt if t['here']}
 for scope in ('all','both','early','early_both'):
  for cond in ('all','same','same_head'):
   diffs=[]
   for left,t in orig.items():
    if 'early' in scope and not 5<=t['scan']<=113:continue
    if 'both' in scope and min(t['L'],t['R'])<2:continue
    other=[q for q in alt if not q['here'] and q['left']==left and (cond=='all' or q[cond]) and ('both' not in scope or q['R']>=2)]
    if not other:continue
    diffs.append((int(t['whole']>0),mean(int(q['whole']>0) for q in other),int(t['split']>0),mean(int(q['split']>0) for q in other)))
   if diffs:
    a,b,c,d=map(sum,zip(*diffs))
    yield dict(cut=k,scope=scope,cond=cond,n=len(diffs),whole=a,expected_whole=round(b,3),split=c,expected_split=round(d,3))

def main():
 data=list(segments(edition()))
 sums=[];changes=[];res=[]
 for k in (15,10,20):
  z,alt=controls(data,k)
  sums+=list(summary(z,k));changes+=list(exchange(alt,k));res+=alt
  if k==15:write(OUT/'hidden.tsv',z)
 write(OUT/'hidden-scores.tsv',sums);write(OUT/'exchange.tsv',res);write(OUT/'exchange-scores.tsv',changes)
if __name__=='__main__':main()

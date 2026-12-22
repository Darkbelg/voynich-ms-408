"""Preserve local overlap and disagreement without suggesting stroke correspondences."""
from assemble import *
from collections import defaultdict, Counter
def run():
 g=defaultdict(list);p=defaultdict(list)
 with open('new-spans.tsv') as f:
  for i,r in enumerate(csv.DictReader(f,delimiter='\t'),2):
   g[int(r['scan']),r['reader'],r['line']].append((i,bounds([r])))
 for i,r in enumerate(read('pending.csv'),2):p[int(r['scan'])].append((i,bounds([r]),r['status']))
 with ExitStack() as stack:
  save=table(stack,'support.csv','scan row scope x0 x1 status readers a_export_rows b_export_rows a_y b_y pending_csv_rows')
  totals=table(stack,'support-totals.csv','scan row scope paired_x_px a_only_x_px b_only_x_px vertically_disjoint_x_px neither_x_px x0 x1')
  for s in safe:
   for n,y in enumerate(ys[s],1):
    if scope(s,n)=='prior boundary':continue
    a,b=pairs[s];ga=g[s,a,str(n)];gb=g[s,b,str(n)]
    cuts=sorted({x for _,box in ga+gb for x in box[0::2]})
    if not cuts:cuts=list(safe[s])
    mins=min((v[1] for _,v in ga+gb),default=y-75)
    maxs=max((v[3] for _,v in ga+gb),default=y+75)
    c=Counter()
    for x,X in zip(cuts,cuts[1:]):
     def live(t):return [(i,k,K) for i,(j,k,J,K) in t if j<=x and X<=J]
     u,v=live(ga),live(gb)
     code='neither'
     if u and v:code='paired' if any(r<T and t<R for _,r,R in u for _,t,T in v) else 'vertically disjoint'
     elif u:code='a only'
     elif v:code='b only'
     c[code]+=X-x
     issue=' '.join(str(i) for i,(j,k,J,K),st in p[s] if x<J and j<X and k<maxs and mins<K)
     num=lambda u:' '.join(str(i) for i,k,K in u)
     yslices=lambda u:' '.join(f'{k}-{K}' for i,k,K in u)
     save([s,n,scope(s,n),x,X,code,' '.join(t for t,z in [(a,u),(b,v)] if z),num(u),num(v),yslices(u),yslices(v),issue])
    totals([s,n,scope(s,n),*[c[k] for k in ('paired','a only','b only','vertically disjoint','neither')],cuts[0],cuts[-1]])
if __name__=='__main__':run()

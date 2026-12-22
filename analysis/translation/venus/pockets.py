from common import *
from orders import whole
omit={121,130,131,134,156,191,193}
tail=('G57','G54')
def main():
    pp=pages()
    stars={(int(r['scan']),j):r['start'] for r in rows(HERE/'formulas/stars.tsv') if r['rule']=='group' and r['pooled']=='0' for j in range(int(r['start']),int(r['end'])+1)}
    finish=[];rep=[];groups=[];probes=[]
    for strict in (1,0):
        C=defaultdict(list)
        counts=Counter()
        for s,ll in pp.items():
            for l in ll:
                z=seq(l,strict)
                for i in range(len(l)-1):
                    w=z[i:i+2]
                    if not clean(l[i:i+2]):continue
                    counts[w]+=1
                    if i>=1 and strict and s not in omit and l[0].kind=='line' and clean(l[i-1:i+2]) and l[i-1].strict in ('G13.1','G13.2') and w[0]=='G57' and w[1] in ('G54','G799'):
                        finish.append(dict(**location(l[i-1:i+2]),slants=z[i-1],last=w[1],edge=int(i+2==len(l)),separate=int(l[i-1].after)))
                    if i<3 or z[i-2:i]==w or z[i+2:i+4]!=w or not clean(l[i-3:i+4]):continue
                    C[w].append((s,l,i))
        codes=set(C)|{tail}
        grouped=defaultdict(list)
        for s,ll in pp.items():
            for l in ll:
                z=seq(l,strict)
                for i in range(3,len(l)-1):
                    w=z[i:i+2]
                    if w not in codes or z[i-2:i]==w or not clean(l[i-3:i+2]):continue
                    n=1
                    while z[i+n*2:i+n*2+2]==w and clean(l[i+n*2:i+n*2+2]): n+=1
                    j=i+2*n
                    following=z[j:j+2] if clean(l[j:j+2]) else ()
                    mt=dict(scan=s,entry=stars.get((s,l[0].line),''),copies=n,at=i,after=j,
                        after_codes=string(following),ink=addr(l[i-3:j]),box=boxes(l[i-3:j]),kind=l[0].kind)
                    for mode in ('index','trial','line'):
                        if mode!='line' and not (whole(l,i-3,i,mode) and all(whole(l,k,k+2,mode) for k in range(i,j,2))):continue
                        key=(mode,w,z[i-3:i])
                        grouped[key].append(mt)
                        if w==tail and (n>1 or z[i-3:i]==('G75','G7a' if strict else 'G7','G13.2' if strict else 'G13')):
                            rep.append(dict(strict=strict,unit=mode,prefix=string(key[2]),**mt))
        for mode,w in product(('index','trial','line'),sorted(codes)):
            totals=Counter()
            for (method,word,prefix),ls in grouped.items():
                if method!=mode or word!=w:continue
                one=[a for a in ls if a['copies']==1];two=[a for a in ls if a['copies']==2]
                if not two:continue
                totals['following']+=len(two)
                if not one:continue
                pairs=list(product(one,two))
                same=[(a,b) for a,b in pairs if a['scan']==b['scan']]
                entry=[(a,b) for a,b in same if a['entry'] and a['entry']==b['entry']]
                for typ,subset in [('transfer',[(a,b) for a,b in pairs if a['scan']!=b['scan']]),('same',same),('entry',entry)]:
                    if not subset:continue
                    totals[typ]+=1
                    intact=[(a,b) for a,b in subset if len(a['after_codes'].split())==2 and a['after_codes']==b['after_codes']]
                    totals[typ+'_fixed']+=bool(intact)
                    if w==tail:
                        a,b=(intact or subset)[0]
                        probes.append(dict(strict=strict,unit=mode,scope=typ,prefix=string(prefix),pairs=len(subset),fixed=len(intact),
                                single=a['ink'],double=b['ink'],continuation_a=a['after_codes'],continuation_b=b['after_codes']))
            groups.append(dict(strict=strict,unit=mode,codes=string(w),windows=counts[w],repeated=len(C[w]),
                    **{a:totals[a] for a in 'following transfer transfer_fixed same same_fixed entry entry_fixed'.split()}))
    for k,data in [('pockets',rep),('pocket-scores',groups),('pocket-neighbours',probes),('pocket-edge',finish)]:save(D/(k+'.tsv'),data)
    print(Counter((a['slants'],a['last'],a['edge']) for a in finish))
if __name__=='__main__':main()

"""Two adjacent copies, their neighbours and all corresponding four-unit windows."""
from change import *
A=('G2','G87','G54')
rival=('G2','G87','G63')
B=('G87','G3','G75')
C=('G87','G3','G13.2')
def key(c):return c in [C,('G87','G13.2')]
def similar(a,b):
    if min(len(a),len(b))<2:return False
    if len(a)==len(b):return a==b
    if len(a)>len(b):a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(1,len(b)-1))
def agree(t,u):
    a,b=t
    c,d=u
    return min(len(a),len(c))>=4 and a[1:]==c[1:] and similar(b,d)
def table(pp,mode,style):
    belongs={int(w):r['context'] for r in rows(HERE/'contexts.tsv') for w in r['words'].split()}
    names={r['context']:r['drawings'][0] for r in rows(HERE/'contexts.tsv')}
    grouped=defaultdict(list)
    everything=[]
    follow=defaultdict(list)
    for s,ll in pp.items():
        for l in ll:
            U=list(units([l],mode))
            Q=[encode(u,style) for u in U]
            good=[clean(u) for u in U]
            for i,(a,b) in enumerate(zip(Q,Q[1:])):
                r=U[i:i+4]
                ref=sum(r,[])
                labs={belongs.get(m.word,'-') for m in ref}
                lab=labs.pop() if len(labs)==1 else '-'
                g=names.get(lab,'-') if l[0].kind=='line' else '-'
                if good[i] and good[i+1] and l[0].kind=='line':
                    follow[s].append((a,b))
                if (a!=b or len(a)<3) and (a,b)!=(rival,A):continue
                c,d=(Q[i+2:i+4]+[(),()])[:2]
                ok=all(good[i:i+4])
                rec=dict(mode=mode,style=style,place=lab,collection=g,kind=l[0].kind,slot=i+1,total=len(Q),eligible=int(ok and len(r)==4 and a==b),
                         first=string(a),second=string(b),third=string(c),fourth=string(d),
                         next_match=int(len(c)==4 and c[0] in heads and c[1:]==B),last_match=int(key(d)),**location(ref))
                everything.append(rec)
                if rec['eligible']:grouped[a].append((rec,(c,d)))
    return everything,grouped,follow
def cross(grouped,follow):
    for a,v in grouped.items():
        for (r,t),(s,u) in combinations(v,2):
            if r['scan']==s['scan']:continue
            if s['collection']=='H' and r['collection']=='F':r,t,s,u=s,u,r,t
            comp=r['collection']+s['collection']
            f1,f2=follow[r['scan']],follow[s['scan']]
            p=''
            if comp=='HF':
                m=Counter(x for x in f1 if len(x[0])>=4 and len(x[1])>=2)
                n=Counter(x for x in f2 if len(x[0])>=4 and len(x[1])>=2)
                p=sum(x*y for k,x in m.items() for j,y in n.items() if agree(k,j))/(len(f1)*len(f2))
            yield dict(mode=r['mode'],style=r['style'],collection=comp,first=r['first'],left=r['place'],right=s['place'],
                   left_ink=r['ink'],right_ink=s['ink'],third_left=r['third'],third_right=s['third'],fourth_left=r['fourth'],fourth_right=s['fourth'],
                   same3=int(t[0]==u[0]),tail3=int(len(t[0])>=4 and t[0][1:]==u[0][1:]),same4=int(t[1]==u[1]),near4=int(similar(t[1],u[1])),
                   close=int(agree(t,u)),exact=int(t==u),same_scan_chance=p)
def links():
    dr=plants()
    ids=defaultdict(list)
    for r in rows(HERE/'contexts.tsv'):
        for k in r['drawings'].split():
            if 'plant' in dr[k]:ids[dr[k]['plant']].append((k[0],r['context']))
    return {(a,b) for n,v in ids.items() for i,a in v for j,b in v if i=='H' and j=='F'}
def process(pp):
    allr=[];cc=[];ss=[]
    conn=links()
    total=Counter(r['drawings'][0] for r in rows(HERE/'contexts.tsv'))
    print(total,conn)
    for mode,style in product(['index','trial'],styles):
        rr,gg,ff=table(pp,mode,style)
        allr+=rr
        tests=list(cross(gg,ff))
        cc+=tests
        for corpus in ['HF','rest','all']:
            v=[r for r in tests if corpus=='all' or (r['collection']=='HF')==(corpus=='HF')]
            exact={(r['left'],r['right']) for r in v if r['close']}
            ss.append(dict(mode=mode,style=style,corpus=corpus,pairs=len(v),**{k:sum(r[k] for r in v) for k in ('same3','tail3','same4','near4','close','exact')},
               within_scan_expected=sum(r['same_scan_chance'] for r in v) if corpus=='HF' else '',
               distinct=len(exact) if corpus=='HF' else '',linked=len(exact&conn) if corpus=='HF' else '',
               random_expected=len(conn)*len(exact)/(total['H']*total['F']) if corpus=='HF' else ''))
    put('doubles',allr);put('comparison',cc);put('totals',ss)
if __name__=='__main__':process(pages())

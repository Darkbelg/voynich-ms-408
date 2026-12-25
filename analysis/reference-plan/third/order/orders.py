"""Use the current visual book in physical reading order, retaining G13 whole."""
from pathlib import Path
from collections import defaultdict
from itertools import combinations, product
import sys,csv
D=Path(__file__).resolve().parent
A=D.parents[2]
T=A/'translation'
C=A/'dictionary/10-review/visual/symbols/current'
sys.dont_write_bytecode=True
sys.path.insert(0,str(T))
import corpus as book

def out(name,rows):
    data=list(rows)
    with (D/(name+'.tsv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),delimiter='\t',lineterminator='\n')
        w.writeheader(); w.writerows(data)
def join(s):return ' '.join(map(str,s))

V=lambda k:f'V{int(k):02}'
slots={f'F{int(x["drawing"]):03}':x for x in book.rows(A/'recipe-parallels/formulas/slots.tsv') if x['drawing']}
blocks={V(x['vessel']):x for x in book.rows(T/'paired_labels/mapping.tsv') if int(x['first'])}
ban={int(w) for x in book.rows(T/'labels/queries.tsv') for w in x['words'].split()}|{int(x['run']) for x in book.rows(T/'vessels/inscriptions.tsv') if x['run']}
labels={x['id']:x for x in book.rows(T/'labels/register.tsv') if x['label_id'] and not (x['tentative'] or x['open']) and x['id'] in slots and V(slots[x['id']]['canister']) in blocks}
positions=defaultdict(list)
for x in book.rows(C/'locations.tsv'):
    if int(x['word']) in ban:positions[x['word']].append(x)
bands=defaultdict(list);full={}; own={}
for k,x in labels.items():
    mm=[m for w in x['words'].split() for m in positions[w]]
    assert x['codes']==join(m['code'] for m in mm) and x['ink']==join(m['ink'] for m in mm)
    assert all(m['tentative']=='0' and m['code'] for m in mm)
    full[k]=tuple(x['codes'].split())
    bands[int(slots[k]['band'])].append(k)
    own[k]=V(slots[k]['canister'])
for keys in bands.values():keys.sort(key=lambda k:int(slots[k]['slot']))
queries=defaultdict(dict)
qtab=[]
for band,keys in bands.items():
    for k in keys:
        x=labels[k]; f=full[k]
        if x['status']!='clear' or len(f)<4:continue
        queries['complete'][k]=f
        for n in (3,2):
            cut=next((i for i in range(n,len(f)) if not any(k!=j and full[j][:i]==f[:i] for j in keys)),None)
            if cut is None or 'G75' in f[cut-1:cut+1]:continue
            queries[f'curl{n}'][k]=f[:cut]+('G75',)
            queries[f'bare{n}'][k]=f[:cut]
for mode,Q in queries.items():
    for k,q in Q.items():
        x=labels[k]
        qtab.append(dict(mode=mode,id=k,band=slots[k]['band'],block=own[k],scan=x['scan'],folio=x['folio'],box=x['label_box'],ink=x['ink'],length=len(full[k]),preserved=len(q)-int(mode.startswith('curl'))))
out('queries',qtab)
needed={q for Q in queries.values() for q in Q.values()}
lengths={len(q) for q in needed}
hits=defaultdict(list)
pp=book.pages()
for v,b in blocks.items():
    mm=[m for line in pp[int(b['scan'])] if line[0].kind=='line' and int(b['first'])<=line[0].line<=int(b['last']) for m in line]
    assert len({(m.ink,m.part) for m in mm})==len(mm)
    for i in range(len(mm)):
        for n in sorted(lengths):
            a=mm[i:i+n]
            if len(a)!=n or any(not m.certain or m.word in ban for m in a):break
            q=book.seq(a,False)
            if q not in needed:continue
            gaps=[];wrap=0;ok=True
            for m,r in zip(a,a[1:]):
                if m.line!=r.line:
                    if r.line!=m.line+1:ok=False
                    wrap+=1
                elif m.seg!=r.seg:ok=False
                else:gaps.append(max(m.box[0]-r.box[2],r.box[0]-m.box[2],r.box[1]-m.box[3],m.box[1]-r.box[3]))
            if not ok or wrap>1 or max(gaps,default=0)>150:continue
            h=dict(target=v,scan=b['scan'],panel=b['panel'],start=i,end=i+n-1,lines=join(dict.fromkeys(m.line for m in a)),ink=book.addr(a),box=book.boxes(a),wrap=wrap,outer=int(a[0].before and a[-1].after),maxgap=max(gaps,default=0),run_edges=sum(m.after for m in a[:-1]))
            hits[q].append(h)
out('hits',(dict(mode=mode,id=k,home=own[k],**h) for mode,Q in queries.items() for k,q in Q.items() for h in hits[q]))
pairs=[];summary=[]
for mode,Q in queries.items():
    for test,select in [('window',lambda h:not h['wrap']),('close',lambda h:not h['wrap'] and h['maxgap']<=5),('outer',lambda h:not h['wrap'] and h['outer']),('wrap',lambda h:True)]:
        avail={k:[h for h in hits[q] if select(h)] for k,q in Q.items()}
        group=[]
        for band,keys in bands.items():
            for a,b in combinations([k for k in keys if k in Q],2):
                if Q[a]==Q[b] or set(labels[a]['ink'].split()) & set(labels[b]['ink'].split()):continue
                home=own[a]
                assert own[b]==home
                fw=set();rv=set()
                for h,j in product(avail[a],avail[b]):
                    if h['target']!=j['target']:continue
                    if h['end']<j['start']:fw.add(h['target'])
                    if j['end']<h['start']:rv.add(h['target'])
                other={v for v in blocks if v!=home and blocks[v]['panel']==blocks[home]['panel']}
                group.append(dict(mode=mode,test=test,band=band,home=home,left=a,right=b,n_a=len(avail[a]),n_b=len(avail[b]),forward=join(sorted(fw)),reverse=join(sorted(rv)),own=int(home in fw),back=int(home in rv),other_same=len(fw&other),other_options=len(other),wrong=len(fw-{home}),wrong_reverse=len(rv-{home})))
        pairs+=group
        count=lambda key:sum(t[key] for t in group)
        summary.append(dict(mode=mode,test=test,labels=len(Q),anywhere=sum(bool(s) for s in avail.values()),local=sum(any(h['target']==own[k] for h in s) for k,s in avail.items()),pairs=len(group),both_anywhere=sum(t['n_a']>0 and t['n_b']>0 for t in group),own=count('own'),back=count('back'),other_same=count('other_same'),other_options=count('other_options'),wrong=count('wrong'),wrong_reverse=count('wrong_reverse'),wrong_options=len(group)*(len(blocks)-1)))
out('pairs',pairs);out('summary',summary)

"""Recount adjacent pairs and layout associations on the pages named in SI Table 1."""
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / 'originals/voynich.nu/data'
OUT = HERE / 'results'
OUT.mkdir(exist_ok=True)
TRAIN = '57r 66r 75r 75v 78r 84v 89r2 103r 111r 113r 114r 114v 115r 116r'.split()
TEST = '26r 33v 40r 46v 94r'.split()
PAGES = TRAIN + TEST
# Supplementary Table 2, supplemented by Extended Data Fig. 1 in the main run.
TABLE = {x:c for c,row in {
    'Q':'D1', 'S':'C2 C3', 'O':'A1 E1 F2', 'A':'A3', 'K':'Q1 Q2 P1 P2 Qa Pa',
    'C':'K1 L1', 'E':'J1 K2 M1', 'D':'B1', 'Y':'A2', 'L':'B2 C1 B3', 'N':'F1 G1 H1 B4'
}.items() for x in row.split()}
EXTRA = {'Ba':'D','Aa':'A','Ab':'Y','E2':'O'}
LIG = 'U1 U2 T1 T2'.split()

def edge(step):
    return ''.join(sorted(step))

# Shared borders traced from Fig. 3a and the five supplementary links in 3b.
WALLS = set(map(edge,'QO SO SA AN OL AL OA OK OD AK AD KC KE KY DC DE DY CE EY'.split()))
GLIDES = set('EO EA CO CA CY YC'.split())
ALL = WALLS | set(map(edge,GLIDES))
assert len(WALLS)==19 and len(ALL)==24

def write(name, rows):
    with (OUT/name).open('w',newline='') as out:
        obj=csv.DictWriter(out,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        obj.writeheader()
        obj.writerows(rows)

def lines():
    pages=defaultdict(list)
    for num,raw in enumerate((DATA/'sta/RF1b.txt').read_text().splitlines(),1):
        m=re.fullmatch(r'<f([^.>]+)\.([^,>]+),([@+=*]P.)>\s+(.+)',raw)
        if not m or m[1] not in PAGES:
            continue
        s=re.sub(r'<@H=\d>','',m[4])
        assert re.fullmatch(r'(?:[A-Z][A-Za-z0-9]|[.,]|<->)+',s),raw
        pages[m[1]].append((num,m[3],s))
    assert set(pages)==set(PAGES)
    return pages

def counts(pages, extra, lig, comma, star):
    code = TABLE | (EXTRA if extra else {}) | {x:lig for x in LIG}
    bag,totals=defaultdict(Counter),defaultdict(Counter)
    skipped=Counter()
    for page in PAGES:
        for num,locus,s in pages[page]:
            if locus.startswith('*') and not star:
                continue
            for raw in re.split(r'\.|<->', s):
                for w in (raw.split(',') if comma=='split' else [raw]):
                    if not w: continue
                    totals[page]['candidates']+=1
                    if ',' in w and comma=='omit': continue
                    tok=re.findall('..',w.replace(',',''))
                    if not all(t in code for t in tok):
                        skipped.update(t for t in tok if t not in code)
                        continue
                    seq=''.join(code[t] for t in tok)
                    totals[page]['kept']+=1
                    totals[page]['exits']+=seq[-1] in 'YLN'
                    bag[page].update(i+j for i,j in zip(seq,seq[1:]))
    return bag,totals,skipped

def aggregate(rows,keys):
    return sum((rows[p] for p in keys), Counter())

def score(bag,totals,fit,test):
    trainsteps=aggregate(bag,fit)
    pairs=Counter()
    for k,n in trainsteps.items():
        if k[0]!=k[1]: pairs[edge(k)]+=n
    ranked=sorted(pairs,key=lambda x:(-pairs[x],x))
    assert len(ranked)>=24
    sample=aggregate(bag,test)
    v=aggregate(totals,test)
    nonself={k:n for k,n in sample.items() if k[0]!=k[1]}
    accepted=lambda edges:sum(n for k,n in nonself.items() if edge(k) in edges)
    v['self']=sum(sample.values())-sum(nonself.values())
    v['changes']=sum(nonself.values())
    v['walls']=accepted(WALLS)
    v['top19']=accepted(ranked[:19])
    v['directed_glides_plus_walls']=v['walls']+sum(sample[k] for k in GLIDES)
    v['all24']=accepted(ALL)
    v['top24']=accepted(ranked[:24])
    return dict(v),ranked,pairs,sample

def compare(pages):
    results=[]
    controls=[]
    for extra,lig,comma,star in [(True,'CK','omit',True),(False,'CK','omit',True),
        (True,'C','omit',True),(True,'CK','split',True),(True,'CK','join',True),
        (True,'CK','omit',False)]:
        opt=dict(mapping='union' if extra else 'table',compound=lig,doubtful=comma,starP=int(star))
        bag,totals,skipped=counts(pages,extra,lig,comma,star)
        primary=not results
        row,ranked,pairs,sample=score(bag,totals,TRAIN,TEST)
        results.append(dict(**opt,scope='five named validation',**row))
        if primary:
            write('pairs.tsv',[dict(pair=k,train=pairs[k],test_forward=sample[k],test_reverse=sample[k[::-1]],
                  wall=int(k in WALLS),glide=int(k in ALL-WALLS),common24=int(k in ranked[:24]))
                  for k in ranked+sorted(({edge(k) for k in sample if k[0]!=k[1]} | ALL)-set(ranked))])
            write('unmapped.tsv',[dict(code=k,occurrences=n) for k,n in skipped.most_common()])
        # Post hoc comparison prompted by Sec. "Planar gating", p. 4.
        for drop in ['-',*'LQSOAKCEDYN','YLN']:
            reduced={p:Counter({k:v for k,v in bag[p].items() if k[0] not in drop}) for p in PAGES}
            stats,order,dist,_=score(reduced,totals,TRAIN,TEST)
            picks=set(order[:24])
            same=sum(set(score(reduced,totals,[t for t in TRAIN if t!=p],[p])[1][:24])==ALL for p in TRAIN)
            controls.append(dict(**opt,drop_after=drop,common=len(picks & ALL),only_list=' '.join(sorted(picks-ALL)),
                only_diagram=' '.join(sorted(ALL-picks)),train_24=dist[order[23]],train_25=dist[order[24]],
                identical_13_page_fits=same,validation_changes=stats['changes'],diagram=stats['all24'],frequency=stats['top24']))
            if primary and drop=='L':
                write('after-L.tsv',[dict(rank=i+1,pair=k,train=dist[k],diagram=int(k in ALL))
                    for i,k in enumerate(order)])
        loo=[]
        for p in PAGES:
            fit=TRAIN if p in TEST else [t for t in TRAIN if t!=p]
            record,*_=score(bag,totals,fit,[p])
            loo.append(dict(page='f'+p,role='validation' if p in TEST else 'discovery',**record))
        if primary:write('pages.tsv',loo)
        other={k:sum(r[k] for r in loo[:len(TRAIN)]) for k in row}
        results.append(dict(**opt,scope='fourteen discovery leave-one-page-out',**other))
    write('coverage.tsv',results)
    write('controls.tsv',controls)
    for r in results:
        print(*list(r.values())[:5],r['kept'],r['changes'],*(f"{r[k]/r['changes']:.2%}" for k in
            ['walls','top19','directed_glides_plus_walls','all24','top24']))

def layout(pages):
    # Compare clear final groups with internal groups on the SAME continuing rows.
    # No class map, no fixups for unfamiliar signs. Exclude one-group rows.
    rows=[]
    for p in PAGES:
        for (num,tag,s),(nnext,tagnext,_) in zip(pages[p],pages[p][1:]):
            if tagnext[0]!='+' or nnext!=num+1 or tag[1:]!=tagnext[1:]: continue
            if s.endswith('<->'):continue
            groups=[x for x in re.split(r'\.|<->',s) if x]
            if len(groups)<2 or ',' in groups[-1]: continue
            for i,raw in enumerate(groups):
                if ',' in raw:continue
                rows.append(dict(page='f'+p,line=num,locus=tag,ordinal=i+1,rf=raw,
                         row_end=int(i==len(groups)-1),curl=int(raw[-2:] in ['B3','B4']),
                         no_drawing=int('<->' not in s)))
    write('layout.tsv',rows)
    summary=[]
    for scope,pp in [('discovery',TRAIN),('validation',TEST),('combined',PAGES)]+[(p,[p]) for p in PAGES]:
        for no_drawing in [0,1]:
            subset=[r for r in rows if r['page'][1:] in pp and (not no_drawing or r['no_drawing'])]
            row=dict(scope=scope,exclude_drawings=no_drawing)
            for k,n in [('end',1),('other',0)]:
                g=[r for r in subset if r['row_end']==n]
                row[k]=len(g)
                row[k+'_curl']=sum(r['curl'] for r in g)
            summary.append(row)
    write('margins.tsv',summary)
    print(summary[:6])

if __name__=='__main__':
    pages=lines()
    compare(pages)
    layout(pages)


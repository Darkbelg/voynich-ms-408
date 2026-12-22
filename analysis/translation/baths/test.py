"""Reproduce the four contrasts in prediction.md from the book's current export."""
from collections import defaultdict, Counter
from csv import DictReader,writer
from pathlib import Path
from statistics import mean
from itertools import product,combinations
from math import log
import sys
D=Path(__file__).resolve().parent
A=D.parents[1]
C=A/'dictionary/10-review/visual/symbols/current'
def data(path,sep='\t'):
    with path.open() as f:
        yield from DictReader(f,delimiter=sep)
def save(name,headers,rows):
    with (D/(name+'.tsv')).open('w') as f:
        w=writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(headers.split())
        w.writerows(rows)

pool=[135,136,141,142]
single=[138,139,140,143,144]
otherpool=[147,148,153,154]
othersingle=[145,146,150,151,152]
sky=list(range(121,127))
circle=[127,128,129,130]
morecircle=[131,132,133,134]
drink=[4,74,93]
waterplants=[7,43,72,12,113,32,172]
uterus=[12,113,32,172]
drugs=list(range(175,183))
stars=list(range(183,206))
train=pool+single+circle+drink+[6]
discovery='--select' in sys.argv
index={int(x['order']):x for x in data(A.parent/'index.csv',',')}
loc=defaultdict(list)
for r in data(C/'locations.tsv'):
    if not discovery or int(r['scan']) in train:
        loc[r['word']].append(r)
def key(m):
    return m['code']+('('+m['slants']+')' if m['code']=='G13' else '')
words={}
count=defaultdict(Counter)
shapes=defaultdict(Counter)
for w in data(C/'words.tsv'):
    s=int(w['scan'])
    if w['status']!='comparable' or (discovery and s not in train):continue
    marks=loc[w['word']]
    assert all(m['status']=='form' for m in marks)
    assert [m['ink'] for m in marks]==w['ink'].split(),w['word']
    seq=tuple(map(key,marks))
    words[w['word']]=w
    count[s][seq]+=1
    shapes[s].update(seq)
def freq(s,k):return count[s][k]/sum(count[s].values())
def coverage(ss,k):return sum(count[s][k]>0 for s in ss)/len(ss)
def rate(ss,k):return mean(freq(s,k) for s in ss)
def rank(k,name):
    if name=='bath' and coverage(pool,k)>=.5:
        return coverage(pool,k)-coverage(single,k),rate(pool,k)-rate(single,k)
    if name=='water' and count[6][k] and coverage(pool,k)>=.5:
        return coverage(pool+single,k),rate(pool+single,k)
    if name=='woman':
        scores=[coverage(x,k) for x in (pool,single,circle)]
        if min(scores):return min(scores),sum(scores),rate(pool+single+circle,k)
    if name=='womb' and coverage(drink,k)>=2/3:
        return coverage(drink,k),rate(drink,k)
candidates={k for s in train for k in count[s] if 3<=len(k)<=8}
chosen={}
scores=[]
for name in ['bath','woman','water','womb']:
    ranks={k:rank(k,name) for k in candidates if rank(k,name)}
    print(name,len(ranks),'eligible')
    for i,k in enumerate(sorted(ranks,key=lambda k:(tuple(-v for v in ranks[k]),-len(k),k)),1):
        if i==1:
            print('winner',k,ranks[k],[(s,count[s][k]) for s in train])
            chosen[name]=k
        scores.append((name,i,' '.join(k),' '.join(str(v) for v in ranks[k])))
save('selection','hypothesis rank groups scores',scores)
if discovery:sys.exit(0)
# Match without looking at whether a control contains a target run.
catalog=list(data(A/'herbal-index/voynich.tsv'))
num=Counter(int(p['scan']) for p in catalog)
eligible={int(p['scan']) for p in catalog if p['id'].startswith('H') and p['position']=='whole' and num[int(p['scan'])]==1}
eligible-=set(train+waterplants)
def dis(a,b):
    def rel(s,k):return shapes[s][k]/sum(shapes[s].values())
    return abs(log(sum(count[a].values())/sum(count[b].values())))+sum(abs(rel(a,k)-rel(b,k)) for k in set(shapes[a]) | set(shapes[b]))
paired={}
for a in waterplants:
    b=min(eligible,key=lambda b:(dis(a,b),b))
    eligible.remove(b)
    paired[a]=b
print('pairs',paired)
save('matched','target control runs_target runs_control distance',[(a,b,count[a].total(),count[b].total(),dis(a,b)) for a,b in paired.items()])
def test(name,g,h=None):
    k=chosen[name]
    if h is None:
        h=[paired[s] for s in g]
        partitions=([a if flag else b for (a,b),flag in zip(zip(g,h),bits)] for bits in product([0,1],repeat=len(g)))
    else:
        partitions=combinations(g+h,len(g))
    delta=rate(g,k)-rate(h,k)
    values=[rate(a,k)-rate(sorted(set(g+h)-set(a)),k) for a in partitions]
    hits=sum(x>=delta-1e-12 for x in values)
    print(name,g,h,delta,hits,len(values),min(1,4*hits/len(values)))
    return (name,' '.join(k),' '.join(map(str,g)),' '.join(map(str,h)),rate(g,k),rate(h,k),delta,hits,len(values),min(1,4*hits/len(values)))
save('tests','hypothesis groups target controls mean_target mean_control difference tail all corrected',[
    test('bath',otherpool,othersingle),test('woman',morecircle,sky),test('water',waterplants),test('womb',uterus)])
sets={'pools_early':pool,'individual_early':single,'pools_reserved':otherpool,'individual_reserved':othersingle,'text': [137],'mixed':[149],'diagrams':sky,'figures_early':circle,'figures_reserved':morecircle,'lily':[6],'drink':drink,'water_plants':waterplants,'water_controls':list(paired.values()),'uterine_bath_plants':uterus,'uterine_controls':[paired[x] for x in uterus],'vessel_pages':drugs,'stars':stars,'single_plants':sorted(eligible|set(paired.values()))}
for k in dict.fromkeys(chosen.values()):
    print(k)
    for title,ss in sets.items():
        print(title,','.join(str(count[s][k]) for s in ss),sum(count[s][k] for s in ss),round(1000*rate(ss,k),2))
def describe(k):return ' '.join(n for n,v in chosen.items() if k==v)
def classify(s):return ' '.join(n for n,v in sets.items() if s in v)
def addr(s):
    v=index[s]
    return v['yale_label'],'../../../'+v['file'],v['yale_original_url'],v['sha256']
save('scans','scan class folio local original sha256',[(s,classify(s),*addr(s)) for s in sorted(count)])
# Extend the search to exact embedded runs or a different division on the same segment.
# Use the export's segment order only inside blocks of consecutive comparable runs.
blocks=[]
skip=True
for w in data(C/'words.tsv'):
    ident=w['word']
    if ident not in words:
        skip=True
        continue
    idx=int(w['scan']),w['segment']
    if skip or idx!=previous or int(ident)!=int(last)+1 or w['before']=='start' or end=='end':
        blocks.append([])
    blocks[-1]+=loc[ident]
    skip=False
    previous,last,end=idx,ident,w['after']
occs=[]
tally=defaultdict(Counter)
for block in blocks:
    seq=tuple(map(key,block))
    s=int(block[0]['scan'])
    for k in dict.fromkeys(chosen.values()):
        for i in range(len(block)-len(k)+1):
            t=seq[i:i+len(k)]
            if k!=t:continue
            part=block[i:i+len(k)]
            ids=list(dict.fromkeys(m['word'] for m in part))
            cat='across' if len(ids)>1 else 'whole' if len(k)==len(loc[ids[0]]) else 'inside'
            tally[s,k][cat]+=1
            if cat=='whole' and any(m['tentative']=='1' for m in part):tally[s,k]['tentative']+=1
            if cat=='whole' and any(m['variant'] or m['return_variant'] for m in part):tally[s,k]['variant']+=1
            boxes=[list(map(int,m['box'].split())) for m in part]
            rect=' '.join(map(str,[fn(b[j] for b in boxes) for j,fn in enumerate([min,min,max,max])]))
            gaps=' '.join(str(b[0]-a[2]) for a,b in zip(boxes,boxes[1:]))
            def att(key):return '|'.join(m[key] or '-' for m in part)
            occs.append([describe(k),' '.join(k),cat,s,part[0]['folio'],' '.join(ids),att('ink'),att('aliases'),att('part'),att('variant'),att('return_variant'),att('contact'),att('tentative'),rect,gaps,att('box'),*addr(s)[1:3],f'../../reading-book/index.html#{s}/{part[0]["ink"]}/0'])
save('matches','hypothesis groups match scan folio words ink aliases parts variants return_variant contact tentative rectangle gaps boxes local original reading_book',occs)
def checks(s,k):
    d=tally[s,k]
    assert d['whole']==count[s][k],(s,k,d['whole'],count[s][k])
    return [d[c] for c in ['whole','tentative','variant','inside','across']]
save('all_counts','hypothesis groups scan class runs whole tentative_whole variant_whole inside across',[(describe(k),' '.join(k),s,classify(s),count[s].total(),*checks(s,k)) for k in dict.fromkeys(chosen.values()) for s in sorted(count)])
save('summary','hypothesis groups class scans runs whole tentative_whole variant_whole inside across pages_with_whole per_1000_pages_equal',[(describe(k),' '.join(k),title,len(ss),sum(count[s].total() for s in ss),*map(sum,zip(*(checks(s,k) for s in ss))),sum(bool(count[s][k]) for s in ss),round(1000*rate(ss,k),3)) for k in dict.fromkeys(chosen.values()) for title,ss in sets.items()])

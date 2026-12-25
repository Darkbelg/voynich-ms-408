"""Additional comparisons. Run after evaluate.py, preserving book divisions."""
from evaluate import a, d, collect, table, save, sign, cat, Counter, defaultdict
from itertools import groupby
import unicodedata as ud
def study(words,runs,segs):
    loc={int(r['word']):(int(r['scan']),r['entry']) for r in table(d.parent/'writer/locations.tsv')}
    # Mapping ranges describe physical lines. A line may have several
    # segments, particularly on f99v. Use the actual members of each line.
    vessel={}
    for r in table(a/'translation/paired_labels/blocks.tsv'):
        for w in r['words'].split():
            k=int(w)
            assert vessel.setdefault(k,(int(r['scan']),r['vessel']))==(int(r['scan']),r['vessel'])
    assert vessel[17602208]==(176,'V24') and vessel[17603005]==(176,'V25')
    visits=defaultdict(set)
    data=[r for r in table(d/'matches.tsv') if r['mode']=='strict' and r['direction']=='remove' and r['ending'] in ('G75','G13.2')]
    for r in data:
        membership=loc if int(r['scan'])>=183 else vessel
        keys={membership.get(int(w)) for w in r['words'].split()}
        if len(keys)==1 and None not in keys:
            visits[r['caption'],r['ending']].add(cat(keys.pop()))
    rows=[]
    for name in sorted(set(r['caption'] for r in data)):
        def part(e):return [r for r in data if r['caption']==name and r['ending']==e]
        x,y=part('G75'),part('G13.2')
        if x and y:
            rows.append([name,x[0]['base'],len(x),len(y),*(
                sum(r['style']=='attached' and r['exterior_firm']=='1' for r in p) for p in (x,y)),
                ', '.join(sorted(visits[name,'G75']&visits[name,'G13.2']))])
    save('pairs','caption base curl return firm_attached_curl firm_attached_return same_entry',rows)
    full={w:tuple(sign(m,False) for m in ms) for w,ms in runs.items()}
    caption={int(w) for r in table(a/'translation/labels/queries.tsv') for w in r['words'].split()}
    endings=defaultdict(Counter)
    numerals=defaultdict(lambda:defaultdict(list))
    attached=defaultdict(lambda:defaultdict(list))
    series=[]
    for (s,k),ms in segs.items():
        ids=list(dict.fromkeys(m['word'] for m in ms))
        area='stars' if 183<=s<=205 and all(m['line'] is not None for m in ms) else 'ingredients' if s in [161,162,163,164,*range(175,183)] and int(k)<100 and len(ids)>=4 and (s!=164 or all(m['panels']==[1] for m in ms)) else None
        if not area:continue
        terms=[full.get(w,()) if w not in caption else () for w in ids]
        if area=='stars':
            for value,block in groupby(zip(ids,terms),lambda it:len(it[1])>1 and it[1][-1]=='G75'):
                if value:
                    z=[w for w,t in block]
                    series.append((s,k,len(z),cat(z)))
        for j,t in enumerate(terms):
            if len(t)>1:endings[cat(t[:-1])][t[-1]]+=1
            if len(t)>1 and t[-1] in ('G54','G64','G75') and j+1<len(ids) and terms[j+1]:
                attached[cat(t[:-1]),cat(terms[j+1])][t[-1]].append(ids[j])
            if len(t)==1 and t[0] in ('G54','G64','G75') and j and j+1<len(ids) and terms[j-1] and terms[j+1]:
                numerals[cat(terms[j-1]),cat(terms[j+1])][t[0]].append(ids[j])
    save('series','scan segment length words',series)
    for title,screen in [('numerals',numerals),('attached',attached)]:
        save(title,'left right G54 G64 G75',[[*k,*[cat(v.get(j,[])) for j in ('G54','G64','G75')]] for k,v in screen.items()])
        print(title,len(screen),Counter(len(v) for v in screen.values()),[sum(len(v.get(j,[])) for v in screen.values()) for j in ('G54','G64','G75')])
    print('series',sum(x[2] for x in series),sum(x[2]>=5 for x in series),max(x[2] for x in series))
    bases={r['base'] for r in data}
    groups=[]
    for r in rows:
        t=r[1].split()
        c=[k for k,v in endings.items() if k not in bases and len(k.split())==len(t) and k.split()[-1]==t[-1] and v['G75']]
        groups.append((r[0],len(c),sum(endings[k]['G13.2']>0 for k in c)))
    save('comparison','caption other_bases_with_curl also_return',groups)
    f=(a/'germanic/ref/data/ref_F120_expanded.txt').read_text()
    terms=''.join(c for c in ud.normalize('NFKD',f.lower()) if not ud.combining(c)).replace('ß','ss').split()
    bits=['wass' in t or 'waz' in t for t in terms]
    print('German',len(terms),sum(bits),max(len(list(g)) for k,g in groupby(bits) if k))
    print('German pairs',[(i,terms[i:i+4]) for i in range(len(bits)-3) if bits[i] and any(bits[i+1:i+4])][:6])
if __name__=='__main__':study(*collect())

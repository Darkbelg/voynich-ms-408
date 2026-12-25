"""Count stable written elements against published ruler tables. No search for degree order."""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations
import csv, sys, hashlib
H=Path(__file__).resolve().parent
A=H.parents[2]
sys.path.insert(0,str(A/'handmer'))
from book import collect,table

def save(name,headers,rows):
    with (H/name).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(headers.split())
        out.writerows(rows)

def sources():
    files={p.name:p for p in (H/'prior').rglob('*') if p.is_file()}
    rows=[]
    for r in table(A/'bouchard-overlap/sources.csv',','):
        if '2026-12-14-degres-et-astres/' in r['local_path'] and Path(r['local_path']).name in files:
            p=files.pop(Path(r['local_path']).name)
            assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
            rows.append([p.relative_to(H),r['original_url'],r['publisher'],r['retrieval_date'],r['commit'],r['sha256']])
    assert not files
    save('sources.tsv','path url publisher retrieval_date commit sha256',rows)
sources()
wheels={'70v1':'Aries','71r':'Aries','71v':'Taurus','72r1':'Taurus','72r2':'Gemini',
        '72r3':'Cancer','72v2':'Virgo','72v1':'Libra','73r':'Scorpio','73v':'Sagittarius'}
signs=list(dict.fromkeys(wheels.values()))
needs=defaultdict(lambda:defaultdict(Counter))
for r in table(H/'prior/resultats/01-tables/degrees.csv',','):
    if r['sign'] in signs and r['table']!='one':
        needs[r['table']][r['planet']][r['sign']]+=1
for req in needs.values():
    assert all(sum(x[s] for x in req.values())==30 for s in signs)
save('targets.tsv','table planet '+' '.join(signs),
     [[k,p,*[v[s] for s in signs]] for k,req in needs.items() for p,v in sorted(req.items())])
words,runs,segments=collect()
sample=defaultdict(list)
records=[]
for r in table(A/'reference-plan/third/zodiac/labels.tsv'):
    f=r['position'].split('-')[0]
    if f not in wheels:continue
    s=wheels[f]
    ids=list(map(int,r['runs'].split()))
    ok=bool(ids) and all(v in runs for v in ids)
    assert ok==(r['complete']=='1'),r
    ms=[m for v in ids for m in runs.get(v,[])] if ok else []
    if ok:
        assert ' '.join(str(m['id'])+('/'+str(m['part']) if m['part'] else '') for m in ms)==r['locations']
    sample[s].append(ms)
    records.append([s,r['position'],r['runs'],r['complete'],r['first'],r['last'],r['box'],
                    ' '.join(m['code'] for m in ms),r['variants']])
assert all(len(sample[s])==30 for s in signs)
save('slots.tsv','sign position runs comparable first last box G_numbers variants',records)

def subsequences(ms,mode):
    a=tuple(m['code'] if mode=='pooled' else (m['variant'] or m['code'])+
            (f"({m['slants']},{m.get('returnVariant') or '-'})" if m['code']=='G13' else '') for m in ms)
    return {a[i:j] for i in range(len(a)) for j in range(i+1,len(a)+1)}

def index(sample,mode):
    masks=defaultdict(Counter)
    blank=Counter()
    for s,labels in sample.items():
        for i,ms in enumerate(labels):
            if not ms:blank[s]|=1<<i
            for key in subsequences(ms,mode):
                masks[key][s]|=1<<i
    return masks,blank

def domains(masks,blank,req,exclusive=False):
    return {p:[k for k,m in masks.items() if all((m[s]|blank[s]).bit_count()>=v[s] and
        (not exclusive or m[s].bit_count()<=v[s]) for s in signs)] for p,v in sorted(req.items())}
from solve import solutions
summary=[]
choices=[]
for mode in ('detailed','pooled'):
    masks,blank=index(sample,mode)
    save(mode+'.tsv','sequence '+' '.join(signs),[['unknown',*[blank[s].bit_count() for s in signs]]]+
        [[' '.join(k),*[m[s].bit_count() for s in signs]] for k,m in sorted(masks.items(),key=lambda x:(len(x[0]),x[0]))])
    for name,req in needs.items():
        # Positive control. Each artificial caption is its planet, plus a shared dummy.
        fake={s:[ [dict(code=c,variant=None) for c in ('dummy',p)] for p,v in req.items() for i in range(v[s])] for s in signs}
        mm,bb=index(fake,mode)
        dd=domains(mm,bb,req,True)
        assert next(solutions(mm,bb,req,dd,signs),None)
        d=domains(masks,blank,req)
        e=domains(masks,blank,req,True)
        assert any(not ks for ks in e.values())
        for p in d:
            def passes(m,s):
                return m[s].bit_count()<=req[p][s]<=(m[s]|blank[s]).bit_count()
            counts=[sum(all(passes(m,s) for s in signs[:i]) for m in masks.values()) for i in range(1,len(signs)+1)]
            assert counts[-1]==len(e[p])
            summary.append([mode,name,p,len(d[p]),*counts])
        # Stop on two witnesses differing for ALL rulers, or exhaust all assignments.
        one=None
        for sol in solutions(masks,blank,req,d,signs):
            if one is None:one=sol
            elif all(sol[p]!=one[p] for p in one):
                for i,w in enumerate([one,sol],1):
                    for p in sorted(w):choices.append([mode,name,i,p,' '.join(w[p])])
                break
        else:
            assert one is None and name=='faces'
            choices.append([mode,name,'none','',''])
        print(mode,name,'fits' if one else 'no assignment',flush=True)
save('screen.tsv','mode table planet incidental exclusive_through_'+' exclusive_through_'.join(signs),summary)
save('witness.tsv','mode table mapping planet sequence',choices)

"""Python 3, standard library. Reads the archived texts. Outputs only local derivatives."""
import csv, re, json
from pathlib import Path
from itertools import product
from collections import defaultdict

def table(name):
    with open(name,newline='') as f:
        return list(csv.DictReader(f))

rings = table('rings.csv')
bands = table('bands.csv')
ref = Path('../../bouchard-overlap/originals/research/2026-11-18-secteurs-rouges/temoin/corpus.json')
names = json.loads(ref.read_text())['chantilly']['signes']
assert all(names[int(r['rank_chantilly'])-1]['lecture'].lower()==r['word'] for r in rings)
fit = [r for r in rings if r['role']=='fit']
assert set(''.join(r['word'] for r in rings)) == set(''.join(r['word'] for r in fit))

def ids(b,k):
    lo, hi = map(int,b[k].split('-'))
    return [b['panel']+'.'+str(i) for i in range(lo,hi+1)]

def records(edition):
    expected = {r['locus']:'Cc' for r in fit}
    for b in bands:
        for k in ('upper','lower','labels'):
            expected.update({i:('Lf' if k=='labels' else 'P0') for i in ids(b,k)})
    data={}
    for n,line in enumerate(Path('../../../handoff/sources/'+edition+'-n.txt').read_text().splitlines(),1):
        m=re.fullmatch(r'<(f\w+\.\d+),.(\w+)>\s+(.*)',line)
        if not m or m[1] not in expected: continue
        assert m[2]==expected[m[1]] and m[1] not in data,(edition,n,m[1],m[2])
        text=re.sub(r'^(?:<![^>]*>)+','',m[3]).replace('<%>','').replace('<$>','')
        text=re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|@\d+;', '|',text)
        text=re.sub(r'[^a-z.,]','|',text)
        data[m[1]]=(n,m[3],text.replace(',','.'))
    assert expected.keys()==data.keys(), expected.keys()-data.keys()
    return data

def windows(s,n,strict):
    # A transcription's chosen break is a possible separator only in the strict pass.
    out=defaultdict(list)
    if strict:
        for m in re.finditer(r'(?<=\.)[a-z]{%d}(?=\.)'%n,'.'+s+'.'):
            out[m[0]].append(m.start()-1)
    else:
        t=s.replace('.','')
        if len(t)>=n:
            for i in range(len(t)):
                w=(t+t)[i:i+n]
                if '|' not in w: out[w].append(i)
    return out

def extend(key,name,cipher):
    d=dict(key)
    for a,b in zip(name,cipher):
        if d.setdefault(a,b)!=b: return None
    return d if len(set(d.values()))==len(d) else None

def solve(strings,strict):
    pools={}
    for r,s in zip(fit,strings):
        w=r['word']
        pools.setdefault(w,[]).append(windows(s,len(w),strict))
    common={w:sorted(set.intersection(*(set(p) for p in ps))) for w,ps in pools.items()}
    legal={w:[v for v in vs if extend({},w,v)] for w,vs in common.items()}
    pairs=[(a,b) for a,b in product(legal['aries'],legal['taurus']) if extend({},'ariestaurus',a+b)]
    def walk(key,rest):
        if not rest:
            yield key
            return
        w=rest[0]
        for v in legal[w]:
            d=extend(key,w,v)
            if d: yield from walk(d,rest[1:])
    keys=[]
    for a,b in pairs:
        for d in walk(extend({},'ariestaurus',a+b),['pisces','gemini','cancer','libra','virgo','leo']):
            locations={r['locus']:windows(s,len(r['word']),strict)[''.join(d[x] for x in r['word'])] for r,s in zip(fit,strings)}
            keys.append([d,locations])
    return dict(shared={w:common[w] for w in ('aries','taurus')},compatible={w:legal[w] for w in ('aries','taurus')},joint=pairs,keys=keys)

def matches(q,s,strict):
    if '|' in q or not q: return 'blocked'
    if not strict: q,s=q.replace('.',''),s.replace('.','')
    start=r'(?:^|\.)' if strict else ''
    end=r'(?=\.|$)' if strict else ''
    pat=start+re.escape(q)
    if re.search(pat+'$',s): return 'end'
    if re.search(pat+end,s): return 'inside'
    return 'none'

def main():
    fake=[('xxx.'+r['word']+'.xxx').translate(str.maketrans('abcdefghijklmnopqrstuvwxyz','zyxwvutsrqponmlkjihgfedcba')) for r in fit]
    for s in (False,True):
        keys=solve(fake,s)['keys']
        assert len(keys)==1 and all(len(v)==1 for v in keys[0][1].values())
        assert not solve(fake[:2]+['xxx']+fake[3:],s)['keys']
    assert 'abc' in windows('bc.xx.a',3,False) and 'abc' not in windows('bc.xx.a',3,True)
    assert matches('abc','t.ab.c',False)=='end' and matches('abc','t.ab.c',True)=='none'
    assert matches('abc','t.ab|c',False)=='none'
    print('Artificial fit, missing duplicate, wrap, gap and barrier checks passed')
    results={}
    with open('inputs.csv','w',newline='') as src, open('edges.csv','w',newline='') as out:
        sw,ew=csv.writer(src),csv.writer(out)
        sw.writerow(['edition','locus','file_line','raw_after_locus','screen'])
        ew.writerow(['edition','role','label','side','line','strict','joined','line_has_barrier'])
        for ed in ('ZL3b','IT2a'):
            data=records(ed)
            for loc,row in data.items(): sw.writerow([ed,loc,*row])
            for strict in (True,False):
                key=ed+(' strict' if strict else ' joined')
                result=solve([data[r['locus']][2] for r in fit],strict)
                results[key]=result
                print(key,'shared',*[len(v) for v in result['shared'].values()],'compatible',result['compatible'],'joint',len(result['joint']),'full keys',len(result['keys']))
            for b in bands:
                for q in ids(b,'labels'):
                    for side in ('upper','lower'):
                        for loc in ids(b,side):
                            s=data[loc][2]
                            vals=[matches(data[q][2],s,strict) for strict in (True,False)]
                            ew.writerow([ed,b['role'],q,side,loc,*vals,'|' in s])
                            if any(x in ('end','inside') for x in vals): print(ed,q,side,loc,*vals)
    Path('fits.json').write_text(json.dumps(results,indent=2)+'\n')

if __name__=='__main__': main()

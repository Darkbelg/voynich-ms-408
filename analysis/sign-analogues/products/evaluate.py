"""Run with python3 -B from this folder. Data come from the visual book."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product,groupby
import sys,csv
d=Path(__file__).resolve().parent
a=d.parents[1]
sys.path.insert(0,str(a/'handmer'))
from book import collect,table
def save(f,h,rs):
    with (d/(f+'.tsv')).open('w',newline='') as stream:
        out=csv.writer(stream,delimiter='\t',lineterminator='\n')
        out.writerow(h.split());out.writerows(rs)
def cat(xs):return ' '.join(map(str,xs))
def sign(m,pool):
    if m['code']=='G13':return 'G13.'+str(m['slants'])+('' if pool else (m.get('returnVariant') or ''))
    return m['code'] if pool else m['variant'] or m['code']
def key(s):return ' / '.join(map(cat,s))
def main(words,runs,segs):
    qs=list(table(a/'translation/labels/queries.tsv'))
    captions={int(w) for q in qs for w in q['words'].split()}
    labels=[q for q in qs if q['search']=='known' and q['role']=='clear']
    assert len(labels)==101
    sections={}
    for (s,k),ms in segs.items():
        ids=list(dict.fromkeys(m['word'] for m in ms))
        area='stars' if 183<=s<=205 else 'ingredients' if s in [161,162,163,164,*range(175,183)] and int(k)<100 and len(ids)>=4 else None
        if not area:continue
        if s==164 and not all(m['panels']==[1] for m in ms):continue
        if area=='stars' and not all(m['line'] is not None for m in ms):continue
        sections[s,k]=area,ids
    print(Counter(z for z,ids in sections.values() for w in ids if w in runs and w not in captions))
    matches=[];overview=[];counts=[];anchors=[]
    for mode in ['strict','pool']:
        seq={w:tuple(sign(m,mode=='pool') for m in ms) for w,ms in runs.items()}
        for direction in ['add','remove']:
            lookup=defaultdict(list)
            for q in labels:
                ids=list(map(int,q['words'].split()))
                if not all(w in seq for w in ids):
                    print('not comparable',ids);continue
                term=tuple(seq[w] for w in ids)
                if direction=='remove':
                    if term[-1][-1]!='G75' or len(term[-1])==1:continue
                    term=term[:-1]+(term[-1][:-1],)
                lookup[term].append(q['drawings'])
            print(mode,direction,len(lookup))
            found=defaultdict(list)
            for (s,k),(area,ids) in sections.items():
                for j,w in enumerate(ids):
                    if w not in seq or w in captions:continue
                    for n in range(1,min(4,j+1)+1):
                        ix=ids[j+1-n:j+1]
                        if any(t not in seq or t in captions for t in ix):continue
                        gs=tuple(seq[u] for u in ix)
                        options=[(gs,'bare','same')]
                        if len(gs[-1])>1:options.append((gs[:-1]+(gs[-1][:-1],),seq[w][-1],'attached'))
                        elif len(gs)>1: options.append((gs[:-1],seq[w][-1],'separate'))
                        for stem,end,style in options:
                            if stem not in lookup:continue
                            f=words[ix[0]]['before'] in ['start','clear'] and words[w]['after'] in ['clear','end']
                            for name in lookup[stem]:
                                found[area,name].append((end,s,k))
                                matches.append([mode,direction,area,name,key(stem),end,style,s,words[w]['folio'],k,cat(ix),cat(words[i]['ink'] for i in ix),int(f)])
            for area in ['ingredients','stars','either']:
                bykey=defaultdict(set)
                for (z,l),data in found.items():
                    if z!=area and area!='either':continue
                    for end,s,k in data:bykey[l].add(end)
                names=[z for t in lookup.values() for z in t]
                total=Counter(k for l in names for k in bykey[l])
                both=Counter(k for l in names if 'G75' in bykey[l] for k in bykey[l] if k!='G75')
                print(mode,direction,area,total,both)
                for l in names: overview.append([mode,direction,area,l,cat(sorted(bykey[l]))])
                for e in sorted(total.keys()|{'G75','G54','G64','bare'}):
                    counts.append([mode,direction,area,len(names),e,total[e],both[e]])
        for s in [4,74]:
            pp=defaultdict(list)
            for i,t in seq.items():
                if int(words[i]['scan'])==s:pp[t].append(i)
            for i,t in seq.items():
                if int(words[i]['scan'])==180 and 19<=int(words[i]['segment'])<=23 and t[-1]=='G75':
                    anchors.append([mode,s,i,words[i]['ink'],cat(t),len(t)-1,cat(pp[t[:-1]]),cat(pp[t])])
    save('matches','mode direction area caption base ending style scan folio segment words ink exterior_firm',matches)
    save('counts','mode direction area eligible ending labels also_G75',counts)
    save('overview','mode direction area caption returns',overview)
    save('v38','mode plant_scan word ink shapes stem_length matches_without_curl matches_with_curl',anchors)
    groups=defaultdict(list);freq=[]
    for w,ms in runs.items():
        if all(m['line'] is not None for m in ms):groups[ms[0]['scan']].append(w)
    r=next(r for r in table(a/'translation/baths/tests.tsv') if r['hypothesis']=='water')
    for role,ss in [('target',r['target']),('control',r['controls'])]:
        for s in map(int,ss.split()):
            ids=groups[s]
            n=sum(len(runs[i])>1 and runs[i][-1]['code']=='G75' for i in ids)
            freq.append([role,s,len(ids),n,n/len(ids)])
    save('plants','sample scan groups final_G75 share',freq)
    dif=[freq[i][-1]-freq[i+7][-1] for i in range(7)]
    print('plants',sum(r[-1] for r in freq[:7])/7,sum(r[-1] for r in freq[7:])/7,
          sum(sum(x*y for x,y in zip(dif,b))>=sum(dif)-1e-10 for b in product((-1,1),repeat=7)))
if __name__=='__main__':main(*collect())

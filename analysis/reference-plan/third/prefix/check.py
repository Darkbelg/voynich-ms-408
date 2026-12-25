"""Count G1 additions to caption-shaped and comparable ring-initial runs."""
from pathlib import Path
from collections import defaultdict, Counter
from statistics import mean
import csv, sys
d=Path(__file__).resolve().parent
a=d.parents[2]
sys.path.insert(0,str(a/'handmer'))
from book import collect,table

def save(stem,fields,rows):
    with (d/(stem+'.tsv')).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)

def sign(m,detail):
    return (m['code'],m.get('slants') if m['code']=='G13' else None,
            *((m.get('variant'),m.get('returnVariant'),m.get('contact')) if detail else ()))

def firm(w):
    return words[w]['before'] in ('clear','start') and words[w]['after'] in ('clear','end')

def fmt(n):
    return round(n,4)

def bucket(n):
    # Base-two count bins 0, 1, 2–3, 4–7, etc.
    return n.bit_length()

def space(data):
    return ' '.join(map(str,data))

words,runs,segments=collect()
qs=list(table(a/'translation/labels/queries.tsv'))
captionIDs={int(w) for q in qs for w in q['words'].split()}
clean=[q for q in qs if q['search']=='known' and q['role']=='clear']
assert len(clean)==101
candidates={int(q['words']):q['drawings'] for q in clean
            if len(q['words'].split())==1 and q['codes'].startswith('G87 ')}
assert candidates[18210101]=='F234'
assert all(w in runs for w in candidates)
regions={}
prior={}
for (n,k),ms in segments.items():
    ws=list(dict.fromkeys(m['word'] for m in ms))
    if 183<=n<=205:
        area='starred'
    elif n in (161,162,163,164,*range(175,183)) and int(k)<100 and len(ws)>=4:
        if n==164 and not all(m['panels']==[1] for m in ms):continue
        area='ingredients'
    else:continue
    for i,w in enumerate(ws):
        if w in captionIDs or w not in runs: continue
        physical={m['line'] for m in runs[w]}
        if None in physical or len(physical)!=1:continue
        regions[w]=area
        prev=ws[i-1] if i>0 else None
        if prev is None: prev_end='edge'
        elif prev not in runs or prev in captionIDs:prev_end='open'
        elif physical!={m['line'] for m in runs[prev]}:prev_end='edge'
        elif runs[prev][-1]['code']=='G75':prev_end='G75'
        else:prev_end='other'
        prior[w]=prev_end

replications=[]
matches=[]
comparison=[]
conditions=[]
where=[]
assignments=[]
transfer=[]
paired_scans=[]
for mode in ('pool','detail'):
    keys={w:tuple(sign(m,mode=='detail') for m in ms) for w,ms in runs.items()}
    v44=keys[18210101]
    label=defaultdict(list)
    for w in candidates:
        label[keys[w]].append(candidates[w])
    for key,names in label.items():
        assignments.append([mode,space(names),len(key),space(w for w,n in candidates.items() if n in names)])
    for w,s in keys.items():
        added=s[0][0]=='G1'
        base=s[int(added):]
        if base!=v44:continue
        where.append([mode,w,words[w]['folio'],regions.get(w,'outside selected prose'),
                      int(int(words[w]['scan']) not in (162,199) and w in regions),
                      int(added),prior.get(w,''),int(firm(w)),words[w]['ink'],words[w]['box']])
    for boundary in ('indexed','firm'):
        for area in ('ingredients','starred'):
            vals=defaultdict(lambda:[[],[]])
            for w,z in regions.items():
                if z!=area or int(words[w]['scan']) in (162,199) or (boundary=='firm' and not firm(w)):continue
                s=keys[w]
                added=s[0][0]=='G1'
                b=s[int(added):]
                if len(b)<3 or b[0][0]!='G87':continue
                vals[b][added].append(w)
            def counts(b):
                return tuple(map(len,vals[b]))
            def rate(b):
                k,l=counts(b)
                return l/(k+l)
            def labels(b):
                return space(label.get(b,[]))
            def peer(b):
                return (len(b),b[:2])
            def ref(b):
                return min(sum(vals[b],[]))
            header=[mode,boundary,area]
            for b,(bare,added) in vals.items():
                replications.append(header+[ref(b),labels(b),len(b),len(bare),len(added),space(bare),space(added)])
            # Retrospective transfer. Compare only readings after known endings.
            for group in ('V44','other_captions','others'):
                bodies=[b for b in vals if ('V44' if b==v44 else 'other_captions' if b in label else 'others')==group]
                useful=defaultdict(list)
                tokens=Counter()
                for b in bodies:
                    piles=defaultdict(lambda:[[],[]])
                    for j in (0,1):
                        for w in vals[b][j]:
                            if prior[w] not in ('G75','other'):continue
                            ending=int(prior[w]=='G75')
                            piles[int(words[w]['scan'])][ending].append(w)
                            tokens['all']+=1
                            tokens['prefixed']+=j
                            tokens['accurate']+=j==ending
                    for scan,(other,curl) in piles.items():
                        if not (other and curl):continue
                        def portion(ws):
                            return mean(keys[w][0][0]=='G1' for w in ws)
                        delta=portion(curl)-portion(other)
                        useful[b].append(delta)
                        paired_scans.append(header+[group,ref(b),labels(b),scan,space(other),space(curl),
                                                    fmt(portion(other)),fmt(portion(curl)),fmt(delta)])
                def verdict(xs):
                    return [sum(x>1e-8 for x in xs),sum(x < -1e-8 for x in xs),
                            sum(abs(x)<=1e-8 for x in xs),fmt(mean(xs)) if xs else '']
                transfer.append(header+[group,tokens['all'],tokens['all']-tokens['prefixed'],
                    tokens['prefixed'],tokens['accurate'],*verdict([x for ds in useful.values() for x in ds]),
                    *verdict([mean(ds) for ds in useful.values()])])
            for policy in ('bare','total','all'):
                def stratum(b):
                    bare,extra=counts(b)
                    return peer(b),bucket({'bare':bare,'total':bare+extra,'all':1}[policy])
                peers=defaultdict(list)
                for b in vals:
                    if b not in label:peers[stratum(b)].append(b)
                for group in ('V44','other_captions','all_captions'):
                    ask=[b for b in label if group=='all_captions' or (b==v44)==(group=='V44')]
                    seen=[b for b in ask if b in vals]
                    paired=[b for b in seen if peers[stratum(b)] and (policy!='bare' or counts(b)[0])]
                    controls={c for b in paired for c in peers[stratum(b)]}
                    case_rate=mean(map(rate,paired)) if paired else None
                    expected=mean(mean(map(rate,peers[stratum(b)])) for b in paired) if paired else None
                    comparison.append(header+[policy,group,len(ask),len(seen),len(paired),len(controls),
                        sum(counts(b)[0] for b in paired),sum(counts(b)[1] for b in paired),
                        sum(counts(b)[0] for b in controls),sum(counts(b)[1] for b in controls),
                        fmt(case_rate) if paired else '', fmt(expected) if paired else '',
                        space(labels(b) for b in paired)])
                    if group=='all_captions':
                        for b in seen:
                            alternatives=peers[stratum(b)]
                            matches.append(header+[policy,labels(b),*counts(b),int(b in paired),len(alternatives),
                                fmt(rate(b)),fmt(mean(map(rate,alternatives))) if alternatives else '',
                                space(sorted(ref(x) for x in alternatives))])
            for group in ('V44','other_captions','V44_peers','others'):
                if group=='V44':target=[b for b in vals if b==v44]
                if group=='V44_peers':target=[b for b in vals if b not in label and peer(b)==peer(v44)]
                if group=='other_captions':target=[b for b in vals if b in label and b!=v44]
                if group=='others':target=[b for b in vals if b not in label]
                for end in ('any','G75','other','edge','open'):
                    pairs=[[w for b in target for w in vals[b][j] if end=='any' or prior[w]==end] for j in (0,1)]
                    k,l=map(len,pairs)
                    conditions.append(header+[group,end,len(target),k,l,fmt(l/(k+l)) if k+l else ''])

save('assignments','mode captions length source_runs',assignments)
save('groups','mode spacing area representative captions length bare prefixed bare_runs prefixed_runs',replications)
save('v44','mode run folio area retained prefixed previous firm ink box',where)
save('summary','mode spacing area matching selection eligible observed paired controls bare prefixed control_bare control_prefixed mean_rate mean_control matched_captions',comparison)
save('matches','mode spacing area matching captions bare prefixed paired controls rate mean_control representatives',matches)
save('previous','mode spacing area selection previous types_any bare prefixed rate',conditions)
print(Counter(regions.values()),len(candidates))
save('transfer','mode spacing area sample tokens always_bare always_added ending_rule scan_up scan_down scan_equal scan_rate_change body_up body_down body_equal body_rate_change',transfer)
save('paired_scans','mode spacing area sample representative captions scan after_other after_G75 other_rate G75_rate change',paired_scans)

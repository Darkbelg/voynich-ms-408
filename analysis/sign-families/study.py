"""Measure complete families and their neighbours in the visual transcription."""
from packets import *
from collections import defaultdict, Counter
import itertools,math
from statistics import mean

forms='■△'
focus='◇▲_◆●★✚'
parts=['development','test','anchor']
d={p:get('data/'+p+'.tsv') for p in parts}
def firm(r):return 'possible' not in r['before']+r['after']
def cue(text,step):
    return next((x if x!='?' else '-' for x in text[::step] if x in '■△?'),'-')
def near(part,i,di):
    t=d[part]
    if 0<=i+di<len(t) and (t[i]['scan'],t[i]['segment'])==(t[i+di]['scan'],t[i+di]['segment']):return t[i+di]['text']
    return ''
def known(text):return '' if target.fullmatch(text) else text
def gather_runs():
    hits=[]
    for part in parts:
        for i,r in enumerate(d[part]):
            if not inside(r):continue
            u,v=near(part,i,-1),near(part,i,1)
            lab=target.search(r['text'])[0][2]
            hits.append(dict(partition=part,**r,kind='whole' if target.fullmatch(r['text']) else 'inside',firm=int(firm(r)),
                tall=lab,previous=u,following=v,prevCue=cue(known(u),-1),nextCue=cue(known(v),1),
                rightPred='■' if cue(known(v),1)=='■' else '△',gapPred='△' if r['before']=='clear' else '■'))
    ids={int(r['runs']) for r in get('audit/matches.tsv') if r['selection']=='index'}
    assert ids=={int(r['word']) for r in hits} and len(ids)==len(hits)
    return hits

def predict(runs):
    for pred in ['rightPred','gapPred']:
        by=[[sum(r['tall']==lab and r[pred]==lab for r in runs),sum(r['tall']==lab for r in runs)] for lab in forms]
        print(pred,by,sum(i for i,j in by),'/',len(runs),'balanced',round(mean(i/j for i,j in by),3) if all(j for i,j in by) else '-')
def positions(t,minlen=4):
    for i,r in enumerate(t):
        word=r['text']
        if '?' in word or len(word)<minlen:continue
        for j,s in enumerate(word):
            if s in forms:yield word[:j]+'_'+word[j+1:],s,i,j,r
def catalog():
    counts=defaultdict(list)
    for part in parts:
        for fam,lab,i,j,r in positions(d[part]):counts[fam].append((part,r,lab))
    records=[]
    for fam,examples in counts.items():
        if len(set(v[2] for v in examples))<2:continue
        rec=dict(family=fam)
        for tag,fn in [('all',lambda p,r:True),('firm',lambda p,r:firm(r)),('clear',lambda p,r:r['before']==r['after']=='clear'),
                       ('development',lambda p,r:p=='development'),('test',lambda p,r:p=='test'),('anchor',lambda p,r:p=='anchor')]:
            for lab in forms:
                sites=[r for p,r,s in examples if s==lab and fn(p,r)]
                rec[tag+lab]=len(sites)
                rec[tag+'Blocks'+lab]=len(set(r['block'] for r in sites))
        rec['distinct']=int(len({r['block'] for p,r,s in examples})>1)
        rec['sameScan']=int(bool(set(r['scan'] for p,r,s in examples if s=='■')&set(r['scan'] for p,r,s in examples if s=='△')))
        for label in forms:rec['example'+label]=next(r['word'] for p,r,s in sorted(examples,key=lambda t:not firm(t[1])) if s==label)
        records.append(rec)
    records.sort(key=lambda c:(-min(c['all■'],c['all△']),c['family']))
    save('families.tsv',records)
    print('Both',len(records),'distinct leaves possible',sum(x['distinct'] for x in records),'same scan',sum(x['sameScan'] for x in records))
    for k in ['all','firm','clear','development','test']:
        print(k,'both',sum(bool(x[k+'■'] and x[k+'△']) for x in records),'two blocks each',sum(min(x[k+'Blocks■'],x[k+'Blocks△'])>=2 for x in records))
    print('both in both packets',sum(all(x[k+s] for k in parts[:2] for s in forms) for x in records))
    return records
def variants():
    records=[]
    for part in parts:
        for strict in [False,True]:
            raw=Counter(r['text'] for r in d[part] if not strict or firm(r))
            for p,s in itertools.product(['','▲','◇▲'],['●✚','●★✚']):
                if p=='◇▲' and s=='●★✚':continue
                records.append(dict(partition=part,firm=int(strict),template=p+'_'+s,
                    **{lab+mid:raw[p+lab+mid+s] for mid in ['','◆'] for lab in forms}))
            print(part,'firm' if strict else 'any gaps', 'without/with ◆, (■,△)',[[sum(r[lab+mid] for r in records[-5:]) for lab in forms] for mid in ['','◆']])
    save('variants.tsv',records)
if __name__=='__main__':
    hits=gather_runs()
    save('occurrences.tsv',hits)
    whole=[r for r in hits if r['kind']=='whole']
    for p in ['all']+parts:
        a=[r for r in whole if p=='all' or r['partition']==p]
        print(p,'n',len(a),len(set(r['scan'] for r in a)),'scans',len(set(r['block'] for r in a)),'blocks',Counter(r['tall'] for r in a))
        print('regions',Counter((r['region'],r['tall']) for r in a))
        print('pre',Counter((r['tall'],r['prevCue']) for r in a),'post',Counter((r['tall'],r['nextCue']) for r in a))
        predict(a)
        if p=='test':
            print('by block',[(b,''.join(r['tall'] for r in a if r['block']==b),''.join(r['rightPred'] for r in a if r['block']==b)) for b in sorted(set(r['block'] for r in a))])
            print('firm only')
            predict([r for r in a if firm(r)])
            print('no adjacent target')
            predict([r for r in a if not any(target.search(r[k]) for k in ('previous','following'))])
    print('both on same scan',sorted(set(r['folio'] for r in whole if r['tall']=='■')&set(r['folio'] for r in whole if r['tall']=='△')))
    catalog()
    variants()

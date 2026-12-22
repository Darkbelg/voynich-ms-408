"""Look for paired ingredient captions in preassigned paragraphs. Run from any directory."""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations, product,groupby
import sys, hashlib,csv
HERE=Path(__file__).resolve().parent
T=HERE.parent
A=T.parent
C=A/'dictionary/10-review/visual/symbols/current'
L=T/'labels'
sys.path.insert(0,str(T))
sys.dont_write_bytecode=True
import corpus as book

def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def save(f,data):
    data=list(data)
    if not data:raise ValueError(f)
    with (HERE/f).open('w',newline='') as g:
        w=csv.DictWriter(g,list(data[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(data)
def group(p,key):return {d[key]:d for d in book.rows(p)}
def join(xs):return ' '.join(map(str,xs))
def g(s):return tuple(s.split())
def ids(s):return list(map(int,s.split()))
def vid(v):return f'V{int(v):02}'
def fnum(v):return f'F{int(v):03}'
for l in (HERE/'design.sha256').read_text().splitlines():
    h,f=l.split()
    assert h==sha(HERE/f)
q=group(L/'queries.tsv','label_id')
fig=group(L/'register.tsv','id')
panels={vid(d['vessel']):d for d in book.rows(HERE/'mapping.tsv') if int(d['first'])}
slot={fnum(d['drawing']):d for d in book.rows(A/'recipe-parallels/formulas/slots.tsv') if d['drawing']}
full={k:x for k,x in fig.items() if x['status'] in {'clear','uncertain'} and x['label_id'] and not x['open'] and not x['tentative'] and len(g(x['codes']))>=4 and k in slot and vid(slot[k]['canister']) in panels}
queries={x['label_id']:x for x in full.values()}
suppressed={int(w) for x in q.values() for w in x['words'].split()} | {int(x['run']) for x in book.rows(T/'vessels/inscriptions.tsv') if x['run']}
words=group(C/'words.tsv','word')
layout=book.pages()
where={}
lines=[]
for v,b in panels.items():
    for line in layout[int(b['scan'])]:
        if line[0].kind!='line' or not int(b['first'])<=line[0].line<=int(b['last']):continue
        for i,m in enumerate(line):
            assert (m.scan,m.ink,m.part) not in where
            where[m.scan,m.ink,m.part]=(v,m.line,i)
        lines.append(dict(vessel=v,panel=b['panel'],scan=b['scan'],line=line[0].line,
            eligible_positions=sum(m.certain and m.word not in suppressed for m in line),
            box=book.boxes(line),first=line[0].ink,last=line[-1].ink,words=join(dict.fromkeys(m.word for m in line))))
save('blocks.tsv',lines)
def place(d):
    if any(w in suppressed for w in ids(d['words'])):return
    keys=[(int(d['scan']),ink,part) for ink,part in zip(ids(d['ink']),[int(z) if z!='-' else 0 for z in d['parts'].split()] if d['parts'] else [0]*len(ids(d['ink'])))]
    if not keys or any(k not in where for k in keys):return
    a,row,i=where[keys[0]];b,r,j=where[keys[-1]]
    if (a,row)!=(b,r) or j-i+1!=len(keys):return
    return a,row,i,j

def eligibility(k,mode):
    if mode=='stem':
        s=g(full[k]['codes'])
        return s[:max(len(s)-2,4)] if len(ids(full[k]['words']))==1 else ()
    return g(full[k]['codes'])

hits=defaultdict(list);counts=Counter()
def add(d,key,mode):
    counts[mode,key]+=1
    pos=place(d)
    if pos:
        v,row,i,j=pos
        hits[mode,key].append(dict(mode=mode,label=key,target=v,scan=d['scan'],row=row,start=i,end=j,
        ink=d['ink'],parts=d['parts'],aliases=d['aliases'],codes=d['codes'],box=d['box'],words=d['words']))
positions=defaultdict(list)
for d in book.rows(C/'locations.tsv'):
    if d['word'] in words:positions[d['word']].append(d)
def pooled(d):
    return [(x['code'],'' if x['code']=='G3' else x['variant'],x['slants'],x['return_variant'],x['contact']) for w in d['words'].split() for x in positions[w]]
for d in book.rows(L/'matches.tsv'):
    key=d['label_id']
    if key not in queries or d['tentative']:continue
    assert d['match']!='open source'
    add(d,key,'window')
    if d['boundary']=='whole' and int(d['same_divisions']) and pooled(d)==pooled(queries[key]):add(d,key,'G3_pooled')
    if d['boundary']=='whole' and d['match']=='same details' and int(d['same_divisions']):add(d,key,'strict')
stem_idx=defaultdict(list)
for k,x in full.items():
    t=eligibility(k,'stem')
    if t and x['label_id'] not in stem_idx[t]:stem_idx[t].append(x['label_id'])
for w,ls in groupby(book.rows(C/'locations.tsv'),key=lambda x:x['word']):
    ls=list(ls)
    if len(ls)<4 or any(not x['code'] or int(x['tentative']) for x in ls):continue
    t=tuple(x['code'] for x in ls)
    for n in range(max(4,len(t)-2),len(t)+1):
        for key in stem_idx.get(t[:n],()):
            if w==queries[key]['words']:continue
            add(dict(scan=ls[0]['scan'],ink=join(x['ink'] for x in ls),parts=join(x['part'] or '-' for x in ls),
                     aliases='|'.join(x['aliases'] for x in ls),codes=join(t),box=words[w]['box'],words=w),key,'stem')
save('hits.tsv',[d for k in sorted(hits) for d in hits[k]])
allpairs=[];summary=[];labels=[]
for mode in ('strict','window','stem','G3_pooled'):
    for k,x in full.items():
        key=x['label_id'];v=vid(slot[k]['canister'])
        labels.append(dict(mode=mode,id=k,label=key,vessel=v,band=slot[k]['band'],status=x['status'],scan=x['scan'],
            folio=x['folio'],ink=x['ink'],box=x['label_box'],query=join(eligibility(k,mode)),other_matches=counts[mode,key],
            hit_blocks=join(d['target'] for d in hits[mode,key]),own=sum(d['target']==v for d in hits[mode,key])))
    for uncertain,scarce in product((False,True),(True,False)):
        byband=defaultdict(list)
        for k,x in full.items():
            cut=eligibility(k,mode);key=x['label_id']
            if cut and (uncertain or x['status']=='clear') and (not scarce or counts[mode,key]<=10):
                byband[int(slot[k]['band'])].append(k)
        stats=[]
        prefix=dict(mode=mode,attachment='wider' if uncertain else 'clear',rarity='scarce' if scarce else 'all')
        for band,ks in byband.items():
            for a,b in combinations(sorted(ks,key=lambda k:int(slot[k]['slot'])),2):
                if eligibility(a,mode)==eligibility(b,mode) or set(ids(full[a]['ink'])) & set(ids(full[b]['ink'])):continue
                home=vid(slot[a]['canister']);assert home==vid(slot[b]['canister'])
                x,y=full[a]['label_id'],full[b]['label_id']
                forward=set(); reverse=set()
                for u,v in product(hits[mode,x],hits[mode,y]):
                    if u['target']!=v['target'] or set(ids(u['ink']))&set(ids(v['ink'])): continue
                    if (u['row'],u['end'])<(v['row'],v['start']):forward.add(u['target'])
                    elif (v['row'],v['end'])<(u['row'],u['start']):reverse.add(u['target'])
                other=sorted(t for t in forward-{home} if panels[t]['panel']==panels[home]['panel'])
                stats.append(dict(**prefix,vessel=home,band=band,left=a,right=b,query1=x,query2=y,n1=counts[mode,x],n2=counts[mode,y],
                    ordered=join(sorted(forward)),reversed=join(sorted(reverse)),own=int(home in forward),own_reverse=int(home in reverse),
                    elsewhere_in_panel=join(other),elsewhere=join(sorted(forward-{home}-set(other)))))
        allpairs+=stats
        summary.append(dict(**prefix,labels=sum(map(len,byband.values())),pairs=len(stats),
            bands=len({r['band'] for r in stats}),scans=len({panels[r['vessel']]['scan'] for r in stats}),
            pairs_both_recur_anywhere=sum(bool(r['n1'] and r['n2']) for r in stats),
            pairs_both_in_mapped_prose=sum(bool(hits[mode,r['query1']] and hits[mode,r['query2']]) for r in stats),
            own=sum(r['own'] for r in stats),own_reverse=sum(r['own_reverse'] for r in stats),
            same_panel_other=sum(bool(r['elsewhere_in_panel']) for r in stats),other_panels=sum(bool(r['elsewhere']) for r in stats),
            any_reverse=sum(bool(r['reversed']) for r in stats)))
save('labels.tsv',labels)
save('pairs.tsv',allpairs)
save('summary.tsv',summary)
def source(sc):
    yale=group(A.parent/'index.csv','order')[str(sc)]
    old=group(A/'dictionary/10-review/corpus/sources.csv','order')[str(sc)]
    assert sha(A.parent/yale['file'])==yale['sha256']==old['sha256']
    return dict(scan=sc,folio=yale['yale_label'],path='../../../'+yale['file'],url=yale['yale_original_url'],
                institution=old['institution'],retrieval=old['retrieved'],image_id=yale['image_id'],sha256=yale['sha256'])
save('sources.tsv',(source(sc) for sc in [79,161,162,163,164,175,176,177,178,179,180,181,182,188]))
with (HERE/'inputs.sha256').open('w') as f:
    for s in ('../labels/register.tsv','../labels/queries.tsv','../labels/matches.tsv','../vessels/inscriptions.tsv','../corpus.py',
              '../../recipe-parallels/formulas/slots.tsv','../../reading-book/readings.js',*['../../dictionary/10-review/visual/symbols/current/'+k+'.tsv' for k in ['words','locations','held','key']]):
        f.write(sha(HERE/s)+'  '+s+'\n')

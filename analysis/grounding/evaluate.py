"""Evaluate recorded predictions. Never learn any key from the evaluation set."""
from study import *

def check():
    for path in ('initial','lock','extra'):
        subprocess.run(['sha256sum','-c','--quiet',str(DES/(path+'.sha256'))],cwd=ROOT,check=True)
    return {r['target']:r['key'] for r in read(DES/'predictions.tsv')}

def score(k,key,obs,who,stage,strict,records):
    p=sum(o[2] for o in obs)
    q=len(obs)-p
    h=f=0
    hit=[]
    wrong=[]
    for n,label,v,ws in obs:
        found=[w for w in ws if key in w.keys]
        if found:
            if v: h+=1; hit.append(n)
            else: f+=1; wrong.append(n)
        if who=='both' and not strict:
            records.append(dict(target=k,stage=stage,scan=n,folio=INDEX[n]['yale_label'],
                   label=label,positive=v,observed=int(bool(found)),opportunities=len(ws),
                   slots=sum(len(w.seq) for w in ws),runs=' '.join(str(w.r) for w in found),
                   caption_run=ws[0].r if k not in BOT else '-'))
    return dict(target=k,key=key,stage=stage,who=who,strict=int(strict),
                h=h,pos=p,f=f,neg=q,leaves=len(apart(hit)),
                p_nominal=round(fisher(h,p,f,q),7),positive_scans=' '.join(map(str,sorted(set(hit)))),
                contrary_scans=' '.join(map(str,sorted(set(wrong)))))

def paired(scans,who):
    both=defaultdict(list)
    for n in scans:
        def annotated(who):
            return [(r['class'],float(r['x']),float(r['y'])) for i,r in getrows('pharma',who,[n])
                    if r['class'] not in ('none','unsure')]
        a,b=annotated('a'),annotated('b')
        if who!='both':
            both[n]=a if who=='a' else b
            continue
        edges=sorted((math.hypot(x-u,y-v),i,j) for i,(tag,x,y) in enumerate(a)
                     for j,(other,u,v) in enumerate(b) if tag==other)
        used,seen=set(),set()
        for d,i,j in edges:
            if d>150:break
            if i in used or j in seen:continue
            used.add(i);seen.add(j)
            tag,x,y=a[i]
            _,u,v=b[j]
            both[n].append((tag,(x+u)/2,(y+v)/2))
    return both

def drug_hits(book,n,key,mode):
    want=key[1:].split()
    segments=defaultdict(list)
    for w in book[n].values():
        if mode=='line':
            segments[w.segment].extend((g,w,m) for g,m in zip(w.seq,w.items))
            continue
        if mode=='strict' and not w.strict:continue
        if mode=='inside':
            ok=any(list(w.seq[i:i+len(want)])==want for i in range(len(w.seq)))
        else:
            ok=list(w.seq)==want if key[0]=='=' else list(w.seq[:len(want)])==want
        if ok: yield w.x,w.y,[w]
    for seg,line in segments.items():
        for j in range(len(line)-len(want)+1):
            part=line[j:j+len(want)]
            if [g for g,w,m in part]!=want:continue
            ws=list(dict.fromkeys(w for g,w,m in part))
            rows=[m for g,w,m in part]
            yield (min(int(m[7]) for m in rows)+max(int(m[9]) for m in rows))/2, (min(int(m[8]) for m in rows)+max(int(m[10]) for m in rows))/2, ws

def pharma(book,scans,stage,who,inventory,matched):
    obj=paired(scans,who)
    for name,key in DRUG.items():
        target='vessel' if name=='vessel' else 'taper'
        for mode in ('main','strict','inside','line'):
            for n in scans:
                assigned=defaultdict(list)
                for x,y,ws in drug_hits(book,n,key,mode):
                    d,i=min(((math.hypot(x-u,y-v),j) for j,(_,u,v) in enumerate(obj[n])),default=(1e8,-1))
                    if d<=260:
                        assigned[i].append(ws[0].r)
                    matched.append(dict(target=name,stage=stage,who=who,mode=mode,scan=n,x=x,y=y,
                                   runs=' '.join(str(w.r) for w in ws),distance=round(d,1),
                                   nearest=obj[n][i][0] if i>=0 else '-',owner=obj[n][i][0] if d<=260 else '-'))
                for j,(kind,u,v) in enumerate(obj[n]):
                    inventory.append(dict(target=name,stage=stage,who=who,mode=mode,scan=n,class_name=kind,
                                 x=u,y=v,positive=int(kind==target),matched=int(j in assigned),
                                 runs=' '.join(map(str,assigned[j]))))

def evaluate():
    predictions=check()
    totals=[]; records=[]; matched=[]; inventory=[];locations=[]
    for test in (False,True):
        s,book=load(test)
        stage='test' if test else 'develop'
        for kind in ('figures','sky'):
            a,b=captions(kind,s[kind],book)
            for n,r in sorted(set(a)|set(b)):
                locations.append(dict(kind=kind,stage=stage,a=a.get((n,r),'-'),b=b.get((n,r),'-'),**book[n][r].details()))
        for who in ('both','a','b'):
            pharma(book,s['pharma'],stage,who,inventory,matched)
            for strict in (False,True):
                groups=observations(s,book,who,test,strict)
                for k,obs in groups.items():
                    if predictions[k]!='-':
                        totals.append(score(k,predictions[k],obs,who,stage,strict,records))
                for k,key in [('star2','+G87 G3'),('star3','+G87 G3 G87')]:
                    totals.append(score(k,key,groups[SKY],who,stage,strict,records))
    save(RES/'scores.tsv',totals)
    save(RES/'decisions.tsv',records)
    save(RES/'captions.tsv',locations)
    save(RES/'matches.tsv',matched)
    save(RES/'objects.tsv',inventory)
    for v in totals:
        if v['who']=='both' and not v['strict']:
            print(v['stage'],v['target'],v['key'],v['h'],v['pos'],v['f'],v['neg'],v['leaves'],v['p_nominal'])
    for k in DRUG:
        for mode in ('main','strict','inside','line'):
            subset=[z for z in inventory if z['stage']=='test' and z['who']=='both' and z['mode']==mode and z['target']==k]
            print(k,mode,Counter((z['class_name'],z['matched']) for z in subset),sum(z['owner']=='-' for z in matched if z['stage']=='test' and z['who']=='both' and z['mode']==mode and z['target']==k))
if __name__=='__main__':evaluate()

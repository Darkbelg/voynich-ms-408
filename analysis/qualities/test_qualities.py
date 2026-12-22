"""Run python3 analysis/qualities/test_qualities.py /path/to/ZL3b-n.txt
NumPy, Python 3.9+. Run partition.py first if split.csv is absent.
The transcription used is https://www.voynich.nu/data/ZL3b-n.txt (13 May 2025).
"""
import csv, hashlib, re, sys, json
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

D = Path(__file__).resolve().parent
root = D.parents[1]
def read(path):
    with path.open(encoding='utf-8-sig') as file:
        return list(csv.DictReader(file))

def save(name, rows):
    with (D/name).open('w', encoding='utf-8-sig', newline='') as file:
        writer=csv.DictWriter(file,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

split = {r['folio']:r['split'] for r in read(D/'split.csv')}
catalogue = [r for r in read(root/'Historical plant matches.csv') if r['Taxon']]
drawings = defaultdict(list)
for r in catalogue:
    drawings[(r['Folio'],r['Position'])].append(r)
sources = ['konrad','macer','other','paul','tacuinum']
records = defaultdict(list)
for src in sources:
    for r in read(D/(src+'.csv')):
        records[r['taxon']].append(dict(r,book=src))
assert len(drawings)==372 and len(catalogue)==892
assert set(records) <= {r['Taxon'] for r in catalogue}
assert len(split)==145

# Keep labels apart from paragraph text. Avoid projecting a label onto a whole page.
zl=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(zl).hexdigest()=='bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc'
def parse(separate):
    lang, text = {}, defaultdict(list)
    for line in zl.decode('latin1').splitlines():
        head=re.match(r'<(f\w+)>',line)
        if head:
            lang[head[1]]=dict(re.findall(r'\$(\w)=(\w)',line)).get('L','')
        match=re.match(r'<(f\w+)\.\d+,.P.>\s+(.*)',line)
        if not match or match[1] not in split:
            continue
        s=re.sub(r'<!.*?>|<%>|<\$>','',match[2]).replace('<->','.').replace('<~>','.')
        s=re.sub(r'\[[^]]*\]','?',s)
        s=s.translate(str.maketrans('','','{}\'')).replace(',','.' if separate else '')
        text[match[1]].extend(t for t in s.split('.') if re.fullmatch('[a-z]+',t))
    return lang,text

lang, text = parse(True)
joined = parse(False)[1]
eligible = [f for f in split if lang[f] in ('A','B') and text[f]]
def pages(part):
    return [f for f in eligible if split[f]==part]
dset=pages('discovery')
vocab=sorted({w for f in dset for w in text[f]})
pairs=['hot dry','hot moist','cold dry','cold moist']
targets=['heat','moisture']+pairs+['heat degree','moisture degree']
prior=['hot 1','hot 2','hot 3']

def label(r,k):
    if k=='heat':
        return {'hot':1,'cold':-1,'neutral':0,'':None}[r['heat']]
    if k=='moisture':
        return {'moist':1,'dry':-1,'neutral':0,'':None}[r['moisture']]
    if k in pairs:
        actual=r['heat']+' '+r['moisture']
        return int(actual==k) if actual in pairs else None
    if k in prior:
        return int(r['heat']+' '+r['heat_degree']==k) if r['heat']=='hot' and r['heat_degree'] else None
    degree=r[k.replace(' ','_')]
    return int(degree) if degree else None

def taxon_score(t,k,mode):
    bybook=defaultdict(list)
    for r in records.get(t,[]):
        if mode=='direct' and r['match']!='direct':continue
        if mode=='western' and r['book']=='paul':continue
        val=label(r,k)
        if val is not None:
            bybook[r['book']].append((val,1. if r['match']=='direct' else .5))
    # One vote per source. Repeated entries within a source share its vote.
    graded=[]
    for group in bybook.values():
        strength=sum(c for _,c in group)
        graded.append((sum(x*c for x,c in group)/strength, strength/len(group)))
    if not graded:return (None,0)
    weight=sum(c for _,c in graded)
    return sum(x*c for x,c in graded)/weight,weight/len(graded)

taxa=sorted({r['Taxon'] for r in catalogue})
modes=['visual','equal','direct','lead','western']
def aggregate(mode):
    per_taxon={t:{k:taxon_score(t,k,mode) for k in targets+prior} for t in taxa}
    panels=defaultdict(list)
    for (f,pos),rows in drawings.items():
        w=[1 if mode=='equal' else int(r['Rank in historical reading']=='1') if mode=='lead'
           else float(r['Revised visual %']) for r in rows]
        panel={}
        for k in targets+prior:
            num=den=0.
            for row,weight in zip(rows,w):
                val,strength=per_taxon[row['Taxon']][k]
                if strength:
                    num+=weight*strength*val
                    den+=weight*strength
            panel[k]=(num/sum(w),den/sum(w))
        panels[f].append(panel)
    result={}
    for f,group in panels.items():
        result[f]={}
        for k in targets+prior:
            num=sum(p[k][0] for p in group)
            den=sum(p[k][1] for p in group)
            result[f][k]=(num/den if den else None,den/len(group))
    return result,per_taxon

ratings={}
for mode in modes:
    ratings[mode],tax=aggregate(mode)
    if mode=='visual':main=tax
def rounded(x):
    return round(float(x),6) if x is not None else ''
def features(t):
    return {f:{**dict.fromkeys(set(t[f]),1),**{'-'+c:sum(w.endswith(c) for w in t[f])/len(t[f]) for c in 'nmd'}} for f in eligible if t[f]}
forms=features(text)
altforms=features(joined)

def observed(f,k,mode='visual'):
    return ratings[mode][f][k][1]>0

def sample(part,k,mode='visual'):
    return [f for f in pages(part) if observed(f,k,mode)]

def residuals(a,fs,w):
    # Weighted least squares, allowing for text length and Currier A/B.
    z=np.array([[1,np.log(len(text[f])),lang[f]=='B'] for f in fs])
    q=np.sqrt(w)[:,None]
    coef=np.linalg.lstsq(z*q,a*q,rcond=None)[0]
    residual=a-np.einsum('ij,jk->ik',z,coef)
    assert np.isfinite(residual).all()
    return residual

def setup(fs,k,mode,cols,featureset):
    x=np.array([[featureset.get(f,{}).get(t,0) for t in cols] for f in fs],float)
    y,w=np.array([ratings[mode][f][k] for f in fs]).T
    return x,residuals(x,fs,w),residuals(y[:,None],fs,w)[:,0],w

def cor(x,y,w):
    # Each column of x is a separate feature.
    den=np.sqrt(np.sum((w*y)*y)*np.sum(w[:,None]*x*x,axis=0))
    return np.divide(np.sum((w*y)[:,None]*x,axis=0),den,out=np.full_like(den,np.nan),where=den>1e-10)

def single(part,k,t,mode='visual',feature_set=forms,min_n=8):
    fs=sample(part,k,mode)
    if not fs or not t:return None,len(fs),0,'no nomination' if not t else 'no evidence'
    x,rx,ry,w=setup(fs,k,mode,[t],feature_set)
    hits=int((x[:,0]>0).sum())
    val=cor(rx,ry,w)[0]
    reason=''
    if len(fs)<min_n:reason='too few rated pages'
    elif not t.startswith('-') and min(hits,len(fs)-hits)<2:reason='too few presences or absences'
    elif not np.isfinite(val):reason='no residual variation'
    return (None if reason else float(val)),len(fs),hits,reason

def permutation(k,t,direction,observed_r,seed):
    fs=sample('reserved',k)
    _,rx,ry,w=setup(fs,k,'visual',[t],forms)
    rng=np.random.default_rng(seed)
    shuffled=np.empty((len(fs),20000))
    for group in ['A','B']:
        idx=np.array([i for i,f in enumerate(fs) if lang[f]==group],int)
        order=np.argsort(rng.random((len(idx),20000)),axis=0)
        shuffled[idx,:]=rx[idx,0][order]
    null=cor(shuffled,ry,w)
    assert np.isfinite(null).all()
    return (1+int(np.sum(direction*null>=direction*observed_r-1e-10)))/20001

# Discovery only. Every form is included in the exported frequency inventory.
def discover():
    inventory=[{'form':t,'discovery pages':sum(t in forms[f] for f in dset)} for t in vocab]
    picks=[]
    for k in targets:
        fs=sample('discovery',k)
        x,rx,ry,w=setup(fs,k,'visual',vocab,forms)
        rho=cor(rx,ry,w)
        hits=x.sum(0)
        ok=(hits>=4)&(hits<=len(fs)-4)&np.isfinite(rho)&(len(fs)>=12)
        for i,row in enumerate(inventory):
            row[k+' pages']=int(hits[i])
            row[k+' r']=rounded(rho[i]) if ok[i] else ''
        i=np.argmax(np.where(ok,np.abs(rho),-1))
        picks.append((k,vocab[i] if ok[i] else '',int(np.sign(rho[i])) if ok[i] else 0,int(ok.sum())))
    save('inventory.csv',inventory)
    return picks

fixed=[('heat','ckhy',1,0),('heat','oteey',-1,0)]+[(k,'-'+c,1,0) for k,c in zip(prior,'nmd')]
picks=discover()+fixed
save('nominations.csv',[dict(outcome=k,form=t,direction=d,forms_screened=n) for k,t,d,n in picks])
checks=[]
for i,(k,t,d,n) in enumerate(picks):
    dr,dn,dh,_=single('discovery',k,t,min_n=12)
    vr,vn,vh,reason=single('reserved',k,t)
    p=permutation(k,t,d,vr,1420+i) if vr is not None else None
    tr,tn,th,_=single('transfer',k,t)
    result=dict(origin='discovery' if i<8 else 'previous',outcome=k,form=t,direction=d,
                tested_forms=n,discovery_n=dn,discovery_hits=dh,discovery_r=rounded(dr),
                reserved_n=vn,reserved_hits=vh,reserved_r=rounded(vr),p=rounded(p),
                holm='',reason=reason,fragment_n=tn,fragment_hits=th,fragment_r=rounded(tr))
    for mode in modes[1:]:
        r,nval,_,_=single('reserved',k,t,mode)
        result[mode+'_n']=nval
        result[mode+'_r']=rounded(r)
    result['join_r']=rounded(single('reserved',k,t,feature_set=altforms)[0])
    checks.append(result)

prev=0
for i,r in enumerate(sorted(checks,key=lambda r:r['p'] if r['p']!='' else 1)):
    if r['p']=='' :continue
    prev=min(1.,max(prev,(len(checks)-i)*r['p']))
    r['holm']=rounded(prev)
save('tests.csv',checks)
def describe(vals):
    return {k+ending:rounded(vals[k][j]) for k in targets+prior for j,ending in enumerate(['',' support'])}

links=[]
for r in catalogue:
    tax=r['Taxon']
    links.append(dict(folio=r['Folio'],drawing=r['Position'],split=split[r['Folio']],taxon=tax,
                      visual=r['Revised visual %'],rank=r['Rank in historical reading'],
                      references=' | '.join(a['book']+' '+a['entry'] for a in records.get(tax,[])),
                      **describe(main[tax])))
save('candidates.csv',links)
save('evidence.csv',[r for t in taxa for r in records.get(t,[])])
forms_used=sorted(set(t for _,t,_,_ in picks if t))
save('panels.csv',[dict(folio=f,split=split[f],currier=lang[f],tokens=len(text[f]),eligible=f in eligible,
                        **describe(ratings['visual'][f]),**{'form '+t:rounded(forms.get(f,{}).get(t,0)) if f in eligible else '' for t in forms_used})for f in split])
def rated(t):
    return any(main[t][k][1]>0 for k in ['heat','moisture'])
summary={'taxa':len(taxa),'rated':sum(map(rated,taxa)),'evidence':sum(map(len,records.values())),
         'pages':{p:len(pages(p)) for p in ['discovery','reserved','transfer']},'vocabulary':len(vocab),
         'excluded':[f for f in split if f not in eligible]}
for s in ('Herbal','Fragment'):
    drawings_in_section=[g for g in drawings.values() if g[0]['Section']==s]
    summary[s]=[len(drawings_in_section),sum(any(rated(r['Taxon']) for r in g)for g in drawings_in_section)]
assert len(checks)==13 and len(links)==892
assert not {re.search(r'\d+',f)[0]for f in dset}&{re.search(r'\d+',f)[0]for f in pages('reserved')}
(D/'summary.json').write_text(json.dumps(summary,indent=2))
print(summary)
for r in checks:print(*[r[k] for k in list(r)[:16]])

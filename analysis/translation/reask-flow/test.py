"""Run from the root with python3 analysis/translation/reask-flow/test.py"""
import hashlib, sys, itertools
from collections import defaultdict
from pathlib import Path
D = Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import corpus as b
assert hashlib.sha256((D/'plan.md').read_bytes()).hexdigest()==(D/'plan.sha256').read_text().split()[0]
pairs=['H070','H090','H029','H056','H047','H094']
reserve='H132'
panels=pairs+[reserve]
roles=['BCD','BCD','CD','CD','BC','BC','BCD']
witness=['3.5','4.34','3.17','2.21','2.70','3.10','4.53']
fixed={'B':'G5 G296 G64 G75','C':'G1 G87 G3a G296 G64 G75','D':'G1 G87 G3a G296 G296 G64 G75'}
drawing=b.plants()
herbs=b.herbal(b.pages(),drawing)
scans={int(x['order']):x for x in b.rows(b.ROOT/'analysis/dictionary/10-review/corpus/sources.csv')}
rules=[('index',True),('trial',True),('line',True),('index',False),('trial',False),('line',False)]
def collect(k,mode,strict):
    found=defaultdict(list)
    for line in herbs[k]:
        if mode=='line':
            spans=(line[i:i+n] for i in range(len(line)) for n in range(3,min(12,len(line)-i)+1))
        else:
            spans=b.units([line],mode)
        for span in spans:
            if len(span)>=3 and all(m.certain for m in span):
                found[b.seq(span,strict)].append(span)
    return found
def partitions():
    for a in itertools.combinations(pairs,2):
        for d in itertools.combinations([p for p in pairs if p not in a],2):
            yield (*a,*d,*(p for p in pairs if p not in a+d))
def assign(v,order):
    a,d,c=(set(v[x]) & set(v[y]) for x,y in zip(order[::2],order[1::2]))
    absent_d=set(v[order[2]]) | set(v[order[3]])
    absent_c=set(v[order[4]]) | set(v[order[5]])
    return {'B':(a&c)-absent_d,'C':a&c&d,'D':(a&d)-absent_c}
def nearby(k,v,triple):
    for spans in itertools.product(*(v[k][q] for q in triple)):
        if len({s[0].line for s in spans})!=1:continue
        row=next(l for l in herbs[k] if l[0].line==spans[0][0].line)
        if len({id(m) for s in spans for m in s})!=sum(map(len,spans)): continue
        order=list(dict.fromkeys(m.word for m in row))
        ix=[order.index(m.word) for s in spans for m in s]
        if max(ix)-min(ix)<5:return True
    return False
out,sites,summary,terms,perms=[],[],[],[],[]
for mode,strict in rules:
    rule=dict(mode=mode,variants='strict' if strict else 'pooled')
    v={k:collect(k,mode,strict) for k in pairs}
    hypothesis={tuple((q if strict else q.replace('G3a','G3')).split()):r for r,q in fixed.items()}
    common=set(v[pairs[0]]) & set(v[pairs[1]])
    predictions=assign(v,pairs)
    # Reserve contributes only to transfer.
    v[reserve]=collect(reserve,mode,strict)
    transfer={r:q&set(v[reserve]) for r,q in predictions.items()}
    n_near=sum(all(nearby(k,v,xyz) for k in pairs[:2]+[reserve]) for xyz in itertools.product(*transfer.values()))
    scores=[]
    for order in partitions():
        alt=assign(v,order)
        counts={r:len(q&set(v[reserve])) for r,q in alt.items()}
        perms.append(dict(**rule,order=' '.join(order),**counts))
        scores.append(sum(x>0 for x in counts.values()))
    assert len(scores)==90
    number=sum(bool(q) for q in transfer.values())
    summary.append(dict(**rule,shared=len(common),**{r:len(q) for r,q in predictions.items()},
                        **{'reserve_'+r:len(q) for r,q in transfer.items()},near_triples=n_near,
                        partitions=len(scores),three_roles=scores.count(3),at_least_observed=sum(x>=number for x in scores)))
    for k,target,ref in zip(panels,roles,witness):
        n={r:len(v[k].get(q,())) for q,r in hypothesis.items()}
        out.append(dict(**rule,id=k,name=drawing[k]['name'],folio=drawing[k]['folio'],history=ref,required=target,**n,
                        meets=int(all(bool(n[r])==(r in target) for r in n)),types=len(v[k]),eligible=sum(map(len,v[k].values()))))
    for q in sorted(common|set(hypothesis)):
        role=''.join(r for r in predictions if q in predictions[r])
        row=dict(**rule,form=' '.join(q),fixed=hypothesis.get(q,''),selected_role=role)
        terms.append(dict(**row,**{k:len(v[k].get(q,())) for k in panels}))
        for k in panels:
            for s in v[k].get(q,()):
                a=s[0]
                im=scans[a.scan]
                assert (b.ROOT/im['file']).is_file()
                sites.append(dict(**row,id=k,scan=a.scan,folio=im['yale_label'],line=a.line,kind=a.kind,
                                  ink=b.addr(s),aliases=' '.join(str(m.aliases) for m in s),box=b.boxes(s),
                                  strict=' '.join(b.seq(s)),words=' '.join(str(m.word) for m in s),
                                  local='../../../'+im['file'],yale=im['yale_original_url'],
                                  book=f'../../reading-book/index.html#{a.scan}/{a.ink}/{a.part}'))
for name,table in [('panels',out),('locations',sites),('summary',summary),('forms',terms),('partitions',perms)]:
    b.save(D/(name+'.tsv'),table)

# Preserve provenance from the local source registers. Check original files.
sources=[]
def source(path,url,creator,date,version,digest,where):
    with path.open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==digest, path
    sources.append(dict(local='../../../'+str(path.relative_to(b.ROOT)),original=url,
                        author=creator,retrieved=date,version=version,sha256=digest,locator=where))
for k in panels:
    r=scans[int(drawing[k]['scan'])]
    source(b.ROOT/r['file'],r['yale_original_url'],r['institution'],r['retrieved'],r['image_id'],r['sha256'],
           k+' '+drawing[k]['folio']+' (boxes in locations.tsv)')
a=b.ROOT/'analysis'
for r in b.rows(a/'claim-review/sources/SOURCES-a-02.tsv'):
    path=b.ROOT/r['local_path']
    where={'despedaniosdios00pedagoog_djvu.txt':'12348–67, 20013–35, 16190, 18769–70',
           'BIUSante_pharma_032591_djvu.txt':'§§65–66, 1664–72'}
    if path.name in where:
        source(path,r['url'],r['author_or_institution'],r['retrieved'],'IA text',r['sha256'],where[path.name])
p=a/'recipe-parallels/targeted'
r=next(r for r in b.rows(p/'sources.tsv') if r['path']=='originals/G600005.html')
source(p/r['path'],r['original_url'],r['author_or_institution'],r['retrieved_utc'],r['version'],r['sha256'],'§55, 1378–82, 6198–6200 and §115, 6521')
p=a/'figures/fertility/comparison'
r=next(r for r in b.rows(p/'sources.csv') if r['file']=='originals/green.pdf')
source(p/r['file'],r['url'],r['creator'],r['retrieved'],'The Trotula, 2001',r['sha256'],'§§36–37 pp. 82–83, PDF 101–102')
p=a/'manuscript-shelf'
r=next(r for r in b.rows(p/'sources.tsv') if r['local']=='originals/ljs236/ljs236.pdf')
source(p/r['local'],r['original_url'],r['institution'],r['retrieved_utc'],r['version'],r['sha256'],
       'LJS 236 views 86, 88. See formulas/historical.tsv rows 3, 4 and 6 for boxes in local renders.')
b.save(D/'sources.tsv',sources)

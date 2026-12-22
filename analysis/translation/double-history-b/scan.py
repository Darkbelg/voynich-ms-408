"""Reproduce the adjacent-word check and verify source files, Python 3 standard library."""
from pathlib import Path
import csv, hashlib, re
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
def read(p):
    with p.open(encoding='utf-8-sig') as f:
        yield from csv.DictReader(f, delimiter='\t')
def table(p, cols, rows):
    with (HERE/p).open('w',encoding='utf-8') as f:
        w=csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)
regs={
'shelf':('analysis/manuscript-shelf/sources.tsv','local original_url institution retrieved_utc version'),
'venice':('analysis/north-italy/herbals/sources.tsv','path url author_institution retrieved_utc version_or_scope'),
'well':('analysis/medieval-reference/cases/italian/sources.tsv','path url institution retrieved version'),
'ia':('analysis/claim-review/sources/SOURCES-a-02.tsv','local_path url author_or_institution retrieved'),
'mac':('analysis/claim-review/sources/SOURCES-commonness-a-02.tsv','local_path url author_or_institution date_retrieved')}
wanted={'shelf':{'B22':'bodl130/0022.jpg','B23':'bodl130/0023.jpg','B24':'bodl130/0024.jpg','B25':'bodl130/0025.jpg','L148':'sloane4016/0148.jpg','L149':'sloane4016/0149.jpg','P':'cpp_10a_159.pdf'},'venice':{f'V{n}':f'marciana/0{n}.jpg' for n in range(770,787) if n in [770,772,774,775,776,777,778,780,782,784,786]},'well':{'W':'b18763571.pdf'},'ia':{'D':'BIUSante_pharma_032591.pdf','Dt':'BIUSante_pharma_032591_djvu.txt','A':'alphitaamedicob00mowagoog.pdf','At':'alphitaamedicob00mowagoog_djvu.txt'},'mac':{'Mt':'deviribusherbaru00mace_djvu.txt'}}
sources={}
ledger=[]
for reg,(rp,fields) in regs.items():
    p=BASE/rp
    for j,r in enumerate(read(p),2):
        target,url,author,date,*versions=[r[k] for k in fields.split()]
        for key,end in wanted[reg].items():
            if not target.endswith(end):continue
            path=(BASE if reg in ('ia','mac') else p.parent)/target
            digest=hashlib.sha256(path.read_bytes()).hexdigest()
            assert digest==r['sha256'], (key,path)
            assert key not in sources
            sources[key]=path
            ledger.append((key,'../../../'+str(path.relative_to(BASE)),url,author,date,versions[0] if versions else path.name,digest,'../../../'+rp,j))
assert len(sources)==sum(map(len,wanted.values()))
table('sources.tsv','id offline original_url author_or_institution retrieved version sha256 ledger line',ledger)
fields=[(r['source'],r['locus'],r['field'],r['reading']) for r in read(HERE/'extracts.tsv')]
def lines(key,spans):
    raw=sources[key].read_text().splitlines()
    return ' '.join(' '.join(raw[a-1:b]) for a,b in spans)
# Complete selected main text. Leave OCR spelling untouched, remove editorial line and
# section numbers and notes. All printed degrees in these passages are spelled out.
for key,locus,spans in [('Mt','poppy vv1037–1086',[(4627,4640),(4670,4698),(4717,4723)]),('Mt','onion vv1087–1103',[(4729,4745)]),('Dt','poppy §§880–883',[(8561,8588)]),('Dt','opium §829',[(8134,8143)]),('Dt','lettuce §§631–633',[(6435,6451)]),('Dt','galls §529',[(5689,5695)]),('Dt','henbane §543',[(5803,5806),(5818,5824)]),('Dt','peucedanum §884',[(8592,8596)])]:
    fields.append((key,locus,'continuous OCR',lines(key,spans)))
def dist(x,y):
    prev=list(range(len(y)+1))
    for ix,a in enumerate(x,1):
        curr=[ix]
        for iy,b in enumerate(y,1):
            curr.append(min(prev[iy]+1,curr[-1]+1,prev[iy-1]+int(a!=b)))
        prev=curr
    return prev[-1]
rows=[]
for k,loc,field,s in fields:
    assert k in sources
    t=re.findall(r'[^\W\d_]+',s.casefold())
    pairs=list(zip(t,t[1:]))
    same=[a for a,b in pairs if a==b]
    near=[a+' '+b for a,b in pairs if min(len(a),len(b))>=4 and dist(a,b)==1]
    chunks=[(' '.join(t[i:i+4])) for i in range(len(t)-3) if min(len(a) for a in t[i:i+4])>=4 and all(dist(t[i+j],t[i+j+2])<=1 for j in [0,1])]
    rows.append((k,loc,field,len(t),'; '.join(same),'; '.join(near),'; '.join(chunks)))
table('checks.tsv','source locus field tokens identical first_order_near consecutive_two_word_blocks',rows)
for row in rows:
    if any(row[4:]): print(row)

# Diagnostic for the apostrophe boundary found during the first scan.
second=[]
for k,loc,field,s in fields:
    if field!='continuous OCR':continue
    for apostrophe in [False,True]:
        t = re.findall(r"[^\W\d_]+(?:[’'][^\W\d_]+)*" if apostrophe else r"[^\W\d_]+",s.casefold())
        for j,(a,b) in enumerate(zip(t,t[1:])):
            if a==b:
                second.append((k,loc,'retained' if apostrophe else 'split',a,' '.join(t[max(0,j-4):j+6])))
table('apostrophes.tsv','source locus apostrophe repeated context',second)

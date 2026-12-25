"""Measure recovery of ReF editorial expansions between identical neighbours."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, hashlib, re, tarfile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
REF = HERE.parents[2] / "germanic/ref"
ARCHIVE = REF/"originals/ReF-v1.0.2.tar.gz"
MARKS = "ˢꝰ̄᷑"
WITNESSES = {row["archive_member"]:row["sig"] for row in
             csv.DictReader((REF/"witnesses.tsv").open(), delimiter="\t")
             if row["medium"] == "Handschrift"}
assert hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() == "288a478d02de5796d14faa0b669879dc6bf67c47e2d7ee261815e15120b99f0e"

def parse(data):
    doc = ET.fromstring(data)
    loc = {}
    page = col = None
    cols = list('abcdef')
    for el in doc.find('layoutinfo'):
        if el.tag == 'page':
            page = el.get('no') + el.get('side','')
            n = -1
            single = '..' not in el.get('range')
        if el.tag == 'column':
            n += 1
            col = '' if single else cols[n]
        if el.tag == 'line':
            loc[el.get('range').split('..')[0]] = (page, col+','+el.get('name'), el.get('id'))
    tokens = doc.findall('token')
    ids = {x.get('id'): i for i,x in enumerate(tokens)}
    skip = set()
    for tag in doc.findall('shifttags/*'):
        if tag.tag in ('lat','title'):
            a,*b=tag.get('range').split('..')
            skip.update(range(ids[a], ids[b[-1] if b else a]+1))
    for i,t in enumerate(tokens):
        ds = t.findall('tok_dipl')
        ann = t.findall('tok_anno')
        for d in ds:
            if d.get('id') in loc:
                page, line, row = loc[d.get('id')]
        record = None
        if i not in skip and len(ds) == len(ann) == 1 and ds[0].get('utf') == ann[0].get('utf'):
            a = ann[0]
            w = a.get('utf')
            if w and all(c.isalpha() or '\u0300'<=c<='\u036f' or c in MARKS for c in w):
                record = (w, a.get('ascii',''), a.find('lemma').get('tag') if a.find('lemma') is not None else '',
                          page, page+line, row, t.get('id'), a.get('trans'))
        yield record

def table(name, header, rows):
    with (HERE/name).open('w',encoding='utf8') as f:
        out=csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)

def plain(w):
    return w.isalpha() and not any(c in MARKS for c in w)

pairs=[]
examples=[]
in_line=set()
seen=set()
with tarfile.open(ARCHIVE, 'r|gz') as archive:
    for m in archive:
        if m.name not in WITNESSES:
            continue
        sig=WITNESSES[m.name]
        seen.add(m.name)
        words=list(parse(archive.extractfile(m).read()))
        by_prefix=defaultdict(list)
        short=[]
        for i,x in enumerate(words):
            if not x:
                continue
            w,ascii_,lemma,p,loc,row,t,tr=x
            if (sig=='F001' and w in ('Auguſtínꝰ','Auguſtínus','yſidorꝰ','yſidorus')) or (sig=='F120' and w in ('machen','mach̄','bulueˢ')) or (sig=='F088' and w in ('Saturnꝰ','Saturnus')) or (sig=='F116' and w in ('Septemptˢo','Nordˢs')):
                examples.append([sig,loc,row,t,w,tr,ascii_,lemma])
            if i==0 or i+1==len(words) or not words[i-1] or not words[i+1]:
                continue
            if words[i-1][3]!=p or words[i+1][3]!=p:
                continue
            left,right=words[i-1][0],words[i+1][0]
            if words[i-1][5]==row==words[i+1][5]:
                in_line.add((sig,t))
            if len(w)>=3 and w[-1] in MARKS and plain(w[:-1]) and ascii_.startswith(w[:-1]) and len(ascii_)>len(w) and plain(ascii_):
                short.append((x,left,right))
            if plain(w) and w==ascii_:
                for k in range(2,len(w)-1):
                    by_prefix[w[:k]].append((x,left,right))
        for x,left,right in short:
            w,expanded,lemma,p,loc,row,t,tr=x
            for y,l,r in by_prefix[w[:-1]]:
                word,_,other,q,where,line,token,code=y
                known = not {lemma,other} & {'','--','_','*'}
                if word==expanded:
                    label='same' if known and other==lemma else 'spelling'
                elif known and other!=lemma:
                    label='different'
                else:
                    continue
                hit='both' if l==left and r==right else 'left' if l==left else 'right' if r==right else 'none'
                pairs.append((sig,label,'across' if p!=q else 'within',hit,loc,row,t,left,w,right,expanded,lemma,where,line,token,l,word,r,other,int((sig,t) in in_line and (sig,token) in in_line)))
assert seen==set(WITNESSES)
table('examples.tsv','ms folio row token form code expanded lemma',sorted(examples))
table('pairs.tsv','ms label page hit folio row token left short right expanded lemma full_folio full_row full_token prev full next full_lemma same_row_each',sorted(pairs))
table('matches.tsv','ms label page hit folio row token left short right expanded lemma full_folio full_row full_token prev full next full_lemma same_row_each',sorted(e for e in pairs if e[3]=='both'))
counts=[]
for scope in ['all','across','within']:
    for criteria in ['all','4+','9','restricted','line']:
        eligible={(e[0], e[6]) for e in pairs if e[1]!='different' and (scope=='all' or e[2]==scope) and (criteria!='line' or e[-1])}
        for label in ('expanded','same','different','rival'):
            subset=[e for e in pairs if (e[1]==label or
                     label=='expanded' and e[1]!='different' or
                     label=='rival' and e[1]=='different' and (e[0],e[6]) in eligible) and (scope=='all' or e[2]==scope)
                     and (criteria=='all' or criteria=='4+' and len(e[8])>=5 or criteria=='9' and e[8].endswith('ꝰ')
                          or criteria=='line' and e[-1] or criteria=='restricted' and e[0] in ('F116','F120'))]
            c=Counter(e[3] for e in subset)
            counts.append([scope,criteria,label,len(subset),c['both'],c['left'],c['right'],
                *[len({(e[0], e[j]) for e in subset if not hit or e[3]=='both'}) for j in [6,8] for hit in [False,True]]])
table('summary.tsv','page subset label pairs both only_left only_right short_tokens tokens_with_both short_forms forms_with_both',counts)

# Broader separate check on the existing diplomatic line exports. Literal 'us'
# replacements only, including stems with accented forms. Keep blank rows as breaks.
nine=[]
for sig in sorted(WITNESSES.values()):
    rows=(REF/'data'/f'ref_{sig}_diplomatic.txt').read_text(encoding='utf8').splitlines()
    words=[(n,w) for n,row in enumerate(rows,1) for w in row.split() or ['']]
    context=defaultdict(list)
    for (a,l),(b,w),(c,r) in zip(words,words[1:],words[2:]):
        if l and w and r:
            context[w].append((b,l,r))
    for w in sorted(context):
        if not w.endswith('ꝰ'):
            continue
        full=w[:-1]+'us'
        for n,l,r in context[w]:
            for m,u,v in context.get(full,[]):
                nine.append([sig,n,l,w,r,m,u,full,v,int(l==u),int(r==v)])
table('nine.tsv','ms row left short right full_row prev full next left_match right_match',nine)

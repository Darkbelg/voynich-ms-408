"""ReF controls. Keep Latin, omit title passages. Never infer ink from XML codes."""
from pathlib import Path
from collections import Counter
import csv, hashlib, tarfile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
REF = HERE.parents[2] / "germanic/ref"
ARCHIVE = REF/"originals/ReF-v1.0.2.tar.gz"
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
        if tag.tag in ('title',):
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
            if w:
                record = (w, a.get('ascii',''), a.find('lemma').get('tag') if a.find('lemma') is not None else '',
                          page, page+line, row, t.get('id'), a.get('trans'),
                          a.find('pos').get('tag') if a.find('pos') is not None else '',
                          a.find('morph').get('tag') if a.find('morph') is not None else '')
        yield record

def table(name, header, rows):
    with (HERE/name).open('w',encoding='utf8') as f:
        out=csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)

counts=[]
selected=[]
with tarfile.open(ARCHIVE,'r|gz') as archive:
    for m in archive:
        if m.name not in WITNESSES:continue
        sig=WITNESSES[m.name]
        raw=archive.extractfile(m).read()
        ws=list(parse(raw))
        tails=[v for v in ws if v and v[0].endswith('ꝰ')]
        counts.append([sig,len(tails),sum(v[1].endswith('us') for v in tails)])
        if sig=='F007':
            words=ws
            notes=ET.fromstring(raw).findtext('header')
            assert 'l-ähnliches aussehen' in notes and 'sprich(t)' in notes
        if len(counts)==len(WITNESSES):break
assert len(counts)==len(WITNESSES)
table('terminal.tsv','sig terminal_curled ascii_us',sorted(counts))
# F007, contiguous XML tokens. Other punctuation or a skipped token stops the match.
def ends(t):
    return t and t[0].endswith('③')
short=[i for i,t in enumerate(words) if t and t[0] in ('ſpr③','Spr③')]
full=[i for i,t in enumerate(words) if t and t[0] in ('ſprich','Sprich','ſpricht')]
triples=[tuple(v[6] for v in words[i:i+3]) for i in range(len(words)-2) if all(ends(v) for v in words[i:i+3])]
pairs=[(words[i][6],words[j][6]) for i in short for j in full if all(words[i+k] and words[j+k] and words[i+k][0]==words[j+k][0] for k in (-1,1))]
print('All F007 final l-like codes',sum(bool(ends(v)) for v in words))
print('Consecutive triples',triples)
print('Speak forms',len(short),len(full),Counter(words[i][8] for i in short))
print('Both neighbours',pairs)
examples=[(2206,2210),(4414,4418),(4445,4449),(4960,4961),(5352,5355),
          (7867,7871),(8880,8881),(8898,8900),(8906,8908),(8913,8915),
          (11629,11634),(11793,11806),(11814,11820),(11830,11834),
          (14601,14602),(14675,14676)]
for x in words:
    if x and any(a<=int(x[6][1:])<=b for a,b in examples):
        selected.append(x)
table('examples.tsv','form ascii lemma page location row token trans pos morph',selected)

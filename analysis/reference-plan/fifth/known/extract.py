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

def witnesses():
    with tarfile.open(ARCHIVE,'r|gz') as archive:
        left = set(WITNESSES)
        for m in archive:
            if m.name not in left: continue
            left.remove(m.name)
            sig=WITNESSES[m.name]
            raw=archive.extractfile(m).read()
            ws=list(parse(raw))
            yield sig,ws
            if not left: break
        assert not left

if __name__=='__main__':
    for sig,ws in witnesses():
        abr=[v for v in ws if v and v[0].endswith('③')]
        print(sig,len(ws),sum(bool(v) for v in ws),len(abr),sum(bool(v[2]) for v in abr))
        if sig=='F007':
            print(Counter((v[0],v[2]) for v in abr).most_common(75))
            print(Counter((v[0],v[2]) for v in abr if not v[2]).most_common(40))

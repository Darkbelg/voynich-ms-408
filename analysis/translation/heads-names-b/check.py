"""Reproduce the local source and exact-phrase tables offline."""
from pathlib import Path
import csv, hashlib, html, io, re, sys

base = Path(__file__).resolve().parent
repo = base.parents[2]
target = repo / 'analysis/recipe-parallels/targeted'
claims = repo / 'analysis/claim-review/sources'

def tsv(p):
    with open(p, encoding='utf-8') as f:
        yield from csv.DictReader(f, delimiter='\t')

def save(name, table):
    buf = io.StringIO()
    w = csv.writer(buf, delimiter='\t', lineterminator='\n')
    w.writerows(table)
    if '--write' in sys.argv:
        (base/name).write_text(buf.getvalue())
    else:
        assert (base/name).read_text() == buf.getvalue(), name

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

sources = [('path_from_report','original','author_institution','version','retrieved','sha256','lines_in_original')]
paths = []
for r,locs in zip([r for r in tsv(target/'sources.tsv') if r['path'] in ['originals/G600005.html','originals/G600006.html']],
                  ['20–25,37–43,51,972–2663,2667,3811–14,5021,5722–24,6021,6314,6982–83,7030,7095,7136,7375–78',
                   '1180,1496,2216,2266,2373,2632 (duplicate check only)']):
    path = target / r['path']
    paths.append(path)
    assert digest(path)==r['sha256']
    sources.append(('../../../'+str(path.relative_to(repo)), r['original_url'], r['author_or_institution'], r['version'], r['retrieved_utc'],r['sha256'],locs))
r = next(r for r in tsv(claims/'SOURCES-commonness-a-02.tsv') if r['local_path'].endswith('_djvu.txt'))
path = repo/r['local_path']
assert digest(path)==r['sha256']
sources.append(('../../../'+r['local_path'], r['url'], r['author_or_institution'],'Macer Floridus, De viribus herbarum, Choulant edition OCR',r['date_retrieved'],r['sha256'],'4627–40 (vv. 1037–50), 4690–98 (vv. 1071–79)'))
save('sources.tsv',sources)

def text(p):
    lines=p.read_bytes().decode('latin1').split('\n')
    return ['']+[html.unescape(re.sub('<[^>]*>','',s)) for s in lines]

def collect(lines,start,end):
    # Keep printed distinctions. Ignore page and folio tags for phrase boundaries.
    result=[]
    for i in range(start,end+1):
        s=lines[i]
        if re.fullmatch(r'p\.\d+\s*',s):
            continue
        s=re.sub(r'\{ms folio [^}]*\}','',s)
        result.extend((tok,i) for tok in re.findall(r'\w+|[^\s\w]',s))
    return result

lines,copy=map(text,paths)
tokens=collect(lines,972,2663)
twins=collect(copy,964,2657)
rows=[('expression','G600005_line','left','exact','right')]
def matches(seq,pattern):
    words=pattern.split()
    for j in range(len(seq)-len(words)+1):
        span=seq[j:j+len(words)]
        if all(a==b or (a=='*' and b.isalpha()) for a,(b,_) in zip(words,span)):
            yield j,span

for p in ['a mi *','mill','fasas ar','a mbrisidh','a moirtel','a mortel','a mbrisidh a moirtel','a mbrisidh co min a moirtel','a fascad tri edach lin','a cur re grein','do tinol']:
    for j,span in matches(tokens,p):
        tail=j+len(span)
        rows.append((p,span[0][1],' '.join(t for t,_ in tokens[max(0,j-5):j]),' '.join(t for t,_ in span),' '.join(t for t,_ in tokens[tail:tail+6])))
save('matches.tsv',rows)
for p,expected,other in [('mill',[1504,2379],[1496,2373]),('fasas ar',[1188,1504],[1180,1496]),('a mi Iuil',[1504,2224],[1496,2216]),('a moirtel',[1504,2274,2638],[1496,2266,2632]),('a mortel',[],[])]:
    for collection,want in [(tokens,expected),(twins,other)]:
        assert [span[0][1] for _,span in matches(collection,p)]==want
print('Three sources verified.',len(rows)-1,'phrase hits including overlaps.')

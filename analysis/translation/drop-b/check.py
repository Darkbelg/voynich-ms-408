"""Reproduce the local source ledger and check the Irish spelling split."""
import csv, hashlib, html, io, re, sys
from pathlib import Path
base=Path(__file__).resolve().parent
repo=base.parents[2]
claims=repo/'analysis/claim-review/sources'
med=repo/'analysis/recipe-parallels/targeted'
def table(p):
    with open(p,encoding='utf-8') as f:
        yield from csv.DictReader(f,delimiter='\t')
def save(p,rows):
    b=io.StringIO()
    csv.writer(b,delimiter='\t',lineterminator='\n').writerows(rows)
    if '--write' in sys.argv:
        (base/p).write_text(b.getvalue())
    else:
        assert (base/p).read_text()==b.getvalue(),p
locs={
    'alphita':('PDF 35,60,93. Printed 20 n.10,45,78','1954–62,1988–95,4026–40,6420–25'),
    'loperas':('PDF 67,84,117. Printed 57,74,107','521–46,579–88,2922–29,3917–23,5855–62'),
    'BIUSante':('PDF 62,134–35,208–09. Printed 36,106–07,180–81','1–27,2835–36,6356–67,9962–10006'),
    'desped':('PDF 254–55,257. Printed 241–42,244','14091–14138,14272–82')}
ledger=[('file_relative_to_report','URL','edition_institution','format_version','retrieved','sha256','locations')]
def add(p,u,a,v,d,h,loc):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    ledger.append(('../../../'+str(p.relative_to(repo)),u,a,v,d,h,loc))
for r in table(claims/'SOURCES-a-02.tsv'):
    p=repo/r['local_path']
    for prefix,(pg,lines) in locs.items():
        if p.name.startswith(prefix):
            pdf=p.suffix=='.pdf'
            add(p,r['url'],r['author_or_institution'],'scan PDF' if pdf else 'OCR',r['retrieved'],r['sha256'],pg if pdf else 'lines '+lines)
r=next(r for r in table(claims/'SOURCES-commonness-a-02.tsv') if r['local_path'].endswith('_djvu.txt'))
add(repo/r['local_path'],r['url'],r['author_or_institution'],'OCR of Choulant edition',r['date_retrieved'],r['sha256'],'lines 3814–18,3877–85,4279–82,4319–24,4344–53,4771–77,6229–35,6269–72')
r=next(r for r in table(med/'sources.tsv') if r['path']=='originals/G600005.html')
p=med/r['path']
add(p,r['original_url'],r['author_or_institution'],r['version'],r['retrieved_utc'],r['sha256'],'lines 20–25,37–43,51,972–2663,2692,2917–19,4015–17,4455–57,4595,4741,5403–11,5433–35,5974–77,6198–6200,6387,6698,6929,7082,7201,7646,9717,10521')
assert len(ledger)==11
save('sources.tsv',ledger)
raw=p.read_bytes().decode('latin1').split('\n')
hits=[('line','phrase','immediate_context')]
for i in range(972,2664):
    text=html.unescape(re.sub(r'<[^>]+>','',raw[i-1]))
    for m in re.finditer(r'\b(?:[Ee]n|[Aa]en|[Dd]a) bainne\b',text):
        hits.append((i,m.group(),text[max(0,m.start()-55):m.end()+80]))
save('irish.tsv',hits)
print(len(ledger)-1,'verified hashes.',len(hits)-1,'Irish spelling hits.')

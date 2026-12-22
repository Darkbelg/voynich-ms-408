"""Audit the local historical comparisons. No MS 408 material is opened."""
import csv
from hashlib import sha256
from pathlib import Path
import html, os, re, subprocess

here = Path(__file__).resolve().parent
analysis = here.parents[1]
inst = analysis/'sky/aldebaran-medieval/instruments/register.csv'
astro = analysis/'sky/aldebaran-medieval/arabic/sources.csv'
med = analysis/'north-italy/zodiac/sources.tsv'
days = analysis/'medieval-reference/cases/paired/sources.tsv'
ledger = []

def record(reg, file, locator):
    sep = ',' if reg.suffix=='.csv' else '\t'
    with reg.open() as f:
        row, = [r for r in csv.reader(f, delimiter=sep) if r[0]=='originals/'+file]
    path, url, author, date, version, check = row
    if reg==inst:
        date, version = version, date
    p=reg.parent/path
    assert sha256(p.read_bytes()).hexdigest()==check,p
    ledger.append([os.path.relpath(p,here),url,author,date,version,check,locator,os.path.relpath(reg,here)])
    return p

def table(name, header, rows):
    with (here/name).open('w') as f:
        csv.writer(f, delimiter='\t',lineterminator='\n').writerows([header,*rows])

def checkpage(p, number, phrases):
    page = subprocess.run(['pdftotext','-layout','-f',str(number),'-l',str(number),p,'-'],capture_output=True,check=True)
    s=' '.join(page.stdout.decode('utf-8').split())
    for phrase in phrases:
        assert phrase in s,(p,number,phrase)

pal = record(med,'pal.pdf','Juste pp. 448–450, 459–460, 855–856. PDF 92–94, 103–104, 499–500.')
for page,needle in [(92,'1839'),(94,'sexdecim laterum'),(103,'1963'),(104,'sedecim laterum'),(499,'Pal. lat. 1116'),(500,'Circulus 16 angulorum describit dies creticos')]:
    checkpage(pal,page,[needle])
for f,loc in [('009r','left and centre, y=255–1500, first ten headings'),('009v','x=235–1030, y=195–1070, headings for 11–17'),('010r','x=258–1040, y=40–485, final groups and day 30')]:
    record(days,f+'.jpg',loc)
record(inst,'skeat.pdf','Chaucer I.18–21, pp. 10–12, PDF 186–188. Skeat note 18 continues at foot of p.11.')
stars=[]
for no in ('54330','47901'):
    p=record(inst,no+'.html','Rete report, lines 57–383. Instrument details, zodiac, scale and star rows.')
    s=p.read_text(encoding='utf-8')
    assert '17 stars' in s
    def cell(txt):
        return ' '.join(html.unescape(re.sub('<[^>]*>','',txt)).split())
    rows=[]
    for row in re.finditer(r'<tr>(.*?)</tr>',s,re.S):
        cells=[cell(x) for x in re.findall(r'<td>(.*?)</td>',row[1],re.S)]
        if len(cells)==5 and cells[-1]=='flamant':
            rows.append([no,len(rows)+1,s.count('\n',0,row.start())+1,*cells])
    assert len(rows)==17
    assert sum(x[3]!='[no name]' for x in rows)==(16 if no=='54330' else 17)
    stars.extend(rows)
table('pointers.tsv','inventory catalogue_row HTML_row_start inscription modern_id mediation declination pointer'.split(),stars)
record(inst,'54330_rete_front.jpg','Rete, x=140–1160, y=460–1490. Compare lettering at upper and lower right.')
record(inst,'54330_tympan_2_a.jpg','Separate fixed plate 2a, x=155–1175, y=500–1525.')
record(inst,'47901_complete_front.jpg','Whole instrument, x=26–1270, y=363–1597. Meridian x=640 near y=480–856.')
h=record(astro,'hafez2010.pdf','Ihsan Hafez, translation of al-Ṣūfī. Printed pp. 192–195, 215–216. PDF 205–208, 228–229.')
for page,phrases in [(205,['Aquarius','Folio 296']),(206,['42 stars,','3 stars much']),(207,['Pisces','Folio 307']),(208,['34 stars,','4 stars, all','Aquarius']),(228,['Argo Navis']),(229,['45 stars,'])]:
    checkpage(h,page,phrases)
table('sources.tsv','local_relative_to_this_folder original_url author_or_institution retrieved edition sha256 locator local_register'.split(),ledger)
report=(here/'README.md').read_text()
for link in re.findall(r'\]\(([^)#]+)', report):
    if not link.startswith('https://'):
        assert (here/link).exists(), link
for path,url,*_ in ledger:
    assert path in report and url in report, path
print(f'Verified {len(ledger)} source hashes and {len(stars)} catalogue entries.')

"""Reproduce the local strawberry screen and recover the quoted passages."""
from pathlib import Path
from hashlib import sha256
import csv, html, re

here = Path(__file__).resolve().parent
root = here.parents[3]
sources, hits, passages = [], [], []
berry = re.compile(r"\b(?:str[aoueæ]+w?[ae]?[bƀ]er|strau?ber|fragar[iíy]|fraga\b|fragul[ae]|fragol[ae]|fraisier|frasier|erd[dt]?beer|ertber|su[mb][a-z]* (?:talm|thalm)|sugh talm)",re.I)
lily = re.compile(r"\b(?:water[ -]?l[yi]l|nen[uú][fpv]|n[yi]mph[ae]|raib\w* uisc|seerose|n[eé]nuph)",re.I)

def digest(p):
    with p.open('rb') as f:
        return sha256(f.read()).hexdigest()

def source(reg, name, loc, alt=None):
    reg = root/'analysis'/reg
    with reg.open() as f:
        reader = csv.reader(f, delimiter=',' if reg.suffix=='.csv' else '\t')
        next(reader)
        row, = [r for r in reader if r[0].endswith('/'+name)]
    if reg.name.startswith('SOURCES-'):
        path,url,author,date,check=row
        version='See author/title field, OCR'
        p=root/path
    else:
        path,url,author,version,date,check=row[:6]
        if reg.parent.name in {'english','german'}:
            version,date=date,version
        p=reg.parent/path
    assert digest(p)==check,name
    file = reg.parent/alt if alt else p
    if alt is None and p.suffix=='.pdf':
        lines=[]
    else:
        raw = file.read_bytes()
        try:
            txt=raw.decode()
        except UnicodeDecodeError:
            txt=raw.decode('latin1')
        lines=[' '.join(html.unescape(re.sub(r'<[^>]+>', '',s) if file.suffix=='.html' else s).split()) for s in txt.split('\n')]
    sources.append([p.relative_to(root),url,author,version,date,check,file.relative_to(root),digest(file),loc,reg.relative_to(root)])
    buf='\n'.join(lines)
    for m in berry.finditer(buf):
        i=buf.count('\n',0,m.start())+1
        context=buf[max(0,m.start()-850):m.end()+850]
        hits.append([file.name,i,m[0],','.join(lily.findall(context)), ' '.join(buf[max(0,m.start()-57):m.end()+85].split())])
    return ['']+lines

for f,n in [('G600005','§§66,89,128,207. Lines 380,1426,1574,1802,2224,6238,6379,6590,10034'),('G600006','§66 lines 1418,6233'),('G600011','whole HTML')]:
    source('recipe-parallels/targeted/sources.tsv', f+'.html', n)
g,t=[source('recipe-reverse/v38/controls/general/sources.tsv',code+'600012.html',n) for code,n in [('G','§§8–12 lines 481–485. Folios 478,485. Header 471,499,517'),('T','§§8–12 lines 474–477. Header 483,495')]]
for vol,n in [('01','XXXVIII pp. 138–141. PDF 260–263. OCR 14942–14954 and 15022–23'),('02','I.ii.21 and III.lxiii. PDF 87,403. OCR 3767–73 and 19447–55')]:
    for ext in ['.pdf','_djvu.txt']:
        source('reproductive-tests/05-recipes/sources.csv','leechdomswortcun'+vol+'cock'+ext,n)
for f,loc in [('Dehistoriastirp00Fuch','38765–69 and 38774–75'),('hin-wel-all-00000417-001','14282ff and 31445ff'),('loperasalernita00camugoog','3565–66'),('alphitaamedicob00mowagoog','5369 and 5390')]:
    source('claim-review/sources/SOURCES-a-02.tsv', f+'_djvu.txt',loc)
source('recipe-parallels/german/sources.tsv','LeidigFrauenheilkunde.pdf','Wardale I 78,13 and Gothaer 29, text 5018–32,10349–51','auxiliary/study.txt')
source('recipe-parallels/english/sources.tsv','ingredients.pdf','PDF pp.20–21 and 43–44. Entries lines 659 and 1416','entries.tsv')
def passage(code,text,start,end):
    a=text.index(start)
    b=text.index(end,a)+len(end)
    passages.append([code,text[a:b]])
passage('G600012 §8 L482',g[482],'Gab cugat an sannsae','fo tri isin lo co n-aidhci sin')
passage('T600012 §8 L474',t[474],'Take tansy','three times in the twenty-four hours')
passage('G600012 §9 L482,485',g[482]+' '+g[485],'praisech ⁊ lus na frangc','gumadh ferr a brigh.')
passage('T600012 §9 L475–476',t[475]+' '+t[476],'cabbage and tansy','the more potent.')
passage('G600012 §10 L485',g[485],'noinin, macall','a mberbadh ar im mi Mai')
passage('T600012 §10 L476',t[476],'daisy, avens','in May butter')
passage('G600012 §12 L485',g[485],'Is iat so na luibi','uinnimint do denam dib sin ar im')
passage('T600012 §12 L477',t[477],'These are the plants','an ointment of these in butter')
assert {(r[0],r[1]) for r in hits if r[3]} == {('G600005.html',1426),('G600005.html',6238),('G600006.html',1418),('G600006.html',6233)}
for file,columns,rows in [
 ('sources','local_path url author version retrieved sha256 scanned_file scanned_sha256 locator register',sources),
 ('hits','file LF_line matched nearby_lily_within_850_characters context',hits),
 ('passages','location excerpt',passages)]:
    with (here/(file+'.tsv')).open('w') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows([columns.split(), *rows])
    print(file,len(rows))

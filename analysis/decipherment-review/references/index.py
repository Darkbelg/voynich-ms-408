"""Find prior work in three existing archives by original heading. No new outcome coding."""
import json,re,csv,hashlib
from pathlib import Path
from urllib.parse import quote
from collections import Counter
import unicodedata
folder=Path(__file__).resolve().parent
B='816e49d80f5451d258511b551060feb070ea9d41'
V='cf24f79faebaca9b40e29fe7536bf9642c502a1c'
J='50bf29c733a31eb5b6d17c064131e3479c9060ed'
tags={
'plant, herbal, root, leaf, label':'plant|herb|pharm|racine|feuill|rostlin|koren|botani|etiket|popisk|etiquett|legende',
'illustration, label':'image|pictu|dessin|figur|obraz|objets|labels?|popisk',
'abbreviation, word, writing':'abrev|zkrat|abr[eé]|prefix|suffix|koncov|predpon|pripon|[a-z]ffix|slov|mot |mots ',
'cipher, encoding':'sifr|chiffr|key |cle |cipher|kodov',
'language, name':'jazyk|langue|hebre|latin|romance|german|jmen|\bnom[s]?\b|lexiq|name |languages?',
'order, context':'ordre|poradi|context|contexte|distance|prediction|predi[kt]|soused',
'line, page, scribe':'lign|radek|radk|page|strank|pisar|copiste|scribe|quire|hand ',
'space, boundary, segmentation':'espace|spac|mezer|boundar|hranic|segment|frontiere|decoup',
'wheel, astronomy, calendar':'roue|anneau|cercle|kolo|kola|hv[e]zd|zodi|zverokr|astro|kalenda|etoil|mois|calend|star ',
'sign, alphabet':'znak|signe|glyph|pismen|alphabet|abeced',
}
seen={};rows=[]
def entry(author,num,heading,section,path,url,loc,version):
    if path not in seen:
        seen[path]=(author,url.split('#')[0],version,hashlib.sha256((folder/path).read_bytes()).hexdigest())
    words=unicodedata.normalize("NFKD",heading+' '+section).encode("ascii","ignore").decode().lower()
    hints=' · '.join(k for k,pattern in tags.items() if re.search(pattern,words))
    rows.append([num,author,heading,section,hints or '—',path,loc,url])
p='../../bouchard-overlap/originals/'
for r in json.loads((folder/p/'sources/research.json').read_text()):
    file=p+r['report']
    url='https://github.com/alxbouchard/voynich-research/blob/'+B+'/'+quote(r['report'])
    entry('Bouchard',r['id'],r.get('question') or r['title'],r.get('group') or r['folder'],file,url,r['report'],B)
    if r.get('report_sha256'):assert r['report_sha256']==seen[file][-1],file
src='EXPERIMENTY_do_2026-10-29.md'
section=''
for n,line in enumerate((folder/src).read_text().splitlines(),1):
    if line.startswith('## '):section=line[3:]
    if line.startswith('### ') and re.match(r'^\d+\.',section):
        url='https://github.com/Bystroushaak/lets_crack_voynich/blob/'+V+'/docs/archiv/'+src+'#L'+str(n)
        entry('Bystroushaak','L'+str(n),line[4:],section,src,url,'Line '+str(n),V)
src='../../plant-precedents/jon/FINDINGS.md'
lines=(folder/src).read_text().splitlines()
for n,line in enumerate(lines,1):
    if line.startswith('## '):section=line[3:]
    if line.startswith('### F-'):
        url='https://github.com/thisisntjon/voynich/blob/'+J+'/FINDINGS.md#L'+str(n)
        entry('thisisntjon',line[4:],lines[n+1].strip('*'),section,src,url,'Line '+str(n),J)
with (folder/'headings.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['id','author','heading','section','search_hints','source','location','url']);w.writerows(rows)
for path,author,url,version in [(p+'sources/research.json','Bouchard','https://github.com/alxbouchard/voynich-research/blob/'+B+'/sources/research.json',B),('SOUHRN.md','Bystroushaak','https://github.com/Bystroushaak/lets_crack_voynich/blob/'+V+'/docs/pozorovani/SOUHRN.md',V)]:
    seen[path]=(author,url,version,hashlib.sha256((folder/path).read_bytes()).hexdigest())
with (folder/'sources.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['local_path','original_url','publisher','local_access_existing_copy','commit','sha256'])
    for path,(author,url,version,sha) in seen.items():w.writerow([path,url,author,'2026-12-17',version,sha])
print(Counter(a[1] for a in rows))

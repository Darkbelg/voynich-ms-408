"""One-page lead search. Nearness is never credited as a formula."""
from pathlib import Path
import csv, subprocess, re, html
base=Path(__file__).resolve().parent
av=subprocess.check_output(['pdftotext','-layout',base/'originals/avicenna.pdf','-']).decode().split('\f')
uu=re.split('ocr page ', (base/'originals/utrecht.html').read_text())[1:]
uu=[html.unescape(re.sub('<[^>]+>', '',p).replace('nbsp;', '')) for p in uu]
# Both ranks remain possible. Deliberately broad word stems, including generic orchids.
queries={
30:'thistle|cardu|eryng|iring|ering|sea holly',
31:'asphodel|affodil|asfodel|mandrag|mandrak|devil.s apple',
32:'cuckoo.pint|aaron|iarus|yari|arum|ari|oxtongue|helminthotheca',
103:'lil[iy]|carrot|dauc',
104:'orchid|orchis|sat[iy]ri|mandrag|mandrak|devil.s apple',
105:'orchid|orchis|sat[iy]ri|dactylorhiza|valerian|ualerian|phu|fu',
106:'asphodel|affodil|asfodel|valerian|ualerian|phu|fu',
107:'onion|cepa|caepa|allium|radish|ra[fph]+an',
108:'cyclam|ciclam|artig?ni|artan[iy]|panis porcin|sowbread|valerian|ualerian|phu|fu',
203:'mandrag|mandrak|devil.s apple|cyclam|ciclam|artig?ni|artan[iy]|panis porcin|sowbread',
204:'cuckoo.pint|aaron|iarus|yari|arum|ari|arrowhead|sagittari'}
groups={9:[30,31,32],24:[103,104,105,106,107,108],38:[203,204]}
with (base/'page-hits.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['source','pdf_page','canister','possible_slots','distinct_text_positions','hits'])
 for source,pages in [('Hamdard',av),('Montanus',uu)]:
  for i,p in enumerate(pages,1):
   s=' '.join(p.casefold().replace('-\n','').split())
   for jar,drawings in groups.items():
    hits={}
    for n in drawings:
     for t in queries[n].split('|'):
      for m in re.finditer(r'\b'+t+(r'\b' if t in {'fu','ari','arum','phu','yari'} else ''),s):
       hits.setdefault(m.start(),[m.group(),set()])[1].add(n)
    if not hits: continue
    seen=set().union(*(v[1] for v in hits.values()))
    w.writerow([source,i+int(source=='Montanus'),jar,len(seen),len(hits),' | '.join(k+' ('+','.join(map(str,sorted(v)))+')' for _,(k,v) in sorted(hits.items()))])

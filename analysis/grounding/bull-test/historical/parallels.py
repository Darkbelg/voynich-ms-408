"""Exploratory test of medieval classifications against the whole indexed wheel groups."""
import csv
from collections import defaultdict
from pathlib import Path
here=Path(__file__).parent
rows=list(csv.DictReader((here/'../../centres/rings.tsv').open(),delimiter='\t'))
# Iudicia §§5–6. Missing signs have no test positions. Keep the two copies of each ram and bull.
predictions=[
 ('Venus','Taurus Libra'),('Mars','Aries Scorpio'),('Mercury','Gemini Virgo'),('Jupiter','Sagittarius Pisces'),
 ('cold and dry','Taurus Virgo Capricorn'),('cold and moist','Cancer Scorpio Pisces'),('hot and dry','Aries Leo Sagittarius'),('hot and moist','Gemini Libra Aquarius')]
A,B='▲■✦▼▼▷','▲■◆▲◈'
with (here/'parallels.tsv').open('w') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(['bands','hypothesis','available_wheels','common_forms','exclusive_forms','shared_by_wheels'])
    for mode in ('inner','all'):
        g=defaultdict(set)
        for r in rows:
            if mode=='inner' and r['innermost']!='1':continue
            if r['known']=='1':g[r['folio']].add(r['signs'])
        assert len(g)==12
        for word in (A,B):
            print(mode,word,[k for k in g if word in g[k]])
        for label,signs in predictions:
            panels=list(dict.fromkeys(r['folio'] for r in rows if r['sign'] in signs.split()))
            common=set.intersection(*(g[k] for k in panels))
            extra={t:[k for k in g if t in g[k]] for t in sorted(common)}
            writer.writerow([mode,label,' '.join(panels),len(common),sum(len(v)==len(panels) for v in extra.values()),' | '.join(k+' '+' '.join(v) for k,v in extra.items())])

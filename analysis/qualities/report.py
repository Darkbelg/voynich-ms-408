"""Combine the study outputs into the offline report."""
from pathlib import Path
import csv, json
d=Path(__file__).resolve().parent
def read(name):
    with (d/(name+'.csv')).open(encoding='utf-8-sig') as file:
        return list(csv.DictReader(file))
data={name:read(name) for name in ['tests','candidates','evidence','panels']}
doc=(d/'report.html').read_text().replace('@@DATA@@',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
(d.parents[1]/'Voynich medicinal qualities.html').write_text(doc)

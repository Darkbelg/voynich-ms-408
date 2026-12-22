"""Count explicit strings by editorial recipe number, without guessing word meanings."""
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / 'north-italy/ricettari'
with (SOURCE / 'sources.tsv').open() as f:
    record = next(r for r in csv.DictReader(f, delimiter='\t') if r['local_path']=='originals/lemme.pdf')
pdf = SOURCE / record['local_path']
assert sha256(pdf.read_bytes()).hexdigest() == record['sha256']
pages = subprocess.check_output(['pdftotext','-layout','-f','13','-l','36',str(pdf),'-']).decode('utf-8')
tags = list(re.finditer(r'\|(\d{1,3})\|',pages))
assert [int(m[1]) for m in tags] == list(range(1,113))
# Recipe numbers are the editor's. Preserve all spelling columns. Count headings too.
oils = ['oio','oyo','ollio','olio','hoio']
honeys = ['miel','mielle']
rows = []
for i,m in enumerate(tags):
    section = pages[m.end():tags[i+1].start() if i+1<len(tags) else len(pages)]
    section = re.sub(r'(?<=\w)-\n[ \t]*(?=\w)', '', section.casefold())
    counts = Counter(re.findall(r"[^\W\d_]+",section))
    row = {'entry':int(m[1]),'printed_start_page':43+pages[:m.start()].count('\f')}
    for term in oils+honeys:
        row[term] = counts[term]
    row['oil_forms'] = sum(counts[w] for w in oils)
    row['honey_forms'] = sum(counts[w] for w in honeys)
    row['ounce_expansions'] = section.count('(on.)')
    rows.append(row)
assert rows[42]['hoio'] and rows[42]['oio'] and rows[42]['mielle']
assert rows[33]['oio'] and rows[33]['olio'] and rows[33]['ounce_expansions']
with (HERE/'coverage.tsv').open('w',newline='') as f:
    out=csv.DictWriter(f, fieldnames=rows[0], delimiter='\t',lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
for key in list(rows[0])[2:]:
    print(key, sum(r[key] for r in rows), 'in', sum(r[key]>0 for r in rows), 'entries')
print('oil & ounce in',sum(r['oil_forms']>0 and r['ounce_expansions']>0 for r in rows))

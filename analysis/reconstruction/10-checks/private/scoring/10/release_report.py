"""Summarise the independent score and check text references only."""
from pathlib import Path
from collections import Counter
import csv, json, hashlib
assert __debug__
base=Path('../shape')
for manifest in ['selector','judge-input','nominations']:
    for line in (base/(manifest+'.sha256')).read_text().splitlines():
        expected,name=line.split(maxsplit=1)
        if Path(name).suffix in ('.csv','.tsv','.md','.sha256'):
            assert hashlib.sha256((base/name).read_bytes()).hexdigest()==expected,name
            print(name,'OK')
def table(name):
    with (base/name).open(newline='') as f:
        return list(csv.DictReader(f,delimiter='\t' if name.endswith('.tsv') else ','))
addr=table('judge/addresses.csv')
rims=table('judge/rims.tsv')
noms={n['id']:n for n in table('nominations.csv')}
assert [a['id'] for a in addr]==[r['id'] for r in rims]
assert all(a.items()<=noms[a['id']].items() for a in addr)
print('All retained judge references agree with the nomination register.')
result=json.loads(Path('independent-score.json').read_text())
with Path('released-report.md').open('x') as out:
    def write(s=''):
        print(s,file=out)
    write('# Independent vote scoring · role 10 · 17 December 2026')
    write()
    write('The [vote manifest](../shape/votes.sha256) matched SHA-256 `3046052784d5623403e264ce3b99f51fb5e14cd2576b3414cfb357789aa267e6`. The top-level and [rim](../shape/rims.sha256) entries and both scorer manifests passed. The [run log](released-run.txt) records the first execution of [version 2](independent_score_v2.py) in released mode. The [reference log](released-references.txt) records the additional nested text-file hashes and judge address check. No errors or warnings occurred. Neither images nor another scorer were inspected during this stage.')
    write()
    write('The [nomination register](../shape/nominations.csv) maps IDs to original Yale coordinates. The [scan register](../shape/scans.csv) pairs source URLs with local files, crop limits and checksums. The [independent check](shape-method.md) covered the two indexed faces of each of 14 groups. Only nominations from the fixed strip between y = 100 and 1100, inset 200 pixels horizontally and subject to the 60-pixel detector margin, were tested. Unnominated ink, rejected candidates and omitted areas do not establish absence. This verifies the arithmetic and record linkage. It cannot certify the visual calls or blinding.')
    write()
    write('The [selector ledger](../shape/selector/calls.csv) contains '+str(dict(Counter(r['call'] for r in table('selector/calls.csv'))))+' by call. The [first judge ledger](../shape/judge/rims.tsv) contains '+str(dict(Counter(r['eligible'] for r in rims)))+' by eligibility. The [second ledger](../shape/judge/uprights.tsv) contains '+str(len(table('judge/uprights.tsv')))+' calls restricted to non-excluded cases with a clear right rim. All addresses match the original positions.')
    write()
    write('The [full result](independent-score.json) preserves links and groups, with R in left–right order and T coded Y/N/U. See [link treatment](shape-v2.md). Each contrast shares source ink with the other, so results remain separate. The adverse calculation assigns −1 to every unclear eligible observation.')
    for contrast,record in result.items():
        write()
        write('## '+contrast)
        write()
        write(f"{len(record['unions'])} scored unions. {sum(bool(l['excluded']) for l in record['links'])} directed links involving excluded endpoints retained outside the comparison graph.")
        write()
        write('|Leaf|Counts|Primary|Adverse|')
        write('|---|---|---:|---:|')
        for leaf,row in record['leaves'].items():
            write(f"|{leaf}|{row['counts']}|{row['primary']}|{row['adverse']}|")
        write()
        for version,t in record['result'].items():
            write(f"{version.capitalize()} gave {t['positive']} positive, {t['negative']} negative and {t['zero']} zero leaves. Decision **{t['outcome']}**.")
            write()
        write('Reversal flagged as fragile.' if record['reversal'] else 'No support-to-contradiction reversal.')

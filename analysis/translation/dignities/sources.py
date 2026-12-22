"""Verify archived files against the dated ledgers. Never fetch from the network."""
import csv, hashlib
from pathlib import Path
root = Path(__file__).resolve().parent
sets = [
    ('../../medieval-reference/cases/padua/sources.tsv',[251,252,253,439,441],(0,1,2,4,3,5)),
    ('../../north-italy/zodiac/sources.tsv',[92,93,94,95,96,158,159],(0,1,2,4,3,5)),
    ('../../sky/aldebaran-medieval/latin/register.csv',[2],(0,3,1,2,4,5)),
    ('../../sky/aldebaran-medieval/sources.csv',[20],(0,1,2,3,4,5)),
]
with (root/'sources.tsv').open('w') as f:
    out=csv.writer(f, delimiter='\t', lineterminator='\n')
    out.writerow(['path','original_url','creator','version','retrieved','sha256','ledger','line'])
    for ledger,lines,cols in sets:
        p=root/ledger
        for line in lines:
            r=next(csv.reader([p.read_text().split('\n')[line-1]],delimiter='\t' if ledger.endswith('.tsv') else ','))
            path,url,who,version,date,digest=[r[i] for i in cols]
            assert hashlib.sha256((p.parent/path).read_bytes()).hexdigest()==digest
            out.writerow([str(Path(ledger).parent/path),url,who,version,date,digest,ledger,line])

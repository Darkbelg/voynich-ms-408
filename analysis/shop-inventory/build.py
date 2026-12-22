"""Bundle the local tables for file:// use. No network or browser server needed."""
from pathlib import Path
import csv, json, sys

base=Path(__file__).resolve().parent
def table(path):
    with (base/path).open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

entries=table('stock/entries.tsv')
equipment={e['dalme'].split('-')[0]:e['interpretation'] for e in table('equipment/equipment.tsv')}
for e in entries:
    e['gloss']=equipment.get(e['start'],'')
    assert (base/'originals'/(e['start'].split('.')[0]+'.jpg')).is_file()
bands=table('bands/bands.tsv')
assert len(entries)==558 and len(bands)==10
assert len(equipment)==sum(bool(e['gloss']) for e in entries)
data='const shop = '+json.dumps(dict(entries=entries,bands=bands),ensure_ascii=False,indent=1)+';\n'
path=base/'data.js'
if '--check' in sys.argv:
    assert path.read_text()==data, 'Rebuild data.js'
else:
    path.write_text(data)

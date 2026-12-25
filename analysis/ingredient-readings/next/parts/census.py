"""Audit the possibility of independently alternating roots and blades, without using caption contents."""
from collections import Counter, defaultdict
from pathlib import Path
import argparse, csv, io, re

here = Path(__file__).resolve().parent
a = here.parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
args=parser.parse_args()


def table(source):
    with (a / source).open() as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    assert len(rows)==len(set(r['id'] for r in rows))==238
    return {r['id']:r for r in rows}


def save(name,fields,rows):
    buf=io.StringIO()
    out=csv.writer(buf,delimiter='\t',lineterminator='\n')
    out.writerow(fields.split())
    out.writerows(rows)
    p=here/name
    if args.check:
        assert p.read_text()==buf.getvalue(),p
    else:
        p.write_text(buf.getvalue())


reg = table('translation/labels/register.tsv')
links = table('translation/labels/large.tsv')
views = table('translation/reask-parts/captions.tsv')
assert links.keys()==views.keys()==reg.keys()
names={}
for line in (a/'claim-review/results/working-names.md').read_text().splitlines():
    fields=line.split('|')
    if len(fields)>4 and fields[1].strip().isdigit() and 1<=int(fields[1])<=71:
        for i in re.findall(r'\((F\d{3})\)',fields[3]):
            assert i not in names
            names[i]=fields[1].strip()
assert len(names)==26
clear=[]
items=[]
for i,x in views.items():
    r,g=reg[i],links[i]
    assert x['status']==g['attachment']==r['status']
    valid=x['status']=='clear' and x['unique']=='1' and x['complete']=='1'
    if valid:
        assert g['search']=='known' and g['face_has_positions']=='1'
        clear.append(i)
    items.append([i,x['scan'],x['folio'],x['drawing'],x['status'],int(valid),r['part'],x['first'],x['second'],x['agreed'],
                  g['target'],g['folio'],g['grade'],names.get(i,'-')])
save('drawing-register.tsv','drawing scan folio box attachment eligible initial_part first second agreed target target_folio grade name_no',items)
strong=[i for i in clear if links[i]['grade']=='strong']
better=[i for i in clear if links[i]['grade'] in ('strong','partial')]
assert (len(clear),len(better))==(101,87)
counts=[]
pairs=[]
for scope,ids in [('all',list(links)),('clear_complete',clear),('strong_or_partial',better),
                  ('strong',strong),('working_name',[i for i in clear if i in names])]:
    for method in ('two_readers','initial_part'):
        by=defaultdict(lambda:defaultdict(list))
        number=Counter()
        scans=set()
        for i in ids:
            part=views[i]['agreed'] if method=='two_readers' else {'mixed':'both','leaf':'blade','unclear':'-'}.get(reg[i]['part'],reg[i]['part'])
            target=links[i]['target'] if scope!='working_name' else names[i]
            number[part]+=1
            by[target][part].append(i)
            if part in ('root','blade'):scans.add(int(views[i]['scan']))
        two=0
        for target,b in sorted(by.items()):
            if b['root'] and b['blade']:
                two+=1
                pairs.append([scope,method,target,' '.join(b['root']),' '.join(b['blade'])])
        counts.append([scope,method,len(ids),*[number[k] for k in ('root','blade','both','-')],two,' '.join(map(str,sorted(scans))) or '-'])
save('counts.tsv','sample coding drawings root blade both unresolved possible_shared_targets single_part_scans',counts)
save('pairs.tsv','sample coding possible_target root_ids blade_ids',pairs)
print('Verified 238 drawings and 26 prior working identifications. Matching uses no transcription of a caption.')

# Compare the separate five-choice exercise with the initial panel assignment.
with (a/'visualize-roots/last-pairs/ranked.tsv').open() as f:
    comparison = list(csv.DictReader(f, delimiter='\t'))
assert len(comparison)==len(set(r['drawing'] for r in comparison))==172
sensitivity=[]
for mode,keep in [('all_before_placement_both_unique',lambda r:r['same_unique']=='1'),('listed_first',lambda r:True),('positive_gap',lambda r:float(r['gap'])>0),
                  ('both_unique',lambda r:r['same_unique']=='1')]:
    by=defaultdict(lambda:defaultdict(list))
    for r in comparison:
        i=f"F{int(r['drawing']):03d}"
        if i not in views or (mode!='all_before_placement_both_unique' and i not in clear) or not keep(r):continue
        by[r['first']][views[i]['agreed']].append(i)
    for target,b in sorted(by.items()):
        sensitivity.append([mode,target,sum(len(part) for part in b.values()),' '.join(b['root']) or '-',
                            ' '.join(b['blade']) or '-',int(bool(b['root'] and b['blade']))])
save('alternative.tsv','sample target drawings roots blades both_available',sensitivity)

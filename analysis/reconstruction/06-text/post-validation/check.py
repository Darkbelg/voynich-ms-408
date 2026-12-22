from assemble import *
import re
def table(path):
 with open(path) as f:return list(csv.DictReader(f,delimiter='\t'))
rows=read('rows.csv');coverage=read('coverage.csv');sources=read('sources.csv');links=read('provenance.csv')
spans=table('spans.tsv')
assert spans==[canonical(r,i,t) for r in readers for i,t in enumerate(account(r),2)]
assert len(spans)==len(links)
assert len(rows)==1+len(left)==1+len(read('lead-gaps.csv')) and len(coverage)==4
assert set((int(t['scan']),int(t['row'])) for t in rows if t['row']!='10H')==set(left)
assert [(r['reader'],r['scan'],r['position']) for r in read('ledger.csv')]==[(r['reader'],r['scan'],r['position']) for r in assignment]
for t in sources:
 assert Path(t['local']).is_file()
 assert len(t['sha256'])==64
for r in readers:
 data=[canonical(r,i,t) for i,t in enumerate(account(r),2)]
 want=[int(t['scan']) for t in assignment if t['reader']==r]
 assert set(map(lambda x:int(x['scan']),data))==set(want)
 groups=defaultdict(list)
 for t in data:
  assert None not in t and None not in t.values() and t['panel']==src[int(t['scan'])]['panel']
  groups[t['scan'],t['line']].append(int(t['order']))
 for k,orders in groups.items():assert sorted(orders)==list(range(1,len(orders)+1)),(r,k,orders)
for i,(t,p) in enumerate(zip(spans,links),2):
 assert int(p['export_line'])==i
 assert all(t[k]==p[k] for k in ('reader','scan','line','order'))
 for key in ('tiff','reader_file','key_and_qualifications','native_context','face_context'):assert Path(p[key]).is_file(),p[key]
for p in Path('.').rglob('*.md'):
 for rel in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not rel.startswith('https://'): assert (p.parent/rel).is_file(),(p,rel)
for t in read('lead-gaps.csv'):
 assert Path(t['image']).is_file()
 if t['width151']:assert int(t['x1'])-int(t['x0'])==int(t['width151'])
for t in read('stretches.csv'):assert int(t['x1'])>int(t['x0'])
for t in coverage:
 assert int(t['spans'])==sum(r['scan']==t['scan'] for r in spans)
 assert int(t['register_entries'])==sum(int(t[k]) for k in ('paired_rows','single_rows','absent_rows'))
print('Checked assignments, field values, coordinate bounds during assembly, span order, reader export with documented seam orders, context and offline links, probe widths, row and coverage totals.')
print('Reader records',len(spans),'Register with offset',len(rows),'Non-body records',len(read('other.csv')),'Window flags',len(read('flags.csv')))
samples=read('lead-gaps.csv')+read('extra-gaps.csv')+read('lastprobe.csv')
measured=[t for t in samples if t['width151']]
assert len(measured)==170 and sorted((int(t['scan']),int(t['row'])) for t in measured if t['row'].isnumeric())==sorted(left)
for t in measured:assert int(t['x1'])-int(t['x0'])==int(t['width151'])
print('Directly sampled openings',len(measured),'including two at differing heights in 187. Retained at stricter threshold',sum(bool(t['width167']) for t in measured))
assert sum(bool(t['gap_px']) for t in spans)==498
lookup={r:account(r) for r in readers}
for t,p in zip(spans,links):
 filed=lookup[p['reader']][int(p['file_line'])-2]
 assert dict(t,order=p['initial_order'])==filed
for g in read('gaps.csv')[:4]:
 assert sum(bool(t['gap_px']) for t in lookup[g['reader']])==int(g['reported'])
assert Counter(t['window_support'] for t in read('stretches.csv'))=={'paired':1012,'single':1090,'no window':47}
print('Provenance restores every original field. Gap counts match the four reader files. Window support totals match report.')

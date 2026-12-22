from group import *
readers=['r05','r06']
raws=[Path(rd+'/spans.tsv').read_bytes() for rd in readers]
header=(H.replace(' ','\t')+'\n').encode()
assert all(raw.startswith(header) for raw in raws)
Path('spans.tsv').write_bytes(raws[0].rstrip(b'\n')+b'\n'+raws[1][len(header):])
rs=readtab('spans.tsv')
write('lines.tsv','scan reader line x0 y0 x1 y1 spans gap_entries',[[*key,*bounds(group),len(group),sum(bool(r['gap_px']) for r in group)] for key,group in groups(rs).items()])
tiles=readtab('guide.tsv')
def contains(t,r):
 return t['scan']==r['scan'] and all(int(t[k])<=int(r[k]) for k in ('x0','y0')) and all(int(t[k])>=int(r[k]) for k in ('x1','y1'))
paths=[]
for i,r in enumerate(rs,2):
 matches=[t for t in tiles if contains(t,r)]
 matches.sort(key=lambda t: (t['kind']=='surface',t['kind']=='band'))
 paths.append([i,r['scan'],r['reader'],r['line'],r['order'],matches[0]['file'] if matches else '', ' '.join(t['file'] for t in matches[1:])])
write('locator.tsv','record scan reader line order crop other_containing_crops',paths)
print(len(rs),'records,',sum(not p[5] for p in paths),'without a containing crop')

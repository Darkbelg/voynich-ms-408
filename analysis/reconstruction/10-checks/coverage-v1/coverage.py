"""Public development coverage, from frozen records only. Run from any directory."""
from pathlib import Path
from collections import Counter, defaultdict
from hashlib import sha256
import csv, io

here=Path(__file__).resolve().parent
base=here.parents[1]
def verified(path,digest):
    data=(base/path).read_bytes()
    assert sha256(data).hexdigest()==digest,path
    return data.decode('utf-8-sig')

def manifest(text):
    pairs=[s.split('  ',1) for s in text.splitlines()]
    result={name:digest for digest,name in pairs}
    assert len(result)==len(pairs)
    return result

common=manifest(verified('coordination/development-v1.sha256','226794b902cd8ea03370f24aa2d45ea15ead70fec81f6eb904f0ac0b3ccfedd0'))
def table(folder,name):
    path=folder+name
    data=verified(path,local[folder][name] if folder else common[name])
    return list(csv.DictReader(io.StringIO(data),delimiter='\t' if name.endswith('.tsv') else ','))

local={str(Path(f).parent)+'/':manifest(verified(f,d)) for f,d in common.items() if f.endswith('/frozen.sha256')}
split=table('','10-checks/split.csv')
assert [int(r['scan']) for r in split]==list(range(1,214))
dev={int(r['scan']) for r in split if r['split']=='development'}
nav=defaultdict(list)
for row in table('','coordination/development-navigation.csv'):
    nav[int(row['scan'])].append(row)
assert set(nav)==dev
def rect(r,names=('x0','y0','x1','y1')):
    return tuple(int(r[k]) for k in names)
def meet(a,b):
    return max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3])
def positive(a):
    return a[0]<a[2] and a[1]<a[3]
def intersects(a,b):
    return any(positive(meet(x,y)) for x in a for y in b)
def fields(r):
    return int(r['scan']),r['reader'].removeprefix('r')
def save(name,rows):
    with (here/name).open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerows(rows)

scans=[['scan','group','split','team','assignment_a','assignment_b','spans_a','spans_b','lead_in_export','reader_boxes_intersect','coverage']]
panels=[['scan','panel','reader_a','reader_b','a_intersects','b_intersects','shared_box_intersection']]
gapcheck=[['team','reader','side_in_local_order','filled','explicit_zero','no_adjacent_order_in_export']]
assert len(local)==6
for folder,(lo,hi) in zip(local,[(1,60),(61,104),(105,134),(135,158),(159,182),(183,213)]):
    team=folder[:2]
    region=set(range(lo,hi+1))
    coverage=table(folder,'coverage.csv')
    assert Counter(int(r['scan']) for r in coverage)==Counter(region)
    assert {int(r['scan']) for r in coverage if not r['status'].startswith('excluded')}==dev&region
    assignment=table(folder,'assignment.csv')
    positions=defaultdict(dict)
    pair=defaultdict(list)
    for r in assignment:
        s,a=fields(r)
        p=int(r['position'])
        assert s in dev&region and a not in pair[s] and p not in positions[a]
        positions[a][p]=s
        pair[s].append(a)
    assert set(pair)==dev&region and len(positions)==10
    for s in pair:
        a,b=sorted(pair[s])
        assert [positions[a][i+1] for i in range(len(positions[a]))]==[positions[b][i+1] for i in reversed(range(len(positions[b])))]
    rows=table(folder,'spans.tsv')
    boxes=defaultdict(list)
    links=set()
    gapcounts=defaultdict(Counter)
    for r in rows:
        s,a=fields(r)
        assert s in dev&region and (a in pair[s] or (a=='lead' and team=='05'))
        box=rect(r)
        assert positive(box) and min(box)>=0 and box[2]<=max(int(p['right']) for p in nav[s]) and box[3]<=max(int(p['bottom']) for p in nav[s])
        boxes[s,a].append(box)
        key=(s,r['panel'],a,r['line'],int(r['order']))
        assert key not in links,key
        links.add(key)
    for r in rows:
        s,a=fields(r)
        side=-1 if team in ('01','04','06') or (team=='05' and a in ('04','08')) else 1
        counts=gapcounts[a,side]
        if r['gap_px']!='':
            counts['filled']+=1
            counts['zero']+=int(r['gap_px'])==0
            counts['missing']+=(s,r['panel'],a,r['line'],int(r['order'])+side) not in links
    for (a,side),n in sorted(gapcounts.items()):
        gapcheck.append([team,a,'preceding' if side<0 else 'following',n['filled'],n['zero'],n['missing']])
    for s in sorted(region):
        entry=split[s-1]
        prefix=[s,entry['group'],entry['split']]
        if s not in dev:
            scans.append(prefix+['']*7+['excluded'])
            continue
        a,b=sorted(pair[s])
        x,y=boxes[s,a],boxes[s,b]
        shared=intersects(x,y)
        status='partial, two reader exports' if x and y else ('partial, one reader export' if x or y else 'notes, no short spans')
        scans.append(prefix+[team,a,b,len(x),len(y),len(boxes[s,'lead']),int(shared),status])
        for p in nav[s]:
            area=rect(p,('left','top','right','bottom'))
            u,v=([meet(r,area) for r in reader if positive(meet(r,area))] for reader in (x,y))
            panels.append([s,p['panel'],a,b,len(u),len(v),int(intersects(u,v))])
    print(folder,len(rows),'rows',len(assignment),'assignments',sum(len(v)-len(set(v)) for v in boxes.values()),'repeated within-reader boxes')
save('scans.csv',scans)
save('panel-intersections.csv',panels)
save('gap-links.csv',gapcheck)
print('scan exceptions',[(r[0],r[6:]) for r in scans[1:] if r[-2]==0])
print('panel exceptions',[r for r in panels[1:] if not r[-1]])
print('link exceptions',[r for r in gapcheck[1:] if r[-1]])

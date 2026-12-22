"""Reproduce the angular and neighbour checks from name.md. No network or writes."""
import csv, json, math, subprocess
from collections import defaultdict
from pathlib import Path
here = Path(__file__).resolve().parent
base = here.parent/'centres'
panels = json.loads((base/'wheels.js').read_text().split('=',1)[1].strip().rstrip(';'))
centres = {p['folio']:(p['x'], p['y']) for p in panels}
rings = defaultdict(list)
with (base/'rings.tsv').open() as f:
    for r in csv.DictReader(f, delimiter='\t'):
        x,y = centres[r['folio']]
        a,b,c,d = map(int,r['box'].split())
        r['angle'] = math.degrees(math.atan2((a+c)/2-x, y-(b+d)/2)) % 360
        rings[r['folio'],r['band']].append(r)

def pairs(rows):
    for a,b in zip(rows,rows[1:]+rows[:1]):
        t = (a['angle']+((b['angle']-a['angle'])%360)/2)%360
        yield t,a,b

inner={k:list(pairs(v)) for (k,_),v in rings.items() if v[0]['innermost']=='1'}
def delta(a,b):
    return (a-b+180)%360-180

def slot(folio,i):
    group = inner[folio]
    t = group[i][0]
    return (t-delta(t,group[i-1][0])/2,t+delta(group[(i+1)%len(group)][0],t)/2)

angles=[]
for f,run in [('71v','13003402'), ('72r1','13007702')]:
    i=next(i for i,(_,a,b) in enumerate(inner[f]) if a['run']==run)
    t,a,b=inner[f][i]
    angles.append(t)
    print(f, 'angular centres, pair midpoint, nearest interval',a['angle'],b['angle'],t,slot(f,i))
for f,group in inner.items():
    print(f)
    for angle in [*angles,sum(angles)/2]:
        t,a,b=min(group,key=lambda p:abs(delta(p[0],angle)))
        print('  %.1f -> %.1f'%(angle,t),*[(r['run'],r['signs'],r['box']) for r in (a,b)])

def complete(key):
    return {a['codes']+' / '+b['codes'] for _,a,b in pairs(rings[key]) if a['known']==b['known']=='1'}

def windows(key,n):
    stream=[(g,r['run'],j+1) for r in rings[key] for j,g in enumerate(r['codes'].split() if r['known']=='1' else ['?'])]
    out={}
    for i in range(len(stream)):
        seg=(stream*2)[i:i+n]
        pat=tuple(t[0] for t in seg)
        if '?' not in pat:
            out[pat]=(seg[0][1:],seg[-1][1:])
    return out

for n in [11,10,9,8,7,6,5]:
    for s in rings:
        if s[0]!='70v1': continue
        for t in rings:
            if t[0]!='71r': continue
            if n==11: print('complete ram pairs', s,t,complete(s)&complete(t))
            if n<11 and any(rings[k][0]['innermost']!='1' for k in (s,t)): continue
            x,y=windows(s,n),windows(t,n)
            for pat in x.keys()&y.keys():
                print('ram overlap',s,t,n,pat,x[pat],y[pat])

marks=defaultdict(str)
out=subprocess.check_output(['node',str(here.parent/'display.cjs'),'125'],text=True)
for line in out.splitlines():
    m=line.split('\t')
    if m[1].startswith('125004'):
        marks[m[1]]+=m[5] if m[6]==m[11]=='0' else '?'
print('f69r, line 4',dict(marks))
for ids in [ ['03','04'], ['07','08'], ['04'], ['07'] ]:
    pat=''.join(marks['125004'+i] for i in ids)
    print('flank',pat)
    for key,v in rings.items():
        txt=''.join(r['signs'] if r['known']=='1' else '?' for r in v)
        if pat in txt+txt[:len(pat)-1]: print(key)

for f,run,cx,cy in [('71v','13003402',1400,1430),('72r1','13007702',3220,1420)]:
    group=inner[f]
    for _,r,_ in group:
        a,b,c,d=map(int,r['box'].split())
        r['angle']=math.degrees(math.atan2((a+c)/2-cx,cy-(b+d)/2))%360
    inner[f]=list(pairs([r for _,r,_ in group]))
    i=next(i for i,(_,a,b) in enumerate(inner[f]) if a['run']==run)
    print('layout.md alternate centre',f, inner[f][i][0],slot(f,i))

# Keep the bull sequence intact, vary the extent of either immediate neighbour.
line=''.join(marks.values())
left,right=line.split('▲■✦▼▼▷▲■◆▲◈')
for f in ('70v1','71r','72r2'):
    pool={''.join(r['signs'] if r['known']=='1' else '?' for r in v)
          for k,v in rings.items() if k[0]==f}
    for flank in (left,right):
        options=[flank[-n:] if flank==left else flank[:n] for n in range(1,len(flank)+1)]
        print(f,flank,[s for s in options if '?' not in s and any(s in txt*2 for txt in pool)])

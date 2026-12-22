"""Section and location of each run, including excluded ones."""
from common import *
panels=defaultdict(list)
for row in csv.DictReader(open(root/'../../../inventory/panels.csv')):
    panels[int(row['scan'])].append(row)
plants={(int(r['scan']),r['folio']) for r in csv.DictReader(open(root/'../../plant-label-index/herbal.csv'))}
def panel(r):
    x,y,a,b=map(int,r['box'].split())
    p=panels[int(r['scan'])]
    return 'f'+max(p,key=lambda j:max(0,min(a,int(j['right']))-max(x,int(j['left'])))*max(0,min(b,int(j['bottom']))-max(y,int(j['top']))))['panel']
def section(n,p):
    if (n,p) in plants:return 'plant'
    if 121<=n<=126:return 'sky'
    if 127<=n<=134:return 'zodiac'
    if 161<=n<=164 or 175<=n<=182:return 'jars'
    if 135<=n<=154:return 'baths'
    if 183<=n<=205:return 'final'
    if 155<=n<=158 or n==114:return 'diagrams'
    return 'other'
sections=['sky','zodiac','plant','jars','baths','final','diagrams','other']
label={}
wheel={}
for z in read('../lunar-actions/label_test.tsv'):
    for w in z['runs'].split():
        label[int(w)]=z['kind']
        wheel[int(w)]='f'+z['wheel']
stars=[6,*range(10,38),*range(55,79)]
for r in words:
    n=int(r['scan']);s=int(r['segment']);p=wheel.get(r["w"]) or panel(r)
    r.update(n=n,s=s,p=p,sec=section(n,p),site=label.get(r['w'],'star' if n==123 and s in stars else ''))
    r['reason']='duplicate through hole' if (n,s)==(130,79) else 'edge or extra' if s>=900 else 'span or feature' if r['flag'] else 'unresolved or tentative' if not r['ok'] else ''
    r['use']=not r['reason']
index={r['w']:r for r in words}
by=defaultdict(list)
for r in words:
    if r['use']: by[r['signs']].append(r)
def group(s,sec):
    return [r for r in by.get(s,[]) if r['sec'] in sec.split()]
def candidates():
    for s in stars:
        yield 'star',str(s),[r for r in words if r['n']==123 and r['s']==s]
    for i,z in enumerate([z for z in read('../lunar-actions/label_test.tsv') if z['kind']=='figure']):
        yield 'figure',z['wheel']+'-'+str(i+1),[index[int(w)] for w in z['runs'].split()]

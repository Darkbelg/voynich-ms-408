"""Generate same-scale evidence strips and wider context from Yale originals only."""
from pathlib import Path
import tempfile, json, csv, hashlib, subprocess
d=Path(__file__).resolve().parent
a=d.parents[1]
v=a/'dictionary/10-review/visual/symbols/current'
b=a/'parallel'
def read(p,sep='\t'):
    with open(p) as f: yield from csv.DictReader(f,delimiter=sep)
def save(p,fields,rows):
    with (d/p).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def vip(*args):subprocess.run(['vips',*map(str,args)],check=True)
originals={int(x['order']):x for x in read(a/'dictionary/10-review/corpus/sources.csv',',')}
sites={
 'NE':(124032001,124032006),'SE':(124036001,124036006),'SW':(124040001,124040006),'NW':(124044001,124044008),
 'NE-outer':(124033001,124033004),'SE-outer':(124037001,124037007),'SW-outer':(124041001,124041005),'NW-outer':(124045001,124045005),
 'cut':(124030010,124030013),'nearcut':(124030003,124030019),'front':(123108001,123108004),
 'spoke03':(126053001,126053005),'spoke10':(126060001,126060005),'spoke17':(126067001,126067007),'spoke24':(126074001,126074008),
 'ram1':(128016007,128016011),'ram2':(129025006,129025011),'ram3':(128015009,128015014),
 'foot':(119033006,119033017),'middle':(119013003,119013012),'leaf':(42004011,42004020),
 'plant1':(74001001,74001005),'plant2':(74014001,74014004),'open1':(331,334),'open2':(361,364),
 'side':(141039012,141039025),
 'zero1':(44001018,44001021),'zero2':(154001001,154001004),
 'repeat1':(138013012,138013017),'repeat2':(138013018,138013022),
 'repeat3':(138013030,138013035),'repeat4':(138013036,138013040),
 'line7':(138013012,138013040),'parallel':(193047030,193047035),
 'forward':(193029037,193029047),'back':(193039043,193039053)}
scans=sorted({n//1000000 if n>=1000000 else 3 for n,j in sites.values()})
sources=[];paths={}
for s in sorted(set(scans)|{11,195,114,121,122,125,133,134,135,138,144,151,153,175,176,180,194}):
    r=originals[s]
    p=a.parent/r['file']
    assert sha(p)==r['sha256']
    paths[s]=p
    sources.append([s,r['yale_label'],'../../../'+r['file'],r['yale_original_url'],r['institution'],r['image_id'],r['retrieved'],'2026-12-24' if s==44 else '',r['sha256']])
save('sources.tsv','scan label local original author version retrieved restored sha256',sources)
held={int(r['ink']) for r in read(v/'held.tsv')}
key={r['code'] for r in read(v/'key.tsv')}
outside={int(r['ink']) for r in read(b/'outside.csv',',')}
where={(int(r['ink']),int(r['part'] or 0)):r for r in read(v/'locations.tsv') if int(r['scan']) in scans}
words={int(r['word']):r for r in read(v/'words.tsv') if int(r['scan']) in scans}
with subprocess.Popen(['node',b/'inventory.cjs',*map(str,scans)],stdout=subprocess.PIPE) as p:
    ms=[json.loads(line) for line in p.stdout]
    assert p.wait()==0
out=d/'ink'
out.mkdir(exist_ok=True)
rows=[]
for tag,(i,j) in sites.items():
    mm=[m for m in ms if i<=m['id']<=j]
    assert sorted({n for m in mm for n in [m['id'],*m['aliases']] if i<=n<=j})==list(range(i,j+1)),tag
    for m in mm:
        assert not outside.intersection([m['id'],*m['aliases']])
        loc=where[m['id'],m['part'] or 0]
        assert list(map(int,loc['box'].split()))==m['box']
        assert (m['code'] or '')==loc['code'] and (m['code'] in key or m['id'] in held)
        assert int(loc['word'])==m['word'] and loc['variant']==(m['variant'] or '')
    s=mm[0]['scan'];r=originals[s]
    x,y,u,w=zip(*(m['box'] for m in mm))
    refs=list(dict.fromkeys(m['word'] for m in mm))
    box=[min(x),min(y),max(u),max(w)]
    rows.append([tag,s,mm[0]['line'],i,j,*box,' '.join(map(str,refs)),' '.join(words[k]['before'] for k in refs),words[refs[-1]]['after'],' '.join(str(m['id']) for m in mm if m['id'] in held or m['tentative'])])
    left=max(0,box[0]-200);top=max(0,box[1]-190)
    vip('crop',paths[s],out/(tag+'.png'),left,top,min(int(r['width']),box[2]+200)-left,min(int(r['height']),box[3]+190)-top)
save('sites.tsv','detail scan row first last x1 y1 x2 y2 book_runs before_each after_last unresolved_or_tentative',rows)

def size(f,n):
    return int(subprocess.check_output(['vipsheader','-f',n,str(f)]))
def align(tag,dx=0,dy=0):
    entry=next(r for r in rows if r[0]==tag)
    angle=float(words[int(entry[9].split()[0])]['rotation'])
    inpic=out/(tag+'.png')
    with tempfile.TemporaryDirectory() as tmp:
        q=Path(tmp)/'rot.v'
        vip('rotate',inpic,q,(-angle)%360)
        vip('crop',q,out/(tag+'-line.png'),(size(q,'width')-260)//2+dx,(size(q,'height')-134)//2+dy,260,134)
def strip(name,tags):
    with tempfile.TemporaryDirectory() as tmp:
        q=Path(tmp)/'join.v'
        vip('arrayjoin',' '.join(str(out/(t+'-line.png')) for t in tags),q,'--across',1,'--shim',6,'--background','255 255 255')
        vip('resize',q,d/(name+'.png'),2)
for tag in list(sites)[:18]:align(tag,0,-6 if tag=='NW' else 0)
for tag in ['zero1','zero2','repeat1','repeat2','repeat3','repeat4','parallel']:align(tag)
strip('zeros',['zero1','zero2'])
strip('body',['repeat1','repeat2','repeat3','repeat4'])
strip('parallel',['SW','repeat1','parallel'])
vip('crop',paths[138],out/'row.png',1100,597,1140,203)
strip('four',['NE','SE','SW','NW'])
strip('transfer',['spoke03','spoke10','spoke17','spoke24'])
strip('ram',['ram1','ram2','ram3'])
strip('beyond',['NE-outer','cut','SE-outer'])
vip('crop',paths[124],out/'wheel.png',3510,675,2080,2080)
vip('crop',paths[124],out/'division.png',3625,895,610,515)
vip('crop',paths[126],out/'second.png',980,830,1800,1800)
vip('crop',paths[123],out/'first.png',4500,360,3010,2940)
vip('crop',paths[119],out/'near-figure.png',140,2840,1200,850)

for tag,x,y in [('forward',1615,1822),('back',1892,2414)]:
    vip('crop',paths[193],out/(tag+'-pair.png'),x,y,430,155)
with tempfile.TemporaryDirectory() as tmp:
    f=Path(tmp)/'stack.v'
    vip('arrayjoin',' '.join(str(out/(t+'-pair.png')) for t in ['forward','back']),f,'--across',1,'--shim',6,'--background','255 255 255')
    vip('resize',f,d/'reverse.png',2)

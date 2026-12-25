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
 '106v-guess':(190002022,190002034),
 '108r-test':(193048030,193048050),'108v-test':(194040008,194040028),
 '84r':(153024028,153024040),'76v':(138037023,138037036),
 '108v':(194050011,194050037),'111r':(195020027,195020047),
 '106v-a':(190011024,190011038),'106v-b':(190016021,190016035),'115v':(204034020,204034038),
 '108r':(193047024,193047042),'108v-above':(194043027,194043039),'108v-five':(194008007,194008037),
 '106r':(189021016,189021024),'34v':(68010007,68010025),
 '80v':(146010015,146010030),'82v':(150005013,150005028),
 '31r':(61004026,61004029),'112r':(197011025,197011029),
 '113v':(200029001,200029014),'111v':(196002034,196002046),'108v-model':(194034009,194034024),
 '111v-22':(196005014,196005037),'108v-22':(194035020,194035042)}
for row in read(d/'tips/reveal.tsv'):
    i=int(row['ink'])
    sites['tip-'+row['item']]=(i-1,i+1)
scans=sorted({n//1000000 for n,j in sites.values()})
sources=[];paths={}
for s in sorted(set(scans)|{139,144,191,192,205,183,199,184,149,181}):
    r=originals[s]
    p=a.parent/r['file']
    assert sha(p)==r['sha256']
    paths[s]=p
    sources.append([s,r['yale_label'],'../../../'+r['file'],r['yale_original_url'],r['institution'],r['image_id'],r['retrieved'],'2026-12-24' if s in (61,62,68,139) else '',r['sha256']])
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
def plate(name,width,height,locs,factor):
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)
        for k,(s,x,y) in enumerate(locs):vip('crop',paths[s],base/f'{k}.v',x,y,width,height)
        vip('arrayjoin',' '.join(str(base/f'{k}.v') for k in range(len(locs))),base/'all.v','--across',1,'--shim',6,'--background','255 255 255')
        vip('resize',base/'all.v',d/(name+'.png'),factor)
plate('parallel',723,99,[(194,963,3013),(195,1145,1161)],1.7)
plate('change',183,91,[(194,1094,3010),(195,1279,1151)],3)
plate('first',751,128,[(190,1278,870),(190,1348,1191),(204,1534,2249)],1.45)
plate('repeat',627,118,[(146,1625,947),(150,1323,813)],1.7)
plate('three',654,132,[(194,1094,2998),(195,1281,1140),(193,1262,2883)],1.65)
plate('faint',245,114,[(61,1255,659),(197,1192,789)],2.3)
plate('five',948,159,[(194,791,601)],1.25)
plate('test',695,125,[(193,1504,2940),(194,944,2439)],1.6)
plate('other',520,133,[(138,2142,2347),(153,1216,2523)],1.9)
plate('join',384,112,[(194,962,3006),(195,1143,1145),(194,1548,2620),(189,835,1505)],2)
plate('guess',465,122,[(190,1335,244),(150,1410,815)],1.9)

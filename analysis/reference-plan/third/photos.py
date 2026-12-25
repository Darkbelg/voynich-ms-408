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
 '82-start':(149001019,149001028),'82-fourth':(149004018,149004022),'82-low':(149024026,149024030),'82-figure':(149113001,149113006),
 '102-row':(181014001,181014041),'102-upper':(181104001,181104005),'102-middle':(181110001,181110005),'102-lower':(181119001,181119007),'102-seven':(181007012,181007026),
 '100-figure':(177115001,177115006),'100-text':(177002015,177002019),
 '113-six':(199006007,199006017),'82-second':(149028009,149028018),'89-second':(162044008,162044017),'103-second':(183046008,183046017),
 '83-figure':(152103001,152103007),'83-text':(152005039,152005045),
 'margin':(206904001,206904008),'76':(138025001,138025008),'104':(185028013,185028022),
 'bull2':(130048001,130048006),'bull5':(130051001,130051008),'gem14':(130108001,130108006),'gem15':(130109001,130109008),'gem16':(130110001,130110006),
 'pale1':(130027001,130027007),'pale2':(130028001,130028005),'95-a':(171003028,171003034),'95-b':(171004030,171004035),'95-c':(171005013,171005019),
 '58-a':(115010001,115010005),'58-b':(115010017,115010024),'58-c':(115011007,115011013)}
for i,j in [(103001,103005),(107001,107004),(109001,109004),(5038,5041),(16048,16051),(21022,21026),(27011,27014),(28004,28007),(41022,41026)]:
    sites['80-'+str(i)]=(145000000+i,145000000+j)
scans=sorted({n//1000000 for n,j in sites.values()})
sources=[];paths={}
for s in sorted(set(scans)|{42,104,119,163,174,175,176,180,182,186}):
    r=originals[s]
    p=a.parent/r['file']
    assert sha(p)==r['sha256']
    paths[s]=p
    sources.append([s,r['yale_label'],'../../../'+r['file'],r['yale_original_url'],r['institution'],r['image_id'],r['retrieved'],'2026-12-24' if s in (104,149,152,171,206) else '',r['sha256']])
for r in read(a/'bouchard-overlap/sources.csv',','):
    f=r['local_path']
    for sub in ('rival','notes'):
        path=(d/sub/f if sub=='rival' else d/sub/'originals'/Path(f).name)
        if not path.is_file():continue
        assert sha(path)==r['sha256']
        sources.append(['',path.name,str(path.relative_to(d)),r['original_url'],r['publisher'],r['commit'],r['retrieval_date'],'',r['sha256']])
assert len(sources)==len(paths)+2
save('sources.tsv','scan label local original author version retrieved restored sha256',sources)
held={int(r['ink']) for r in read(v/'held.tsv')}
key={r['code'] for r in read(v/'key.tsv')}
outside={int(r['ink']) for r in read(b/'outside.csv',',')}
where={int(r['ink']):r for r in read(v/'locations.tsv') if int(r['scan']) in scans}
words={int(r['word']):r for r in read(v/'words.tsv') if int(r['scan']) in scans}
with subprocess.Popen(['node',b/'inventory.cjs',*map(str,scans)],stdout=subprocess.PIPE) as p:
    ms=[json.loads(line) for line in p.stdout]
    assert p.wait()==0
out=d/'ink'
out.mkdir(exist_ok=True)
rows=[]
for tag,(i,j) in sites.items():
    mm=[m for m in ms if i<=m['id']<=j]
    assert [m['id'] for m in mm]==list(range(i,j+1)),tag
    for m in mm:
        assert not outside.intersection([m['id'],*m['aliases']])
        loc=where[m['id']]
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
plate('together',390,116,[(149,1214,406),(181,712,2742),(199,387,464)],2)
plate('other',460,122,[(149,646,2334),(162,6105,2496),(183,655,2671)],2)
plate('alone',199,114,[(149,1622,3316),(177,636,2006),(181,715,2739)],2)
plate('nearby',598,120,[(181,717,2742)],1.8)
plate('last',388,121,[(206,615,505),(138,763,1555),(185,907,1998)],2)
plate('three',218,110,[(152,2249,2572),(152,2393,476)],2)
vip('crop',paths[149],out/'around.png',800,160,1030,875)
vip('crop',paths[181],out/'blocks.png',590,1920,2000,1110)

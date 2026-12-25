from pathlib import Path
import tempfile,hashlib,subprocess,csv,random,json,collections,itertools
d=Path(__file__).resolve().parent
a=d.parents[1]
v=a/'dictionary/10-review/visual/symbols/current'
b=a/'parallel'
def read(p,sep='\t'):
 with open(p) as f:return list(csv.DictReader(f,delimiter=sep))
def save(p,fields,rows):
 with (d/p).open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(fields.split());w.writerows(rows)
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
originals={int(x['order']):x for x in read(a/'dictionary/10-review/corpus/sources.csv',',')}
sites={140:(140011011,140011024),143:(143035008,143035022),138:(138017025,138017046),142:(142023013,142023037),153:(153028001,153028018),154:(154012007,154012021),193:(193031028,193031044),194:(194031028,194031045)}
eligible=collections.defaultdict(list)
for r in read(d/'space/tip-sites.tsv'):
 s=int(r['scan'])
 if r['prefix']=='0' and r['source']=='unknown' and s not in {*sites,124} and (a.parent/originals[s]['file']).is_file():eligible[s].append(r)
sel=[]
for s,rr in eligible.items():
 pairs=[(x,y) for x,y in itertools.combinations(rr,2) if x['cups']!=y['cups']]
 if pairs:sel.extend(min(pairs,key=lambda q:(abs(int(q[0]['line'])-int(q[1]['line'])),sum(int(r['shaft']) for r in q),int(q[0]['shaft']))))
assert len(sel)==56,len(sel)
random.Random(408).shuffle(sel)
scans=sorted({*sites,*(int(r['scan']) for r in sel)})
src=[];paths={}
for s in scans:
 r=originals[s];p=a.parent/r['file']
 assert sha(p)==r['sha256']
 paths[s]=p
 src.append([s,r['yale_label'],'../../../'+r['file'],r['yale_original_url'],r['institution'],r['image_id'],r['retrieved'],'2026-12-24' if s==142 else '',r['sha256']])
save('sources.tsv','scan label local original author version retrieved restored sha256',src)
held={int(r['ink']) for r in read(v/'held.tsv')}
key={r['code'] for r in read(v/'key.tsv')}
outside={int(r['ink']) for r in read(b/'outside.csv',',')}
where={(int(r['ink']),int(r['part'] or 0)):r for r in read(v/'locations.tsv') if int(r['scan']) in scans}
words={int(r['word']):r for r in read(v/'words.tsv') if int(r['scan']) in scans}
with subprocess.Popen(['node',b/'inventory.cjs',*map(str,scans)],stdout=subprocess.PIPE) as p:
 ms=[json.loads(line) for line in p.stdout]; assert p.wait()==0
byid={m['id']:m for m in ms}
def check(mm):
 for m in mm:
    assert not outside.intersection([m['id'],*m['aliases']])
    loc=where[m['id'],m['part'] or 0]
    assert list(map(int,loc['box'].split()))==m['box']
    assert (m['code'] or '')==loc['code'] and (m['code'] in key or m['id'] in held)
    assert int(loc['word'])==m['word'] and loc['variant']==(m['variant'] or '')
def vip(*args):subprocess.run(['vips',*map(str,args)],check=True)
def crop(s,out,x,y,w,h):
 r=originals[s];x=max(0,min(int(r['width'])-w,x));y=max(0,min(int(r['height'])-h,y))
 vip('crop',paths[s],out,x,y,w,h)
 return (x,y,w,h)
book=[];guides=[];idx=[];stats=[]
for n,r in enumerate(sel,1):
 s=int(r['scan']);i=int(r['shaft']);m=byid[i]
 ww=[q for q in ms if q['word']==m['word']];check(ww)
 assert ww[1]['code']=='G3'
 x,y,z,t=m['box'];k=f'{n:02d}'
 f=d/'sample'/(k+'.png');box=crop(s,f,(x+z)//2-165,(y+t)//2-125,394,250)
 guides.append([k,s,r['line'],i,*m['box'],*box])
 stats.append([k,s,r['line'],i,r['cups'],r['overhang'],words[m['word']]['before'],words[m['word']]['after']])
 idx.append(f)
 if n%8==0:vip('arrayjoin',' '.join(map(str,idx[-8:])),d/'sample'/('set'+str(n//8)+'.png'),'--across',2,'--shim',6,'--background','255 255 255')
save('sample/sites.tsv','sample scan line shaft x1 y1 x2 y2 crop_x crop_y width height',guides)
save('sample/indexed.tsv','sample scan line shaft cups overhang before after',stats)
for s,(i,j) in sites.items():
 mm=[m for m in ms if i<=m['id']<=j];check(mm)
 assert sorted({n for m in mm for n in [m['id'],*m['aliases']] if i<=n<=j})==list(range(i,j+1))
 x,y,u,w=zip(*(m['box'] for m in mm));refs=list(dict.fromkeys(m['word'] for m in mm))
 box=[min(x),min(y),max(u),max(w)]
 book.append([s,mm[0]['line'],i,j,*box,' '.join(map(str,refs)),' '.join(words[k]['before'] for k in refs),words[refs[-1]]['after'],' '.join(str(m['id']) for m in mm if m['id'] in held or m['tentative'])])
 crop(s,d/'ink'/(str(s)+'.png'),box[0]-220,box[1]-180,box[2]-box[0]+440,box[3]-box[1]+360)
 crop(s,d/'ink'/(str(s)+'-line.png'),box[0]-14,box[1]-13,box[2]-box[0]+28,box[3]-box[1]+26)
save('sites.tsv','scan row first last x1 y1 x2 y2 book_runs before_each after_last unresolved_or_tentative',book)

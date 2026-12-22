"""Reconcile visual observations with the catalogue and make an offline reader."""
from panels import *
from PIL import Image
import re, json, collections, sys
from pathlib import Path
from collections import defaultdict

def read(name,sep=','):
    with open(root/name,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=sep))
def save(name,rows):
    with open(root/name,'w',encoding='utf8',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]));out.writeheader();out.writerows(rows)
def box(s):return list(map(int,s.split(',')))
def valid(n,b):
    l,t,r,d=b
    return 0<=l<r<=int(scans[n]['width']) and 0<=t<d<=int(scans[n]['height'])
def overlap(a,b):return a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
def linked(n,b):
    return ' '.join(k for k,a in panels(n) if overlap(a,b))
def layer(n,k):
    if n<3 or n>=207:return 'binding or library'
    if n==206:return 'mixed or uncertain'
    if n==99 and k=='uncertain':return 'likely duplicate'
    if 127<=n<=134 and k=='label':return 'zodiac labels and possible additions'
    if k=='numeral':return 'numbering candidate'
    if k in ['margin','isolated','other','uncertain']:return 'review separately'
    return 'unassigned'
regions=[];by=defaultdict(list);crops=defaultdict(list)
for path in sorted((root/'readings').glob('*.tsv')):
    for line,txt in enumerate(path.read_text().splitlines(),1):
        if not txt:continue
        row=txt.split('\t')
        if len(row)!=10:raise ValueError((path,line,len(row)))
        no,side,part,k,area,scale,detail,sign,alt,scope=row
        n=int(no);s=scans[n]; rid=f'{path.stem}-{line:03}';a=box(area)
        assert valid(n,a),(rid,n,area)
        pic=''
        if detail!='-':
            b=box(detail)
            assert valid(n,b),(rid,n,detail)
            pic=f'examples/r{rid}.png';crops[n].append((pic,b,0))
        data=dict(id=rid,scan=n,image_id=s['image_id'],file=s['file'],yale_label=s['yale_label'],panel_overlap=linked(n,a),reader_side=side,reader_panel=part,region=k,area=area,scale=scale,example=detail,picture=pic,observation=sign,alternatives=alt,limits=scope,layer=layer(n,k))
        regions.append(data);by[n].append(data)
save('regions.csv',regions)
save('separate.csv',[r for r in regions if r['layer']!='unassigned' or re.search('addition|later|darker ink|overwrite|different hand|different style|different ink|correction|secondary|annotation|insert|distinct hand|different script|different rhythm|between fish|centre word|month',str(r),flags=re.I)])
det=read('detection.csv')
coverage=[];pcoverage=[];gaps=[]
for n,s in scans.items():
    rs=by[n]
    coverage.append(dict(scan=n,**s,panels=' '.join(k for k,a in panels(n)),readers=' '.join(sorted(set(r['id'][:2] for r in rs))),region_records=len(rs),example_boxes=sum(bool(r['picture']) for r in rs),status=('regional survey and selected details' if any(r['picture'] for r in rs) else 'object survey, no clear inscription') if rs else 'pending visual review',stroke_census='open',view_note=notes.get(n,''),detected32=det[n-1]['contrast32'],detected54=det[n-1]['contrast54']))
    for k,a in panels(n):
        hit=[r for r in rs if overlap(a,box(r['area']))]
        examples=[r for r in hit if r['picture'] and overlap(a,box(r['example']))]
        pcoverage.append(dict(scan=n,panel=k,image_id=s['image_id'],box=','.join(map(str,a)),records=' '.join(r['id'] for r in hit),examples=' '.join(r['id'] for r in examples),status='boxes overlap panel' if hit else 'no regional box',limit='check individual scale and occlusion, no exhaustive stroke review'))
        if not examples:print('panel without example',n,k)
        # Exact rectangle complement of all exemplar boxes, compressed vertically.
        boxes=[box(r['example']) for r in rs if r['picture'] and overlap(a,box(r['example']))]
        l,t,rt,bt=a
        ys=sorted({t,bt}|{v for b in boxes for v in b[1::2] if t<v<bt})
        prev={}
        for top,bot in zip(ys,ys[1:]):
            cursor=l;cur={}
            for x1,x2 in sorted((max(l,b[0]),min(rt,b[2])) for b in boxes if b[1]<bot and b[3]>top)+[(rt,rt)]:
                if x1>cursor:
                    tag=(cursor,x1)
                    if tag in prev:
                        rec=prev[tag];rec['bottom']=bot
                    else:
                        rec=dict(scan=n,panel=k,left=cursor,top=top,right=x1,bottom=bot,status='outside cited detail boxes')
                        gaps.append(rec)
                    cur[tag]=rec
                cursor=max(cursor,x2)
            prev=cur
save('coverage.csv',coverage);save('panel_review.csv',pcoverage);save('outside_details.csv',gaps)
# Seek whole page blocks in the original digital editions without parsing or rewriting payloads.
editions={};pindex=[]
for ed in ['ZL3b-n','IT2a-n']:
    p=root.parent/'handoff'/'sources'/f'{ed}.txt'
    raw=p.read_bytes()
    markers=list(re.finditer(rb'^<(f[^>,\r\n]+)>[ \t]+<!',raw,re.M))
    editions[ed]={}
    for idx,m in enumerate(markers):
        a=m.start();b=markers[idx+1].start() if idx+1<len(markers) else len(raw)
        key=m[1].decode();text=raw[a:b].decode('utf8')
        editions[ed][key]=text
        pindex.append(dict(edition=ed,key=key,file=str(p.relative_to(root.parent)),start_byte=a,end_byte_exclusive=b,line=raw[:a].count(b'\n')+1))
def edkeys(n):
    if n<3 or n>=207:return []
    if n==158:return ['fRos']
    return list(dict.fromkeys('f'+('101v' if k.startswith('101v') else k.split('-')[0]) for k,_ in panels(n)))
save('edition_index.csv',pindex)
for ed,doc in editions.items():
    want=set(k for n in scans for k in edkeys(n))
    print(ed,len(doc),'not indexed',want-set(doc),'unmapped',set(doc)-want)
cat=read('forms.tsv','\t'); refs={}
for r in read('shape_examples.csv'):
    n=int(r['scan']);x,y,w,h=[int(r[k]) for k in ('x','y','width','height')]
    cx=x+w//2;cy=y+h//2
    refs[r['shape']+'.'+r['rank']]=(n,[cx-100,cy-85,cx+100,cy+85],0,'examples/b%02d-%s.png'%(int(r['shape']),r['rank']),'shape search with visual review')
for r in read('details.tsv','\t'):
    n=int(r['scan']);x,y,w,h,ang=[int(r[k]) for k in ('x','y','width','height','turn_ccw')]
    pic='examples/'+r['key']+'.png'
    b=[x,y,x+w,y+h];crops[n].append((pic,b,ang))
    prior=r['key'] in 'beside arc1 arc2 noarc detached pale joined upright dispute ledge tail ornament branch'.split()
    refs[r['key']]=(n,b,ang,pic,'earlier study' if prior else 'visual follow-up')
forms=[]
for i,row in enumerate(cat,1):
    row['id']='F%02d'%i
    for key in row['sources'].split():
        n,b,ang,pic,method=refs[key];s=scans[n]
        assert valid(n,b),(key,b)
        forms.append(dict(id=row['id'],family=row['family'],form=row['visible form'],uncertainty=row['reading to keep open'],key=key,scan=n,image_id=s['image_id'],panel=linked(n,b),file=s['file'],box=','.join(map(str,b)),rotation_ccw=ang,picture=pic,selection=method))
save('inventory.csv',forms)
print(len(coverage),len(pcoverage),len(regions),len(cat),len(forms),len(gaps),'pending',[n for n in scans if not by[n]])
if 'check' in sys.argv:sys.exit()
for n,items in crops.items():
    with Image.open(root.parent/scans[n]['file']) as im:
        for pic,b,ang in items:
            out=im.crop(b)
            if ang:out=out.transpose(getattr(Image.Transpose,'ROTATE_'+str(ang)))
            out.save(root/pic,compress_level=2)
payload=dict(scans=coverage,regions=regions,forms=forms,editions=editions,keys=[edkeys(n) for n in scans])
(root/'index.html').write_text((root/'template.html').read_text().replace('DATA_HERE',json.dumps(payload,ensure_ascii=False).replace('<','\\u003c')))

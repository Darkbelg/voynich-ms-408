"""Reaudit edition 16 directly. No new visual readings or alteration to the book."""
from pathlib import Path
import sys, csv, json, statistics, math, hashlib, re
from collections import Counter, defaultdict
from itertools import groupby, pairwise
OUT=Path(__file__).resolve().parent
T=OUT.parent
B=T.parents[2]
ROOT=B.parents[1]
def read(path,delimiter='\t'):
    with path.open() as f:return list(csv.DictReader(f,delimiter=delimiter))
def save(name,lines):
    with (OUT/name).open('w') as f:
        out=csv.DictWriter(f,delimiter='\t',lineterminator='\n',fieldnames=lines[0].keys())
        out.writeheader()
        out.writerows(lines)
def source():
    raw=(B/'readings.js').read_bytes()
    if hashlib.sha256(raw).hexdigest()=='939103ddce9c26e8d4ac1c01b12daf379e07982964edc9e6bc63dc3271a236e2':
        return json.loads(raw.partition(b'=')[2].strip(b';\n'))['pages']
    sys.path.insert(0,str(B))
    sys.dont_write_bytecode=True
    from evidence.carry.previous import pages
    return pages('edition16')
def collect():
    selected={}
    for p in source():
        s=p['scan']
        if s in (128,129,130,132,156,164,165,171,179,181) or s<3 or s>206: continue
        ev=iter(p['evidence'])
        div=iter(p['divisions'])
        found=[]
        for n,k,runs in p['lines']:
            marks=[]
            bad=False
            for _,seg,_,_,_,ms in runs:
                bad |= next(div)=='inside'
                for m in ms:marks.append((m,next(ev)))
            if k!='line' or n in p.get('detachedRows',[]) or bad or n in p.get('layout',{}).get('open',[]) or len(set(r[1] for r in runs))!=1:continue
            u=[]
            for ink,z in groupby(marks,key=lambda x:x[0][0]):
                col,e=zip(*z)
                form='+'.join(m[2] or m[1] for m in col) if all(m[1]!='?' and not m[4] for m in col) else ''
                bounds=[func(m[5][i] for m in col) for i,func in enumerate([min,min,max,max])]
                u.append((ink,form,bounds,e[-1][0]))
            cuts=[i+1 for i,a in enumerate(u[:-1]) if a[3]=='space']
            for a,b in pairwise(cuts):
                t=b-4
                if b-a not in (4,5,6) or not u[a-1][1] or not u[b][1]:continue
                if not re.fullmatch(r'(?:G1 G87 |G87 )?G3[aub]? G296 G64 G75',' '.join(x[1] for x in u[a:b])):continue
                gaps=[u[j][2][0]-u[j-1][2][2] for j in range(a,b+1)]
                if min(gaps)<-25 or max(gaps)>150:continue
                tip=u[t]; pre=u[t-1]; cup=u[t+1]
                width=pre[2][2]-pre[2][0]
                found.append(dict(scan=s,folio=p['label'],row=n,first=u[a][0],tip=tip[0],last=u[b-1][0],book=tip[1],prefix=('bare','ring','tri')[b-a-4],
                                  box=' '.join(map(str,tip[2])),x=tip[2][0],fraction=round(t/len(u),4),third=t*3//len(u),left=u[a-1][1],right=u[b][1],
                                  gapLeft=gaps[0],gapRight=gaps[-1],px=int(min(gaps[0],gaps[-1])>=15 and max(gaps[1:-1])<15),
                                  ring_width=width,room=cup[2][0]-pre[2][2],before=tip[2][0]-pre[2][2],x2=cup[2][0],
                                  body=tip[2][3]-tip[2][1],spot=','.join(str(m[2][0]) for m in u[t:b])))
        assert next(ev,None)==next(div,None)==None
        tri=sum(t['prefix']=='tri' for t in found)
        if len(found)>=20 and min(tri,len(found)-tri)>=3:
            selected.update((t['tip'],t) for t in found)
    return selected
def align():
    z=collect()
    existing={int(t['ink']):t['code'] for t in read(ROOT/'analysis/dictionary/10-review/visual/g3/catalogue.tsv')}
    sourceRows={int(t['order']):t for t in read(ROOT/'analysis/dictionary/10-review/corpus/sources.csv',',')}
    sources=[]
    for scan in sorted(set(t['scan'] for t in z.values())):
        src=sourceRows[scan]
        path=ROOT/src['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==src['sha256']
        sources.append(dict(src,local=path))
    save('sources.tsv',sources)
    raw=defaultdict(list)
    for f in T.glob('set*/[12].tsv'):
        for i,r in enumerate(read(f),2):
            raw[r['area'],f.stem].append((int(r['x']),r['reading'],i))
    idx=read(T/'index.tsv')
    assert set(int(t['tip']) for t in idx)==set(z) and len(idx)==len(z)
    for a in idx:
        x=z[int(a['tip'])]
        assert x['x']==int(a['rectangle'].split()[0])
        assert all(str(x[k])==a[k] for k in ('scan','row','first','last','left','right'))
        x.update(area=a['area'],catalogue=existing.get(x['tip'],''))
        for label in ('1','2'):
            rr=raw[a['area'],label]
            closest=min(range(len(rr)),key=lambda j:abs(rr[j][0]-x['x']))
            x['nearest'+label]=rr[closest][1]
            coords=list(map(int,x['spot'].split(',')))
            i=min(range(len(rr)-3),key=lambda j:sum(abs(u[0]-v) for u,v in zip(rr[j:j+4],coords)))
            b,r,ln=rr[i]
            offset=b-x['x']
            suffix=' '.join(w[1] for w in rr[i+1:i+4])
            x.update({'offset'+label:offset,'line'+label:ln,'reader'+label:r,'after'+label:suffix})
            if abs(offset)>7 or not r.strip('[]').startswith('G3'):
                print(a['area'],x['x'],label,offset,rr)
        x['status']=x['reader1'] if x['reader1']==x['reader2'] and x['reader1'] in ('G3a','G3b') and max(abs(x['offset1']),abs(x['offset2']))<=10 else '-'
        x['exact']=int(x['after1']==x['after2']=='G296 G64 G75')
    save('aligned.tsv',list(z.values()))
    print('outcomes',Counter((t['reader1'],t['reader2']) for t in z.values()))
    print('offsets',Counter(t['offset'+l] for t in z.values() for l in ('1','2')))
    return list(z.values())

def delta(z,a='tri',b='ring',strata=()):
    bins=defaultdict(list)
    for t in z:
        if t['prefix'] in (a,b):bins[tuple(t[k] for k in ('scan',*strata))].append(t)
    observed=0
    expected=den=0
    pmf={0:1}
    scores=[]
    support=0
    def count(f):return sum(f(t) for t in z)
    for subset in bins.values():
        na=sum(t['prefix']==a for t in subset)
        nb=len(subset)-na
        if not na*nb:continue
        support+=na+nb
        ya=sum(t['prefix']==a and t['status']=='G3a' for t in subset)
        yb=sum(t['prefix']==b and t['status']=='G3a' for t in subset)
        y=ya+yb
        observed+=ya
        expected+=na*y/(na+nb)
        den+=na*nb/(na+nb)
        scores.append(ya/na-yb/nb)
        new=Counter()
        for i in range(max(0,y-nb),min(na,y)+1):
            freq=math.comb(na,i)*math.comb(nb,y-i)
            for x,v in pmf.items():new[x+i]+=freq*v
        pmf=new
    counts=[(u,count(lambda t:t['prefix']==u),count(lambda t:t['prefix']==u and t['status']=='G3a')) for u in (a,b)]
    return dict(a=a,b=b,nA=counts[0][1],freeA=counts[0][2],nB=counts[1][1],freeB=counts[1][2],strata=len(scores),support=support,excess=round(observed-expected,4),delta=round((observed-expected)/den,4) if den else '',mean=round(statistics.mean(scores),4) if scores else '',p_ge=round(sum(v for x,v in pmf.items() if x>=observed)/sum(pmf.values()),6))
def evaluate(v):
    pages=sorted(set(t['scan'] for t in v))
    for t in v:
        t['roomBin']=t['room']//10
        t['widthBin']=t['ring_width']//5

    result=[]
    for group,zz in [('all',v),('held',[t for t in v if t['scan']!=142]),('otherLeaves',[t for t in v if t['scan'] not in (141,142)]),*[(str(s),[t for t in v if t['scan']==s]) for s in pages]]:
        base=[t for t in zz if t['status']!='-']
        conds=dict(all=base,new=[t for t in base if not t['catalogue']],strict=[t for t in base if t['px']],rest=[t for t in base if t['exact']],nearest=[t for t in base if t['nearest1']==t['nearest2']==t['status']],new_strict=[t for t in base if t['px'] and not t['catalogue']],new_rest=[t for t in base if t['exact'] and not t['catalogue']],combined=[t for t in base if t['exact'] and not t['catalogue'] and t['px']])
        for name,z in conds.items():
            for a,b in [('tri','ring'),('ring','bare'),('tri','bare')]:
                result.append(dict(group=group,subset=name,match='page',**delta(z,a,b)))
        for k in [('left',),('right',),('left','right'),('third',),('roomBin',),('widthBin',),('row',),('left','third'),('right','third'),('left','right','third'),('roomBin','third')]:
            for key in ('all','new','combined'):
                result.append(dict(group=group,subset=key,match='+'.join(k),**delta(conds[key],strata=k)))
        for label in ('reader1','reader2'):
            z=[dict(t,status=t[label]) for t in zz if t[label] in ('G3a','G3b')]
            result.append(dict(group=group,subset=label,match='page',**delta(z)))
        for label in ('favour','oppose'):
            z=[dict(t,status='G3a' if (t['prefix']=='tri')==(label=='favour') else 'G3b') if t['status']=='-' else t for t in zz]
            result.append(dict(group=group,subset=label,match='page',**delta(z)))
    save('effects.tsv',result)
    counts=[]
    for scan in pages:
        for p in ('bare','ring','tri'):
            rows=[t for t in v if t['scan']==scan and t['prefix']==p]
            c=Counter(t['status'] for t in rows)
            counts.append(dict(page=scan,folio=rows[0]['folio'],prefix=p,free=c['G3a'],returned=c['G3b'],open=c['-'],total=len(rows)))
    save("counts.tsv",counts)
    ext={int(t['tip']):t for t in read(T/'observations.tsv')}
    assert set(ext)==set(t['tip'] for t in v)
    for x in v:
        t=ext[x['tip']]
        for k,j in [('reader1','tip1'),('reader2','tip2'),('px','strict'),('exact','same_tail'),('third','third')]:
            assert str(x[k])==t[j]
        assert int(x['status']!='-')==int(t['clear'])
    print("Individually checked",len(v),"sites")
if __name__=='__main__':evaluate(align())

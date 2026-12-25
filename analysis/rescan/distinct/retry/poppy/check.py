"""Look for the P7 trial name of f44v and its four-position base on other panels."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, subprocess, hashlib, io
here = Path(__file__).resolve().parent
a = here.parents[3]
s = a/'rescan/shared'
d = a/'dictionary/10-review/visual/symbols/current'
inputs = {s/'inventory.cjs',a/'parallel/inventory.cjs',a/'parallel/viewer.js'}
def read(p):
    inputs.add(p.resolve())
    with p.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
def save(file,header,rows):
    with (here/(file+'.tsv')).open('w',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)
def j(xs):return ' '.join(map(str,xs))
def one(m):return m[1]+('.'+m[5] if m[5] else '')
def ink(mm):return j(one(m) for m in mm)
def box(mm):return j(op(int(m[i]) for m in mm) for i,op in enumerate((min,min,max,max),14))
def shape(m):
    return (m[7],m[8]) if m[6]=='form' and m[12]=='0' and m[13]!='?' else None
def forms(mm):return tuple(shape(m) for m in mm)
def detail(mm):return tuple(tuple(m[7:12]) for m in mm)
def bounds(mm):
    i,b=mm[0],mm[-1]
    l=book[i[2]]['before'] if i==marks[i[2]][0] else 'inside'
    r=book[b[2]]['after'] if b==marks[b[2]][-1] else 'inside'
    return l,r
marks=defaultdict(list)
raw=subprocess.check_output(['node',s/'inventory.cjs'],text=True)
for m in csv.reader(io.StringIO(raw),delimiter='\t',quoting=csv.QUOTE_NONE):
    marks[m[2]].append(m)
panels={(r['scan'],r['panel']):r['folio'] for r in read(s/'panels.tsv') if r['section']=='H'}
book={r['word']:r for r in read(d/'words.tsv') if r['register']=='leaf' and int(r['segment'])<900 and marks[r['word']]}
codes={r['code'] for r in read(d/'key.tsv')}
held={r['word'] for r in read(d/'held.tsv')}
loc=defaultdict(list)
for z in read(d/'locations.tsv'):
    if z['word'] in book:loc[z['word']].append(z)
for w,r in book.items():
    mm=marks[w]
    assert len(mm)==len(loc[w]) and ([m[1] for m in mm]==r['ink'].split() or 'set aside' in r['status'])
    if r['status']=='comparable':
        assert w not in held and all(forms(mm)) and all(m[7] in codes for m in mm)
    for m,z in zip(mm,loc[w]):
        assert [m[1],m[4],m[5]]==[z['ink'],z['panels'],z['part']]
        if shape(m):
            assert m[7:12]==[z[k] for k in ['code','slants','variant','return_variant','contact']]
f81=marks['17511701']
f83=marks['17511901']
assert len(f81)==5 and forms(f81)==forms(marks['8800705']) and f81[-1][7]=='G75'
assert len(f83)==4 and f83[0][7]=='G2'
barred=tuple((f83[0],*f81[:2]))*2
triangle=next(m for m in marks['17801711'] if m[1]=='178017038')
assert triangle[7]=='G1'
six=marks['8800704'] + f81[:2]
assert len(six)==6 and forms(six[2:])==forms(f81[:-1])
queries={'name':f81,'base':f81[:-1],'prior':f83,'before':six}
for start,begin in [('plain',f81[:-1]),('barred',list(barred))]:
    for end,m in [('prior',f83[0]),('triangle',triangle)]:
        queries[start+'_'+end]=begin+[m]+f83[1:]
sites=[]
counts=defaultdict(Counter)
stream=[]
last=None
for w,r in book.items():
    for m in marks[w]:
        scan,panel,seg=m[0],m[4],r['segment']
        q=(scan,panel,seg)
        if q!=last or (stream and int(m[14])-int(stream[-1][16])>150):
            stream=[]
        stream=(stream+[m])[-10:]
        last=q
        plant=panels.get((scan,panel))
        areas=['all']
        if plant:areas.append(plant)
        if scan=='178' and 10<=int(seg)<=19:
            areas.append('f101r_10-19')
            if int(seg)<=15:areas.append('f101r_10-15')
        for label,target in queries.items():
            n=len(target)
            if len(stream)<n:continue
            mm=stream[-n:]
            key=forms(mm)
            l,rt=bounds(mm)
            whole=mm[0][2]==m[2] and 'inside' not in (l,rt)
            firm=whole and l in ('start','clear') and rt in ('end','clear')
            good=all(key)
            if good:
                for region in areas:
                    stat=counts[region,label]
                    stat['windows']+=1
                    stat['whole_windows']+=whole
            if any(k and k!=shape(v) for k,v in zip(key,target)):continue
            if good:state='match'
            elif sum(bool(k) for k in key)>=n-1:state='one_open'
            else:
                for region in areas:counts[region,label]['more_open']+=1
                continue
            if good:
                for region in areas:
                    stat=counts[region,label]
                    stat['whole']+=whole
                    stat['whole_firm']+=firm
                    stat['whole_detail']+=whole and detail(mm)==detail(target)
                    stat['beginning']+=l!='inside' and rt=='inside' and mm[0][2]==m[2]
                    stat['ending']+=rt!='inside' and l=='inside' and mm[0][2]==m[2]
                    stat['all_hits']+=1
            else:
                for region in areas:counts[region,label]['one_open']+=1
            sites.append((label,plant or r['folio'],scan,panel,seg,m[3],state,int(whole),int(firm),int(detail(mm)==detail(target)),l,rt,j(dict.fromkeys(z[2] for z in mm)),ink(mm),box(mm),j(int(b[14])-int(v[16]) for v,b in zip(mm,mm[1:])),j(one(z) for z in mm if not shape(z)),j(z['aliases'].replace(' ','+') or '-' for v in mm for z in loc[v[2]] if z['ink']==v[1] and z['part']==v[5])))
prior={r['ink'] for r in read(here/'../../names/windows.tsv') if r['name']=='F081'}
assert prior=={row[13] for row in sites if row[6]=='match' and row[0]=='name'}
keys='windows whole_windows whole whole_firm whole_detail beginning ending all_hits one_open more_open'
primary=['f44v','f90r1','f101r_10-15','f101r_10-19','f6r','f90v2','f25v','f95v1','f2v','f3r']
contexts=primary+[v for v in panels.values() if v not in primary]+['all']
save('sites','query folio scan panel segment line state whole firm same_details left right runs ink box gaps open aliases',sites)
save('counts','context query '+keys,([region,label]+[counts[region,label][k] for k in keys.split()] for region in contexts for label in queries))
save('inputs','path sha256',[(p.relative_to(a.parent),hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(inputs)])
print('panel totals')
for label in queries:
    print(label,[(k,sum(bool(counts[v,label][k]) for v in panels.values())) for k in ['whole','all_hits']],counts['all',label]['all_hits'])
# Exploratory row check, see followup.md
base=forms(f81[:4])
both=defaultdict(dict)
stream=[]
last=None
for w,r in book.items():
    for m in marks[w]:
        scan,panel,seg=m[0],m[4],r['segment']
        q=scan,panel,seg,m[3]
        if q!=last or (stream and int(m[14])-int(stream[-1][16])>150):
            stream=[]
        last=q
        if not shape(m) or not m[3].isdigit() or int(m[3])<=0:
            stream=[]
            continue
        stream=(stream+[m])[-4:]
        if len(stream)<4:continue
        row=both[scan,panel].setdefault(int(m[3]),{})
        key=forms(stream)
        if key[0]!=key[1] and key[:2]==key[2:]:
            row.setdefault(key,[]).append(ink(stream))
nlines=[]
found=[]
for (scan,panel),lines in both.items():
    N=len(lines)
    M=sum(base in record for record in lines.values())
    tr=trbase=trother=0
    for i in sorted(lines):
        if i+1 not in lines or i+2 not in lines:continue
        t=[lines[i+j] for j in range(3)]
        common=set.intersection(*map(set,t))
        tr+=1
        trbase+=base in common
        trother+=bool(common-{base})
        for key in sorted(common):
            found.append([scan,panel,panels.get((scan,panel),''),i,int(key==base)]+[' / '.join(v[key]) for v in t])
    expected=tr*M*(M-1)*(M-2)/(N*(N-1)*(N-2)) if N>=3 else 0
    nlines.append([scan,panel,panels.get((scan,panel),''),N,M,tr,trbase,trother,expected])
save('triples','scan panel plant start base first second third',found)
save('rows','scan panel plant eligible lines_with_base triples triples_base triples_other expected_base_shuffle',nlines)
for name,rows in [('all',nlines),('H',[r for r in nlines if r[2]]),('f101r',[r for r in nlines if r[:2]==['178','2']])]:
    print(name,[sum(r[i] for r in rows) for i in range(3,9)])
gaps=Counter()
for site in sites:
    if site[0]!='base' or site[6]!='match':continue
    ws=site[12].split()
    ids=site[13].split()
    mw={one(m):w for w in ws for m in marks[w]}
    cut=''.join(str(i+1) for i in range(3) if mw[ids[i]]!=mw[ids[i+1]]) or 'none'
    gaps[cut]+=1
print(gaps)
save('divisions','break_after_positions count',sorted(gaps.items()))
for row in (r for r in sites if r[0]=='base' and r[2]=='178' and r[6]=='match'):
    mm=[m for w,r in book.items() if r['scan']=='178' and r['segment']==row[4] for m in marks[w]]
    start=[one(m) for m in mm].index(row[13].split()[0])
    print(row[4],[(one(m),m[7],m[8],m[2]) for m in mm[start-2:start+5]])

"""Find long parallels around genuinely open spans and test hidden assigned ones."""
import csv, json, subprocess
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path

OUT=Path(__file__).resolve().parent
VIS=OUT.parents[2]/'dictionary/10-review/visual/symbols/current'
def read(name):
    with (VIS/(name+'.tsv')).open() as f:
        yield from csv.DictReader(f,delimiter='\t')
def save(name, table):
    with (OUT/(name+'.tsv')).open('w') as f:
        w=csv.DictWriter(f,fieldnames=table[0],delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(table)
key={r['code'] for r in read('key')}
words={r['word'] for r in read('words')}
held={r['ink'] for r in read('held')}
def segment(r):
    return r['scan'],r['panels'],r['segment']
class Line:
    def __init__(self,rows):
        self.rows=list(rows)
        self.scan=self.rows[0]['scan']
        self.ids=[m['ink']+('.'+m['part'] if m['part'] else '') for m in self.rows]
        self.open=[m['status']=='open' for m in self.rows]
        self.centres=[]
        self.code=[]
        for m in self.rows:
            assert m['word'] in words and (not m['code'] or m['code'] in key)
            assert (m['status']=='open')==(m['ink'] in held)
            self.code.append(m['code'] if m['tentative']=='0' else '')
            x,y,X,Y=map(int,m['box'].split())
            self.centres.append((x+X)/2)
    def frame(self,i,j):
        return tuple(self.code[i-3:i]+self.code[j:j+3])
    def room(self,i,j):
        return self.centres[j]-self.centres[i-1]
    def variant(self,i):
        m=self.rows[i]
        return tuple(m[k] for k in ('code','variant','slants','return_variant','contact'))
    def sequence(self,i,j):
        return ' '.join(self.code[i:j]) or 'empty'
lines=[Line(g) for k,g in groupby(read('locations'),segment)]
# Verify the current export against each whole-G13 position and alias in order.
with subprocess.Popen(['node',OUT.parents[2]/'parallel/inventory.cjs','--mode','forms'],
                      text=True,stdout=subprocess.PIPE) as proc:
    for m,r in zip(map(json.loads,proc.stdout),(r for a in lines for r in a.rows),strict=True):
        assert (str(m['id']),str(m['part'] or ''),str(m['word']),m['code'] or '',m['status'],
                m['aliases'])==(r['ink'],r['part'],r['word'],r['code'],r['status'],
                               list(map(int,r['aliases'].split())))
    assert proc.wait()==0
focus=('197011028','61004029','144031014','52005030')
targets=[]
for a in lines:
    for i,op in enumerate(a.open):
        if not op or i<3 or a.open[i-1]:continue
        j=i+1
        while j<len(a.code) and a.open[j]:j+=1
        if j+3<=len(a.code) and all(a.frame(i,j)):
            targets.append((a,i,j))
frames={a.frame(i,j):a.ids[i] for a,i,j in targets if a.ids[i] in focus[:2]}
wanted={a.frame(i,j) for a,i,j in targets}
donors=defaultdict(list)
for a in lines:
    for i in range(3,len(a.code)-2):
        for j in range(i,min(i+7,len(a.code)-2)):
            if not all(a.code[i-3:j+3]):break
            frame=a.frame(i,j)
            if frame in wanted:
                donors[frame].append((a,i,j))
def matches(a,i,j):
    for b,u,v in donors[a.frame(i,j)]:
        if a.scan==b.scan:continue
        l=r=3
        while l<min(i,u) and a.code[i-l-1] and a.code[i-l-1]==b.code[u-l-1]:l+=1
        while j+r<len(a.code) and v+r<len(b.code) and a.code[j+r] and a.code[j+r]==b.code[v+r]:r+=1
        yield l,r,b,u,v
def fit(t,room):
    l,r,b,u,v=t
    return room>0 and room/1.25<=b.room(u,v)<=room*1.25
def predict(mm,extend=True):
    if not mm:return 0,0,'',0,0
    best=max(l+r for l,r,*_ in mm) if extend else 6
    votes=Counter(b.sequence(u,v) for l,r,b,u,v in mm if l+r>=best)
    win,n=votes.most_common(1)[0]
    if sum(c==n for c in votes.values())>1:win='tie'
    return best,len(mm),win,n,sum(votes.values())
def record(a,i,j,mm):
    room=a.room(i,j)
    res=dict(scan=a.scan,folio=a.rows[i]['folio'],segment=a.rows[i]['segment'],
             first=a.ids[i],last=a.ids[j-1],frame=' '.join(a.frame(i,j)),n=j-i,px=room)
    for model,subset in [('fixed',[x for x in mm if x[4]-x[3]==j-i]),('any',mm),
                         ('width',[x for x in mm if fit(x,room)])]:
        best,total,guess,count,den=predict(subset)
        res.update({model+'_flanks':best,model+'_guess':guess,model+'_votes':count,model+'_ties_included':den})
        if model=='width':
            _,n,p,c,_=predict(subset,False)
            res.update(short_guess=p,short_votes=c,short_total=n)
    return res
results=[]
examples=[]
for a,i,j in targets:
    mm=list(matches(a,i,j))
    res=record(a,i,j,mm)
    results.append(res)
    if a.ids[i] in focus:
        for t in mm:
            l,r,b,u,v=t
            if l+r<10:continue
            same=all(a.variant(x)==b.variant(y) for x,y in
                     list(zip(range(i-l,i),range(u-l,u)))+list(zip(range(j,j+r),range(v,v+r))))
            examples.append(dict(target=a.ids[i],flanks=l+r,left=l,right=r,
                                 start=b.ids[u-l],finish=b.ids[v+r-1],after_left=b.ids[u],
                                 guess=b.sequence(u,v),room=b.room(u,v),fits=int(fit(t,res['px'])),
                                 details_equal=int(same)))
save('open',sorted(results,key=lambda r:-r['fixed_flanks']))
save('parallels',sorted(examples,key=lambda r:(r['target'],-r['flanks'])))
masked=[]
for frame in frames:
    for a,i,j in donors[frame]:
        if i==j:continue
        res=record(a,i,j,list(matches(a,i,j)))
        res.update(analogue=frames[frame],actual=a.sequence(i,j))
        masked.append(res)
save('masked',masked)
summary=[]
for target in frames.values():
    for minflanks in (6,10,12,13):
        for w in (0,1,2,3):
            s=[r for r in masked if r['analogue']==target and (not w or r['n']==w)
               and r['width_flanks']>=minflanks]
            row=dict(analogue=target,minflanks=minflanks,hidden=w or '1-6',cases=len(s))
            for model in ('width','short','any','fixed'):
                row[model+'_right']=sum(r[model+'_guess']==r['actual'] for r in s)
                row[model+'_abstained']=sum(r[model+'_guess'] in ('tie','') for r in s)
            summary.append(row)
save('scores',summary)

# Summarise the nonempty assigned windows with room similar to each selected target.
similar=[]
for target,guess in zip(focus,('G296 G296 G75','G75')):
    site=next(r for r in results if r['first']==target)
    px=site['px']
    rows=[r for r in masked if r['analogue']==target and px/1.25<=r['px']<=px*1.25]
    for f in (0,site['width_flanks']):
        sample=[r for r in rows if r['width_flanks']>=f]
        for kind,s in (('all',sample),('predicted',[r for r in sample if r['width_guess']==guess]),
                       ('two cups then one',[r for r in sample if r['actual'].startswith('G296 G296 ') and r['n']==3])):
            for value,count in Counter(r['actual'] for r in s).most_common():
                similar.append(dict(target=target,minflanks=f,subset=kind,total=len(s),actual=value,count=count))
save('similar',similar)

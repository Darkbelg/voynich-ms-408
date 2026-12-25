"""Follow-up to the wheel test. Use exactly its inventory, layouts and strict code."""
from pathlib import Path
import math,sys,contextlib,collections
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d/'monthword'))
with contextlib.redirect_stdout(None):
 import check as m
m.pool=False
m.HERE=d
save=m.save
centres={v[1]:v[5:7] for v in m.panels}
def angle(ms,w):
 x,y=centres[w];x0,y0,x1,y1=map(int,m.detail(ms)[1].split())
 return math.degrees(math.atan2((x0+x1)/2-x,y-(y0+y1)/2))%360
def diff(a):return (a+180)%360-180
def form(ms):return tuple(map(m.code,ms))
captions=m.samples['figures']
bands=m.samples['bands']
def pieces(ms,k):
 t=ms+ms[:k-1]
 for i in range(len(ms)):
    yield t[i:i+k]
pairs=[];alike=[];scores=[]
for w,pos,g in captions:
 a=angle(g,w)
 for w2,pos2,h in captions:
    if w!=w2 or len(h)!=len(g)+1 or form(h[:-1])!=form(g):continue
    alike.append([w,pos,pos2,len(g),m.code(h[-1]),' '.join(form(g)),*m.detail(g),*m.detail(h)])
 for w2,b,ms in bands:
    if w!=w2:continue
    for h in pieces(ms,len(g)):
        if form(g)!=form(h):continue
        one=int(len({v['word'] for v in h})==1 and len(m.runs[h[0]['word']])==len(h))
        n=angle(h,w)
        pairs.append([w,pos,b,len(g),one,round(a,2),round(n,2),round(diff(n-a),2),' '.join(form(g)),*m.detail(g),*m.detail(h)])
pairs.sort(key=lambda t:abs(t[7]))
save('alignment','wheel pos band length complete angle band_angle displacement form ink box runs turns other other_box other_runs other_turns',pairs)
save('one-extra','wheel shorter longer length extra form ink box runs turns other other_box other_runs other_turns',alike)
for group in ('Libra','others','all'):
 for whole in (1,0):
    for k in (1,5):
        row=[r for r in pairs if r[4]>=whole and r[3]>=k and (group=='all' or (r[0]=='72v1')==(group=='Libra'))]
        opportunities=sum(len(g)>=k and (group=='all' or (w=='72v1')==(group=='Libra')) for w,_,g in captions)
        n=len(set((r[0],r[1]) for r in row))
        for lim in (5,10):
            # exact histogram for independent whole-degree turns of each diagram
            def ways(items,delta):return len({(r[0],r[1]) for r in items if abs(diff(r[7]-delta))<=lim})
            obs=ways(row,0)
            hist={0:1}
            for w in centres:
                rr=[r for r in row if r[0]==w]
                if not rr:continue
                h=collections.Counter(ways(rr,delta) for delta in range(360))
                new=collections.Counter()
                for x,y in h.items():
                    for i,j in hist.items():new[x+i]+=y*j
                hist=new
            mu=sum(x*y for x,y in hist.items())/sum(hist.values())
            p=sum(y for x,y in hist.items() if x>=obs)/sum(hist.values())
            uniq=collections.Counter((r[0],r[1]) for r in row)
            scores.append([group,whole,k,lim,opportunities,n,len(row),obs,ways([r for r in row if uniq[r[0],r[1]]==1],0),round(mu,3),round(p,5)])
save('turns','group complete_required minimum tolerance captions matched_captions hits aligned unique_aligned expected fraction_at_least',scores)
changes={121056008:'G63',121061008:'G63',131131003:'G63',121060005:'G54',121060008:'G54'}
out=[]
for case in ('registry','radial','both'):
 def alt(v):return changes.get(v['id'],m.code(v)) if case=='both' or case=='radial' and v['scan']==121 else m.code(v)
 for j,ms in enumerate(m.spokes,51):
    s=tuple(map(alt,ms))
    for kind,sm in m.samples.items():
        for w,p,g in sm:
            if kind=='figures' and len(g)!=len(ms):continue
            for hit in ([g] if kind=='figures' else pieces(g,len(ms))):
                if tuple(map(alt,hit))==s:
                    out.append([case,j,kind,w,p,' '.join(s),*m.detail(hit)])
save('alternative','reading segment type wheel position form ink box runs rotations',out)
# Counts for the specific three endings after the shared Libra beginning.
first=form(m.spokes[9])[:5]
ext=[]
for (scan,segment),ms in m.segments.items():
 for i in range(len(ms)-4):
    if form(ms[i:i+5])!=first: continue
    n=i+5
    while n<len(ms) and ms[n]['word']==ms[n-1]['word']:n+=1
    r=ms[i:n]
    if i and ms[i]['word']==ms[i-1]['word'] or None in form(r):continue
    next_run=[]
    if n<len(ms):
        while n<len(ms) and (not next_run or ms[n]['word']==next_run[0]['word']):
            next_run.append(ms[n]);n+=1
    ext.append([scan,segment,' '.join(form(r[5:])) or '-', ' '.join(x or '?' for x in form(next_run)),*m.detail(r+next_run)])
save('libra-base','scan segment ending next ink box runs rotations',ext)
print(len(pairs),len(alike),len(out),len(ext))

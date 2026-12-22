"""Exploratory comparison within lines, conditioned on writing overhead."""
from challenge import *
def observations(r):
    if len(r.m)<30:return
    for j in range(6,30):
        m=r.m[j];x=m.box[0]
        above=lambda a,b:[p.box[3] for p in r.prev.m if p.box[0]<b and p.box[2]>a]
        left=above(x,x+50);right=above(x+50,x+100)
        has=r.prev.right>=x+100 and left and right
        local=median(p.y for p in r.m[j-3:j]+r.m[j+1:j+4])
        yield Obj(scan=r.n,row=r.i,position=j+1,ink=m.id,code=m.code,x=x,y=m.y,local_y=local,
           restart=int(r.restart),clear=int(clear(r)),zone='under' if has else ('beyond' if x>=r.prev.right else 'edge_or_gap'),
           clearance=local-max(left+right) if has else '')
def match(points):
    eligible=defaultdict(list)
    for p in points:
        if p.zone=='under':eligible[p.scan].append(p)
    for n,subset in sorted(eligible.items()):
        targets=[p for p in subset if p.restart]
        others=[p for p in subset if not p.restart]
        best=sorted((abs(a.clearance-b.clearance),abs(a.x-b.x),a.row,a.position,b.row,b.position,a,b)
                    for a in targets for b in others if abs(a.x-b.x)<=100 and abs(a.clearance-b.clearance)<=15)
        used=set()
        for *_,a,b in best:
            if id(a) in used or id(b) in used:continue
            yield a,b
            used.update([id(a),id(b)])
def main():
    stats=[];allpoints=[];pairings=[]
    for group,scans in [('early',EARLY),('other',OTHER),('late',TEST)]:
        data=sorted_rows(scans)
        points=[p for pg in data.values() for r in eligible(pg) for p in observations(r)]
        allpoints.extend(dict(group=group,**vars(p)) for p in points)
        for label,subset in [('main',points),('unbroken',[p for p in points if p.clear])]:
            pairs=list(match(subset))
            pairings.extend(dict(group=group,subset=label,scan=a.scan,row=a.row,position=a.position,other_row=b.row,
                    other_position=b.position,ink=a.ink,other_ink=b.ink) for a,b in pairs)
            for zone in ['all','beyond','edge_or_gap','under','matched']:
                part=([p for pair in pairs for p in pair] if zone=='matched' else [p for p in subset if zone in ['all',p.zone]])
                for restart in [1,0]:
                    some=[p for p in part if p.restart==restart]
                    hits=[p for p in some if p.code=='G7']
                    def rows(ps):return len({(p.scan,p.row) for p in ps})
                    stats.append(dict(group=group,subset=label,zone=zone,restart=restart,
                       hits=len(hits),positions=len(some),rows_hit=rows(hits),rows=rows(some),
                       leaves_hit=len({FACES[p.scan]['yale_label'][:-1] for p in hits})))
    save(OUT/'overhead.tsv',stats)
    save(OUT/'overhead-positions.tsv',allpoints)
    save(OUT/'overhead-pairs.tsv',pairings)
if __name__=='__main__':main()

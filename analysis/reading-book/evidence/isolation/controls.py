from .passages import packets, DIR
from ..model import table,write
from collections import defaultdict

def select():
    pool=list(table(DIR/'audit/cuts.tsv'))
    targets=[t for t in pool if t['joint']=='1']
    used={(t['scan'],t['row']) for t in targets}
    groups=defaultdict(list)
    plan=[]
    for i,t in enumerate(targets):
        def distance(u):
            return (int(t['scan']!=u['scan']), abs(int(t['sites'])-int(u['sites'])),
                    abs(int(t['cut'])-int(u['cut'])),abs(int(t['scan'])-int(u['scan'])),
                    abs(int(t['row'])-int(u['row'])))
        def band(u):return 0 if int(u['scan'])<=134 else 1 if int(u['scan'])<159 else 2
        controls=[u for u in pool if (u['scan'],u['row']) not in used
                  and band(u)==band(t) and t['g_left']==u['g_left'] and t['g_right']==u['g_right']]
        c=min(controls,key=distance) if controls else None
        if c:used.add((c['scan'],c['row']))
        for kind,u in [('target',t),('control',c)]:
            if not u:continue
            if u['ink'] in ('121056005','129028004'):
                batch='radial' if u['scan']=='121' else 'diagrams'
            else:
                name=('blue','mid','latejoint')[band(u)]
                batch=name+str(sum(len(z) for k,z in groups.items() if k.startswith(name))//6)
                groups[batch].append((int(u['scan']),int(u['row']),int(u['ink'])-int(u['cut'])+1,None))
            plan.append(dict(pair=i,batch=batch,kind=kind,**u))
    write(DIR/'controls.tsv',plan)
    packets({k:sorted(v) for k,v in groups.items()})
if __name__=='__main__':select()

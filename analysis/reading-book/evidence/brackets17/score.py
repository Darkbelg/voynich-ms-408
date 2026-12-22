"""Average over controls first, then over targets and scans."""
from .test import OUT,table,write,RESERVE,mean,median,Counter,defaultdict
def parse(t):
    return {k:int(v) if k in 'scan row star prior_star i length ink start initial px open first last'.split()
        else float(v) if k.endswith(('earlier','later','rise')) else v for k,v in t.items()}
SCORES=['rise','later','earlier','masked_rise','masked_later','masked_earlier']
def compare(a,b):return .5+((a>b)-(a<b))*.5
def main():
    data=list(map(parse,table(OUT/'windows.tsv')))
    runs=[]
    results=[]
    by=defaultdict(list)
    for t in data:by[t['scan'],t['kind']].append(t)
    def add(name,a,other):
        if not other:return
        z=dict(name=name,panel=a['panel'],star=a['star'],scan=a['scan'],row=a['row'],ink=a['ink'],initial=a['initial'],left=a['left'],right=a['right'],px=a['px'],n=len(other))
        for k in SCORES:z[k]=round(mean(compare(a[k],b[k]) for b in other),7)
        z['controls']=' '.join(str(b['ink']) for b in other)
        runs.append(z)
    for a in data:
        if a['kind']=='turn':
            if a['star']:
                ref=[u for u in by[a['scan'],'turn'] if not u['star'] and abs(u['row']-a['row'])>=2]
                add('turn',a,ref)
                add('turn_initial',a,[u for u in ref if a['right']==u['right']])
                add('turn_no_previous',a,[u for u in ref if not (a['prior_star'] or u['prior_star'])])
                add('turn_closed',a,[u for u in ref if not(a['open'] or u['open'])])
            continue
        if a['initial'] not in (3,7):continue
        if a['px']<10 and a['decision']!='space':continue
        ref=[u for u in by[a['scan'],'gap'] if u['row']!=a['row'] and u['star']==a['star']]
        same=[u for u in ref if a['right']==u['right']]
        for cut in (10,15,20):
            if a['px']>=cut:add('at'+str(cut),a,[u for u in same if u['px']<cut])
        if a['decision']=='space':add('book',a,[u for u in same if u['decision']=='none'])
        if a['px']<15:continue
        small=[u for u in same if u['px']<15]
        add('both',a,[u for u in small if u['left']==a['left']])
        add('closed',a,[u for u in small if not (a['open'] or u['open'])])
        add('place',a,[u for u in small if abs(u['i']-a['i'])<=5])
        add('near',a,[u for u in small if u['left']==a['left'] and abs(u['i']-a['i'])<=5 and not (a['open'] or u['open'])])
        add('close',a,[u for u in small if -25<=u['px']<=6])
        add('right_other',a,[u for u in ref if u['initial'] not in (3,7) and u['left']==a['left'] and abs(u['px']-a['px'])<=3 and abs(u['i']-a['i'])<=5])
        add('exact',a,[u for u in small if u['left']==a['left'] and u['forms'].split()[12]==a['forms'].split()[12]])
    write(OUT/'matched.tsv',runs)
    for panel in ['fitted','reserve','all']:
        for name in sorted({z['name'] for z in runs}):
            for status in ('all','0','1'):
                for lead in ('all','3','7'):
                    if name.startswith('turn') and (status!='all' or lead!='all'): continue
                    d=[z for z in runs if z['name']==name and panel in ('all',z['panel']) and status in ('all',str(z['star'])) and lead in ('all',str(z['initial']))]
                    if not d:continue
                    y=defaultdict(list)
                    for z in d:y[z['scan']].append(z)
                    row=dict(panel=panel,case=name,star=status,lead=lead,scans=len(y),n=len(d),pairs=sum(t['n'] for t in d))
                    for k in SCORES:
                        scores=[mean(t[k] for t in g) for g in y.values()]
                        row[k]=round(mean(scores),5)
                        if k=='rise':
                            row['up']=sum(v>.5 for v in scores)
                            row['down']=sum(v<.5 for v in scores)
                    results.append(row)
    write(OUT/'summary.tsv',results)
if __name__=='__main__':main()

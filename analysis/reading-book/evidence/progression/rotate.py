"""Identify the starting line of an entry from internal substitutions alone."""
from .test import *

def compare(by):
    for (s,start,stem),xs in by.items():
        byrow=defaultdict(list)
        for t in xs:byrow[t['row']].append(t['loop'])
        for n in sorted(byrow):
            rest=[mean(v) for i,v in byrow.items() if i!=n]
            if rest:
                yield (s,start,n),mean(byrow[n])-mean(rest)

def roll(rows,mode):
    by=defaultdict(list)
    for t in rows:
        key=t['stem']
        if mode=='flanks':key=(key,t['following'],t['prior'])
        if mode=='local':key=t['previous']
        if mode=='echo':key=(key,t['cue'])
        if mode=='position':key=(key,t['third'])
        by[t['scan'],t['start'],key].append(t)
    totals=defaultdict(lambda:defaultdict(list))
    for (s,start,n),diff in compare(by):
        totals[s,start][n].append(diff)
    for (s,start),g in totals.items():
        if start not in g:continue
        obs=mean(g[start])
        others=[mean(v) for k,v in g.items() if k!=start]
        score=mean((obs>v)-(obs<v) for v in others)
        peak=max([obs]+others)
        yield dict(scan=s,start=start,test=mode,sample='reserve' if s in RESERVE else 'dev',n=len(g),first=obs,
            hit=int(obs==peak)/(1+others.count(peak)),chance=1/len(g),score=score,variable=int(any(abs(z)>1e-12 for v in g.values() for z in v)))
def main():
    rs=list(extract(edition()))
    primary=list(table(OUT/'neighbours.tsv'))
    for t in primary:
        for k in ('scan','start','row','loop'):t[k]=int(t[k])
    scores=[]
    choices=[]
    for w in [15,10,20]:
        allrows=[t for r,meta in rs for t in spots(r,meta,w) if t['triple'] and t['stem'] and t['location']!='single']
        for mode in ['full','centre']+(['same','local','flanks','echo','position'] if w==15 else []):
            z=list(roll([t for t in allrows if mode=='full' or t['trim']>=7] if mode in ('full','centre') else primary,mode))
            choices.extend(dict(width=w,**t) for t in z)
            for sample in ['all','reserve','dev','not149','star']:
                stars={(r.s,a['start']) for r,a in rs if a['left']=='star'}
                g=[t for t in z if t['sample']==sample or sample=='all' or (sample=='not149' and t['scan']!=149) or (sample=='star' and (t['scan'],t['start']) in stars)]
                scores.append(dict(stats(w,mode,0,sample,'rotation',g),hits=round(sum(t['hit'] for t in g),2),
                    expected=round(sum(t['chance'] for t in g),2),varied=sum(t['variable'] for t in g)))
    write(OUT/'choices.tsv',choices)
    write(OUT/'rotation.tsv',scores)
if __name__=='__main__':main()


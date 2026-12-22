"""Sensitivity of the poor transfer with matched initials after full lines."""
from .second import *
def main():
    source=list(table(OUT/'opening.tsv'))
    result=[]
    for mode in ('book','px'):
        for part in (1,2):
            pool=[dict(scan=int(t['scan']),row=int(t['row']),start=int(t['start']),blank=float(t['blank']),initial=t['initial'],
                     mark=int(t['mark']),blocked=int(t['blocked']),group=tuple(t['group'].split())) for t in source if t['mode']==mode and t['source']=='retained' and int(t['part'])==part and not int(t['blocked'])]
            for choice in ['all','full','short','sameFirst','sameFull','nearMargin']:
                data=[]
                for l in sorted(set(leaf(t['scan']) for t in pool)):
                    ref=[t for t in pool if leaf(t['scan'])!=l and t['scan'] not in TEST]
                    for a in pool:
                        if leaf(a['scan'])!=l:continue
                        c,d=Counter(),Counter()
                        for t in ref:
                            if choice in ('sameFirst','sameFull') and a['initial']!=t['initial']:continue
                            if choice in ('full','sameFull') and t['blank']>=.15:continue
                            if choice=='short' and t['blank']<.15:continue
                            if choice=='nearMargin' and abs(t['blank']-a['blank'])>.05:continue
                            p=d if t['mark'] else c
                            p.update(features(t['group']))
                            p['n']+=1
                        vals=[]
                        for v in features(a['group']):
                            prior=(c[v]+d[v]+.5)/(c['n']+d['n']+1)
                            def prob(k):return (k[v]+30*prior)/(k['n']+30)
                            vals.append(log2(prob(d)/prob(c)))
                        data.append(a|dict(score=mean(vals)))
                pairs=compare(data,1)
                result.append(dict(mode=mode,part=part,train=choice,**summarise(pairs)))
    write(OUT/'transfer.tsv',result)
if __name__=='__main__':main()

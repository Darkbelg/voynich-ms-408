"""Sensitivity to confidence and room. Input is the saved held-out predictions."""
from collections import defaultdict
from statistics import mean
from math import log2
from .data import OUT, table, write, leaf
from ..twosides19.test import ci

def delta(x,a):
    return log2((1-a)+a*2**float(x['extra']))

def summarize(rule,role,a,d):
    v={s:mean(t) for s,t in d.items() if t}
    lo,hi=ci(v)
    return dict(rule=rule,role=role,weight=a,pages=len(v),leaves=len({leaf(s) for s in v}),
            n=sum(map(len,d.values())),bits=mean(v.values()),low=lo,high=hi)

def main():
    report=[]
    for rule in ('book','px'):
        data=list(table(OUT/(rule+'-turns.tsv')))+list(table(OUT/(rule+'-inside.tsv')))
        for a in (0.1,0.5,1.0):
            byrole=defaultdict(lambda:defaultdict(list))
            for x in data:
                byrole[x['role']][int(x['scan'])].append(x)
            for role in ('inside','ordinary','star'):
                report.append(summarize(rule,role,a,{s:[delta(x,a) for x in z] for s,z in byrole[role].items()}))
            for distance in (None,100):
                matched=defaultdict(list)
                for s,z in byrole['star'].items():
                    for x in z:
                        ordinary=[delta(y,a) for y in byrole['ordinary'][s] if distance is None or
                            (abs(int(x['row'])-int(y['row']))>1 and abs(int(x['room'])-int(y['room']))<=distance)]
                        if ordinary:matched[s].append(mean(ordinary)-delta(x,a))
                report.append(summarize(rule,'difference' if distance is None else 'within100',a,matched))
    write(OUT/'calibrate.tsv',report)
if __name__=='__main__':main()

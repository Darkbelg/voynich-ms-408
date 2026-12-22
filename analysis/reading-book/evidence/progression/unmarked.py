"""Sensitivity to allowing every nonstar turn as a control, including other endings."""
from .prepare import OUT,table,write
from collections import defaultdict
from statistics import mean
from fractions import Fraction

def main():
    blocks=defaultdict(list)
    for t in table(OUT/'local-lines.tsv'):
        for k in ('row','sites','previous'):t[k]=int(t[k])
        if t['score']:
            t['score']=Fraction(t['score'])
            blocks[t['scan']].append(t)
    pairs=[]
    for scan,g in blocks.items():
        for a in g:
            if a['kind']!='star':continue
            for b in g:
                if b['kind']=='star' or abs(a['row']-b['row'])<2 or abs(a['sites']-b['sites'])>5:continue
                pairs.append(dict(scan=scan,star=a['row'],comparison=b['row'],control=b['kind'],
                    current=a['sites']-b['sites'],prior=b['previous']-a['previous'],loop=a['score']-b['score']))
    write(OUT/'sensitivity.tsv',pairs)
    for match in ('both','exact','current'):
        for control in ('all','wrap','other'):
            groups=defaultdict(list)
            for t in pairs:
                if control!='all' and t['control']!=control:continue
                if match=='both' and abs(t['prior'])>5 or match=='exact' and t['current']:continue
                groups[t['scan'],t['star']].append(t)
            if groups:
                print(match,control,len(groups),sum(map(len,groups.values())),
                      *[round(mean(mean(1 if t[k]>0 else 0 if t[k]<0 else .5 for t in g) for g in groups.values()),4)
                        for k in ('loop','current','prior')])
if __name__=='__main__':main()

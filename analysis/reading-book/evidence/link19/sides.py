"""Exploratory comparison within the scan and the same following form."""
from .base import *
def main():
    data=list(table(OUT/'curl.tsv'))
    result=[]
    for post in ('G2','G57'):
        for split in (10,15,20):
            for subset in ('all','reserve','development'):
                selection=[t for t in data if t['post']==post and (subset=='all' or (panel(int(t['scan']))==0)==(subset=='reserve'))]
                details=defaultdict(list)
                for t in selection:
                    sides=(int(t['dl'])>=split)*2+(int(t['dr'])>=split)
                    details[t['scan'],t['pre']=='G75'].append(sides)
                def score(z):
                    return (z.count(2)-z.count(1))/len(z)
                pairs=[score(z)-score(details[s,False]) for (s,pocket),z in details.items() if pocket and (s,False) in details]
                for prev in (True,False):
                    c=Counter(x for (s,b),xs in details.items() if b==prev for x in xs)
                    result.append(dict(following=post,threshold=split,sample=subset,previous='G75' if prev else 'other',n=sum(c.values()),left=c[2],right=c[1],both=c[3],neither=c[0],scans=len(pairs),positive=sum(x>0 for x in pairs),negative=sum(x<0 for x in pairs),tied=pairs.count(0),mean=mean(pairs)))
    write(OUT/'sides.tsv',result)
if __name__=='__main__': main()

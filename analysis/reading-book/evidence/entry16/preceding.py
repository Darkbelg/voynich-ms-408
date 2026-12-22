"""Exploration prompted by the four initial cups before the repeated f79v tail."""
from test import *

def main():
    pool=[]
    for a in table(OUT/'longer.tsv'):
        if not a['previous'] or a['matching']=='1':continue
        prev=a['previous'].split()[-1]
        if prev=='?' or not -25<=int(a['before'])<=150 or not -25<=int(a['inside'])<=150:continue
        pool.append(dict(a,cup=int(prev=='G296'),prev=prev))
    controls=[]
    for a in pool:
        if not a['cup']:continue
        others=[b for b in pool if not b['cup'] and a['scan']==b['scan'] and a['row']!=b['row'] and abs(int(a['before'])-int(b['before']))<=5]
        for b in others:
            controls.append(dict(scan=a['scan'],folio=a['folio'],row=a['row'],other_row=b['row'],ink=a['ink'],other_ink=b['ink'],alternative=b['prev'],
                left=int(a['before']),control=int(b['before']),after=int(a['inside']),other=int(b['inside']),weight=1/len(others)))
    write(OUT/'preceding.tsv',controls)
    print(Counter((a['cup'],int(a['inside'])>=15) for a in pool))
    for sample in ['all','early','late']:
        z=[t for t in controls if sample=='all' or (sample=='late')==(int(t['scan'])>=135)]
        if z:
            print(sample,len(z),len(set(t['ink'] for t in z)),len(set(t['scan'] for t in z)))
            for w in [10,15,20]:
                print(w,sum(t['weight']*(t['after']>=w) for t in z),sum(t['weight']*(t['other']>=w) for t in z))
            print('ranks',sum(t['weight']*((t['after']>=t['other'])+(t['after']>t['other']))*.5 for t in z))
    chosen=set()
    independent=[]
    for t in sorted(controls,key=lambda a:abs(a['left']-a['control'])):
        if (t['scan'],t['row']) in chosen or (t['scan'],t['other_row']) in chosen:continue
        chosen.update([(t['scan'],t['row']),(t['scan'],t['other_row'])])
        independent.append(t)
    print('independent',len(independent),Counter((t['after']>=15,t['other']>=15) for t in independent))
if __name__=='__main__':main()

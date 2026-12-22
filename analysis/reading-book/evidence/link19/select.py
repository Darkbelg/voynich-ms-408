from .predict import *
from random import Random
def main():
    lookup={(t['scan'],t['row']):t for t in table(HERE/'fresh18/rows.tsv')}
    taken={(t['scan'],t['row']) for f in ('restart18','doublerow18') for t in table(HERE/f/'areas.tsv')}
    taken.update((t['scan'],t['row']) for t in table(OUT/'areas.tsv') if not t['area'].startswith(('fir','bay','oak','sun','iris','cove','lake')))
    eligible=[]
    with gzip.open(OUT/'divisions.tsv.gz','rt') as f:
        for t in csv.DictReader(f,delimiter='\t'):
            k=t['scan'],t['row']
            a=lookup[k]
            if t['band']!='0' or k in taken or any(int(a[x]) for x in ('narrative','packet','review','direct','crop','buffer')):continue
            if t['book'] not in ('L','R') or t['widest']=='=':continue
            tag='agree' if t['long']==t['short']==t['widest'] else 'both' if t['short']==t['long'] else 'short' if t['short']==t['widest'] else 'long'
            eligible.append(dict(t,tag=tag,mask=a['mask']))
    print(Counter(t['tag'] for t in eligible))
    rng=Random(195)
    rng.shuffle(eligible)
    picks=[]
    for tag in ['both','long','short','agree']:
        found=0
        for t in eligible:
            k=t['scan'],t['row']
            if t['tag']!=tag or k in taken:continue
            found+=1
            taken.add(k)
            picks.append(t)
            if found==8:break
    print(Counter(t['tag'] for t in picks))
    write(OUT/'selected.tsv',picks)
if __name__=='__main__':main()


"""Section comparison. Keep the four-part ending open to alternative groupings."""
from elsewhere import *
areas=dict(sky=range(121,127),zodiac=range(127,135),**sets)
def main():
    out=[];near=[]
    for area,pages in areas.items():
        groups=[r for n in pages for r in inv[n] if ok(r,False)]
        counts=co.Counter(r['signs'] for r in groups)
        tails=co.Counter(r['signs'][-4:] for r in groups if len(r['signs'])>=4 and r['signs'].endswith('★✚'))
        print(area,tails.most_common(7))
        for key in ['✚■●▲★✚','▲■●▲★✚','■●▲★✚','●▲★✚','▲★✚','★✚','■●▲','✚■','▲■']:
            cols=co.Counter()
            for n in pages:
                for r,b in zip(inv[n],inv[n][1:]):
                    if not ok(r,False) or not ok(b,False) or r['segment']!=b['segment']:continue
                    if int(r['run'])+1!=int(b['run']):continue
                    for p in range(1,len(key)):
                        if r['signs'].endswith(key[:p]) and b['signs'].startswith(key[p:]):
                            cols[r['after']]+=1
                            near.append(dict(area=area,key=key,run1=r['run'],run2=b['run'],first=r['signs'],second=b['signs'],gap=r['after']))
            out.append(dict(area=area,groups=len(groups),key=key,whole=counts[key],contains=sum(n for k,n in counts.items() if key in k),end=sum(n for k,n in counts.items() if k.endswith(key)),split_possible=cols['possible'],split_other=sum(cols.values())-cols['possible']))
        print('bath style check',[v for v in out if v['area']==area and v['key']=='●▲★✚'])
    save('endings.tsv',out);save('spanning.tsv',near)
if __name__=='__main__':main()

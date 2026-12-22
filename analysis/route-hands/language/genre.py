"""Cross-register challenge. Does the voyage account predict other passages in this book?"""
import csv
from collections import Counter
import measure as m

A=('112a','118a','120a')
B=('125b','135b','192b')
D,T=m.M[:4],m.M[4:]
data=m.michael(pages=m.M+A+B)
service=m.sample('service',data,D,T)
later=m.sample('other',data,A,B)
for name,pages in [('A',A),('B',B),('pooled',A+B)]:
    m.compare('fixed_'+name,service,m.sample('other',data,D,pages),True)
m.compare('reselect',service,later)
for book in m.books:
    v=m.yale(book)
    m.compare(book+'_other',m.sample(book,v,m.V[:2],m.V[2:]),later)
for name,pages in [('service',T),('other_A',A),('other_B',B),('all_other',A+B)]:
    words=m.selected(data,pages)
    total,first,last=m.positions(words)
    for edge,counts in [('first',first),('last',last)]:
        for i,(unit,count) in enumerate(counts.most_common(),1):
            if i==1 or (total[unit]>=20 and count/total[unit]>=.8):
                m.add('leaders',source=name,groups=len(words),edge=edge,unit=unit,rank=i,at_edge=count,
                      total=total[unit],share=round(count/total[unit],5))
    for mode in ('','keep','lose'):
        groups=list(m.stream(data,pages,pair=mode))
        pairs=m.collisions(groups)
        possible=len(groups)*(len(groups)-1)//2
        m.add('repeats',source=name,mode=mode or 'single',groups=len(groups),types=len(set(groups)),
              equal_pairs=pairs,possible=possible,per_10000=round(10000*pairs/possible,3),
              commonest=' '.join(''.join(k)+'='+str(v) if not mode else '+'.join(k)+'='+str(v)
                                 for k,v in Counter(groups).most_common(3)))
for name,rows in m.rows.items():
    with (m.here/('genre-'+name+'.csv')).open('w',newline='',encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)

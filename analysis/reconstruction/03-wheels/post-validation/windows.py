from sources import *
# Selected on the four context views before comparing accounts.
windows={
109:[(225,325,1370,805),(255,703,1255,1100),(1400,800,2080,1350),(2010,144,2300,335)],
110:[(830,348,1770,830),(1880,385,2640,850),(797,2390,1730,2930),(1680,2360,2660,2960),(412,804,1230,1900)],
111:[(303,285,1260,893),(1090,466,2020,1150),(285,1020,1565,1470),(303,1710,1520,2130),(2210,154,2440,310)],
112:[(780,349,1700,965),(1450,328,2425,940),(771,1990,1900,2550),(601,2450,2020,3020),(2455,3300,2860,3580)]}
rows=[]
for r in read('sources.csv'):
    s=int(r['order'])
    with Image.open(r['local']) as im:
        for i,b in enumerate(windows[s]):
            f=f'lead/{s}{chr(97+i)}.png'
            im.crop(b).save(f)
            rows.append([s,*b,f])
write('windows.csv','scan x0 y0 x1 y1 crop',rows)

"""Location index only. An intersecting reader window is a lead, never a vote."""
from prepare import *
from collections import Counter
import re
sites=[]
def add(key,s,box,scope):
    sites.append((key,s,box,scope))
for i,(s,*bounds) in enumerate(windows,1):
    add(f'view{i}',s,bounds,'survey')
for i,line in enumerate([l for l in open('roles/02.md') if l.startswith('| [')]):
    add('ABCDEFG'[i],windows[i][0],list(map(int,re.findall(r'\d+',line.split('|')[2]))),'cut')
for line in open('roles/07.md'):
    if line.startswith('|S0') or line.startswith('|S10'):
        add(line.split('|')[1],135,list(map(int,re.findall(r'\d+',line.split('|')[3]))),'spacing')
keep={(s,j) for line in open('shortlist.txt') for s,*ids in [line.split()] for j in ids}
scores={(r['scan'],r['id']):r for r in read('decisions.tsv','\t')}
assert scores.keys()<=keep
with open('screen.csv','w') as f:
    w=csv.writer(f);w.writerow(['key','scan','group','panel','x','y','decision'])
    for r in read('fresh.csv'):
        k=(r['scan'],r['id']);s=int(k[0]);x,y=int(r['x']),int(r['y'])
        key='W'+'-'.join(k)
        label='card rejected'
        if k in keep:
            label='off row crown or non-wedge'
            if k in scores:
                label='see decisions'
                add(key,s,[x-80,y-70,x+150,y+55],'wedge')
        w.writerow([key,s,dev[s],nav[s]['panel'],x,y,label])
with open('locations.tsv','w') as f,open('reader-links.tsv','w') as g:
    w=csv.writer(f,delimiter='\t'); w.writerow('key scope scan group panel file x0 y0 x1 y1 nearby_rows'.split())
    q=csv.writer(g,delimiter='\t');q.writerow(['key','source','line_in_file','side_if_filled',*tables[0][0].keys()])
    for key,s,(a,b,c,d),scope in sites:
        refs=[]
        for i,(p,t) in enumerate(zip(paths,tables),1):
            for j,r in enumerate(t,2):
                if int(r['scan'])!=s:continue
                x,y,X,Y=[int(r[z]) for z in ('x0','y0','x1','y1')]
                if X<=a or Y<=b or x>=c or y>=d:continue
                refs.append(j)
                side='preceding' if i in (1,4,6) or i==5 and r['reader'] in ['r04','r08'] else 'following'
                q.writerow([key,p.parent/'spans.tsv',j,side if r['gap_px'] else '',*r.values()])
        w.writerow([key,scope,s,dev[s],nav[s]['panel'],root/index[s]['file'],a,b,c,d,','.join(map(str,refs))])
for s in ('5','63','107','137','167','185'):
    data=[r for k,r in scores.items() if k[0]==s]
    print(s,len(data),Counter(r['left']+r['right'] for r in data),Counter(r['pair'] for r in data))

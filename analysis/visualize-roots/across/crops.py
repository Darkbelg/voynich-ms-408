"""Reproducible photographic details. Coordinates are always from Yale's original image."""
from prepare import *
import subprocess,concurrent.futures,tempfile
src={int(r['order']):r for r in read('../../grounding/sources.tsv')}
details={(r['small'],r['large'],r['part']):r for r in read('../top-five.tsv')}
def coords(s):return list(map(int,s.split(',')))
Path('details').mkdir(exist_ok=True)
outputs=[]
def plan(name,n,b,pad,w,h):
    r=src[int(n)]
    x,y,a,c=b
    b=[max(x-pad,0),max(y-pad,0),min(a+pad,int(r['width'])),min(c+pad,int(r['height']))]
    outputs.append(dict(file='details/'+name+'.jpg',scan=n,left=b[0],top=b[1],right=b[2],bottom=b[3],w=w,h=h,source='../'+r['file'],url=r['yale_original_url']))
def make(row):
    x,y,a,b=[row[k] for k in ('left','top','right','bottom')]
    with tempfile.TemporaryDirectory() as d:
        path=d+'/clip.v'
        subprocess.run(['vips','crop',row['source'],path,str(x),str(y),str(a-x),str(b-y)],check=True)
        subprocess.run(['vips','thumbnail',path,row['file']+'[Q=97,subsample-mode=off]',str(row['w']),'--height',str(row['h']),'--size','down'],check=True)
for r in read('examples.tsv'):
    plan('ink-'+r['run'],r['scan'],coords(r['box']),10,720,240)
for r in selected:
    i,h,t=r['drawing'],r['plant'],r['part']
    d=details[i,h,t]
    # Include the branch or collar above the focus where it also tests the match.
    b=coords(d['large_px'])
    b={'203':[1210,1770,2800,3710],'240':[535,1500,2450,3540],'206':[500,2350,2520,3760]}.get(i,b)
    plan('large-'+i,r['target'],b,60,1060,880)
    a=v['entries'][i]['box']
    plan('small-'+i,r['scan'],a,35,1024,880)
plan('band',182,[200,190,1570,1610],0,1230,1250)
plan('lower',182,[725,1720,2290,2640],0,1300,900)
plan('stems',180,[5100,2370,7160,3400],0,1330,720)
plan('f93r',167,[865,150,1925,670],0,1060,520)
plan('f18v',36,[1290,854,2610,1240],0,1320,386)
save('crops.tsv',outputs)
with concurrent.futures.ThreadPoolExecutor(5) as pool:list(pool.map(make,outputs))

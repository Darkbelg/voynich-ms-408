from PIL import Image,ImageDraw
from pathlib import Path
import math,csv,json
D=Path(__file__).resolve().parent
A=D/'../../08-concordance'
pages=json.loads((A/'atlas.js').read_text()[12:-2])
cases=list(csv.DictReader(open(D/'pairs.csv')))
primary=[r for r in cases if int(r['scan']) not in [41,85,146,147]]
with open(D/'pairs-summary.tsv','w') as f:
    out=csv.writer(f,delimiter='\t')
    out.writerow(['set','comparison','wins','losses','ties','pages_above','pages_below','pages_tied','p_one_sided'])
    for name,rows in [('primary',primary),('all',cases)]:
        print(name,len(rows))
        for key in ['both','from_left','from_right','width']:
            by={}
            def sign(x):return int(x>0)-int(x<0)
            for r in rows:by[r['scan']]=by.get(r['scan'],0)+sign(float(r[key]))
            s=[sign(float(r[key])) for r in rows]
            t=[sign(v) for v in by.values()]
            n=len(t)-t.count(0)
            p=sum(math.comb(n,i) for i in range(t.count(1),n+1))/2**n
            data=[name,key,*[v.count(i)for v in [s,t]for i in [1,-1,0]],round(p,5)]
            print(data);out.writerow(data)
            if key=='both':print(by)
selected=[]
for cond in [1,-1]:
    hits=[r for r in primary if float(r['both'])*cond>0]
    selected.extend([hits[0],max(hits,key=lambda r:abs(float(r['both'])))])
panel=Image.new('RGB',(1400,4*310),'#f8f6ef')
draw=ImageDraw.Draw(panel)
for i,r in enumerate(selected):
    n=int(r['scan'])
    rows={x['id']:x for x in json.loads((A/f'mapping/pages/{n}.js').read_text().split('=',1)[1][:-2])}
    with Image.open(A/pages[n-1]['file']) as im:
        for j,s in enumerate(['','2']):
            left,b,right=[rows[r[k+s]]['b'] for k in ('left','masked','right')]
            x,y,a,d=b
            u,v=(left[0]+right[2])//2-344,(y+d)//2-134
            xx,yy=j*700+5,i*310+28
            panel.paste(im.crop((u,v,u+688,v+268)),(xx,yy))
            draw.rectangle((xx+x-u,yy+y-v,xx+a-u,yy+d-v),outline='#a32b18',width=2)
            line=f"{n}   {r['masked'+s]}   {b}    "+('correct' if float(r['both'])>0 else 'swapped')
            draw.text((xx,yy-18),line,fill='#124531')
            print(line)
panel.save(D/'pairs.png')

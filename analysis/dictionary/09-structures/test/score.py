from pathlib import Path
import math,csv
from PIL import Image,ImageDraw
D=Path(__file__).resolve().parent
judges=[{int(r['id']):r['score'] for r in csv.DictReader(open(D/f'j{j}.tsv'),delimiter='\t')} for j in (1,2)]
key=list(csv.DictReader(open(D/'key.csv')))
assert all(set(j)==set(range(1,121)) and set(j.values())<=set('YNU') for j in judges)
rows={}
for r in key:
    a,b=[j[int(r['id'])] for j in judges]
    rows[int(r['scan']),r['window'],int(r['row'])]=(a if a==b else 'U',a,b,int(r['x']),int(r['y']))
scans=sorted({n for n,_,_ in rows})
primary=[n for n in scans if n not in (41,85,146,147)]
def signs(t):
    m=sum(x!=0 for x in t)
    wins=sum(x>0 for x in t)
    return [wins,m-wins,len(t)-m,round(sum(math.comb(m,i) for i in range(wins,m+1))/2**m,6)]
def get(n,k,j):return ''.join(rows[n,k,line][j] for line in (1,2,3))
with open(D/'positions.csv','w') as f:
    out=csv.writer(f)
    out.writerow(['scan','primary','edge','inside','edge1','edge2','inside1','inside2'])
    for n in scans:
        a=[n,n in primary,*[get(n,k,j)for j in [0] for k in ('edge','inside')],*[get(n,k,j) for k in ('edge','inside') for j in (1,2)]]
        out.writerow(a)
        print(*a)
with open(D/'scores.csv','w') as f:
    out=csv.writer(f)
    out.writerow('set scorer window n first_yes row2_yes row3_yes right items majority wins losses ties p'.split())
    for name,pool in [('primary',primary),('all',scans)]:
        for j in range(3):
            for k in ('edge','inside'):
                seq=[get(n,k,j) for n in pool if 'U' not in get(n,k,j)]
                x,y,z=[s.count('Y') for s in zip(*seq)]
                m=len(seq)
                a=[name,j,k,m,x,y,z,x+2*m-y-z,3*m,max(x+y+z,3*m-x-y-z),*signs([2*(q[0]=='Y')-q[1:].count('Y') for q in seq])]
                out.writerow(a)
                print(*a)
            print(name,j,'first vs inside first',signs([(get(n,'edge',j)[0]=='Y')-(get(n,'inside',j)[0]=='Y') for n in pool if 'U' not in [get(n,k,j)[0] for k in ('edge','inside')]]))
print('same raw',sum(v[1]==v[2] for v in rows.values()))
sc=list(csv.DictReader(open(D/'../../../../index.csv')))
for start in (0,10):
    page=Image.new('RGB',(1300,5*365),'#f8f6ee')
    draw=ImageDraw.Draw(page)
    for i,n in enumerate(scans[start:start+10]):
        with Image.open(D/'../../../..'/sc[n-1]['file']) as im:
            xx,yy=i%2*650,i//2*365
            u=min(rows[n,'edge',k][3] for k in (1,2,3))-46
            v=rows[n,'edge',1][4]-130
            page.paste(im.crop((u,v,u+643,v+338)),(xx,yy+22))
            draw.text((xx+6,yy+2),f"{n}     x{u} y{v}     {get(n,'edge',0)}    {get(n,'inside',0)}",fill='black')
            for k in ('edge','inside'):
                for line in (1,2,3):
                    a,_,_,x,y=rows[n,k,line]
                    for dx in [0,105]:
                        x0=xx+x-u+dx
                        draw.line((x0,yy+y-v+36,x0,yy+y-v+45),fill='#b53519',width=3)
    page.save(D/f'positions{start//10+1}.jpg',quality=93)

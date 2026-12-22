from census import *
import re
layout=[(1,1455,1420,(27,31),(10,19)), (2,3230,1390,(68,72),(47,57)),(3,5135,1410,(125,133),(96,110),(80,84)),(4,7000,1450,(218,224),(192,204),(158,170))]
heads=[[(int(x),int(y)) for x,y in re.findall(r'\((\d{4,5}|\d{3}),(\d+)\)',l)] for l in (here/'figures-b.md').read_text().splitlines() if l.startswith('- ') and l.count('(')>4]
def places():
    k=0
    for p,x,y,*bands in layout:
        for i,(l,r) in enumerate(bands):
            data=[]
            def angle(a,b):return round(math.degrees(math.atan2(a-x,y-b))%360,1)
            for j,(a,b) in enumerate(heads[k],1):
                data.append((angle(a,b),f'H{j}'))
            k+=1
            for s in range(l,r+1):
                for record in runs[s]:
                    u,v,w,z=map(float,record['box'].split())
                    data.append((angle((u+w)/2,(v+z)/2),str(s)+'.'+record['word'][-1]))
            yield p,i,sorted(data)
if __name__=='__main__':
    for p,i,d in places():print(p,i,' '.join(f'{v}({a})' for a,v in d))

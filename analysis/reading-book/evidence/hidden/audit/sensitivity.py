"""Post hoc check. Match physical segment position and keep exterior G3 variants.
Use only observed geometry for the location control, never the number of hidden sites.
"""
from check import extract, masks, Counter, defaultdict, groupby
from statistics import mean

def observation(t,row):
    left,right=row[t.lo-1],row[t.hi]
    width=row[-1].y-row[0].x
    assert width>0
    third=max(0,min(2,3*(left.y+right.x-2*row[0].x)//(2*width)))
    def label(m):
        return tuple(v if v[1:] in ('3a','3u','3b') else k for k,v in zip(m.base.split('+'),m.tag.split('+'),strict=True))
    context=[]
    for j in (1,2,3):
        context.append(tuple(map(label,row[t.lo-j:t.lo]+row[t.hi:t.hi+j])))
    # Global, room, room and physical position, then one, two, three sites per side.
    room=t.space//40
    return (t.fold,int('·' in t.truth),[(),(room,),(room,third),*((room,third,c) for c in context)])
def main():
    rows,detached,_=extract()
    rows={k:r for k,r in rows.items() if k not in detached}
    segments={(s,n,seg):list(g) for (s,n),r in rows.items() for seg,g in groupby(r,lambda m:m.seg)}
    examples=[observation(t,segments[t.s,t.n,t.seg]) for t in masks(rows,'mixed') if '?' not in t.truth and not t.cross]
    results=defaultdict(list)
    for f in range(8):
        counts=defaultdict(Counter)
        for k,y,keys in examples:
            if k in (0,7,f):continue
            for key in keys: counts[key][y]+=1
        for k,y,keys in examples:
            if k!=f:continue
            brier=[]
            q=0
            for key in keys:
                c=counts[key]
                q=(c[1]+5*q)/(c.total()+5*bool(key))
                brier.append((y-q)**2)
            results['new' if f==7 else 'other'].append(brier)
    for s,values in results.items():
        print(s,len(values),'Brier global, room, position, tagged pair, two, three',
              *(round(mean(col),5) for col in zip(*values)))
if __name__=='__main__':main()

"""Create unmarked rectangles, each assigned to independent readers."""
from ..model import book,rows,write
from pathlib import Path
OUT=Path(__file__).parent
sets={
 'alba':[(52005018,52005036),(142013025,142013038),(149027009,149027018)],
 'birch':[(81017001,81017012),(81018008,81018024),(81021001,81021015)],
 'cedar':[(198015003,198015015),(200005030,200005045),(205027033,205027047)],
 'dock':[(150101001,150101007),(150102001,150102005),(150112001,150112006),(136038001,136038005),(137103001,137103001),(119011023,119011035)],
 'elm':[(183039023,183039031),(183040001,183040009),(184036013,184036022),(184037001,184037008)],
 'fir':[(186040024,186040033),(186041001,186041010),(204020027,204020033),(204021001,204021008)],
 'gum':[(187002007,187002019),(205002014,205002023),(205003001,205003009)],
 'haw':[(135078001,135078033)],
 'ivy':[(147015007,147015018),(147018015,147018025),(146039017,146039028)],
 'jade':[(154003007,154003024),(154014015,154014037),(145001019,145001033)],
 'kelp':[(194008006,194008038),(194040007,194040029)],
 'larch':[(150001009,150001021),(150003008,150003020),(149003029,149003034),(149004001,149004006),(153010056,153010060),(153011001,153011005)],
 'yarrow':[(44017001,44017009),(78004011,78004024),(100005031,100005042)],
 'zinnia':[(118008006,118008021),(118012008,118012017),(155005032,155005046)],
 'acorn':[(183004049,183004060),(197005001,197005016),(186006047,186006058)]
}
def reserve():
    from ..model import table
    for t in table(OUT/'predictions.tsv'):
        if (t['sample'],t['ending'],t['prefix'])!=('reserve','pair','1'):continue
        s=int(t['scan'])
        a,b=int(t['first']),int(t['last'])
        name={119:'maple',120:'maple',145:'nettle' if a<145010000 else 'oak',146:'pine',147:'quill' if a<147017000 else 'rose',148:'sage',191:'thorn',192:'umber',199:'vine',200:'willow'}[s]
        spans=sets.setdefault(name,[])
        if spans and spans[-1][1]+1==a:spans[-1]=(spans[-1][0],b)
        else:spans.append((a,b))
if __name__=='__main__':reserve()
def box(m):
    return [fn(s.box[j] for s in m) for j,fn in enumerate([min,min,max,max])]
def main():
    ps=book()
    byink={a.ink:(r,i) for rr in rows(ps).values() for r in rr for i,a in enumerate(r.sites)}
    full=[]
    for name,pairs in sets.items():
        subset=[]
        for j,(start,end) in enumerate(pairs,1):
            r,i=byink[start]
            row,k=byink[end]
            assert row==r and i<=k,(start,end)
            g=r.sites[i:k+1]
            p=ps[r.s-1]
            reg=dict(area=name+str(j),photo=str(OUT.parents[3]/p['source']),rectangle=' '.join(map(str,box(g))))
            subset.append(reg)
            full.append(dict(**reg,scan=r.s,folio=p['label'],row=r.n,kind=r.kind,first=start,last=end,inks=' '.join(str(s.ink) for s in g),yale=p['yale']))
        (OUT/name).mkdir(exist_ok=True)
        write(OUT/name/'areas.tsv',subset)
    write(OUT/'areas.tsv',full)
if __name__=='__main__':main()

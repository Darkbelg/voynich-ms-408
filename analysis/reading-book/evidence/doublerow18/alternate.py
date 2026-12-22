"""List all left edges within 15 px, including alternative alignments and the previous / next reported forms."""
from .select import O,table,write
from collections import defaultdict
def run():
    data=defaultdict(list)
    for f in sorted(O.glob('*/[12].tsv')):
        for t in table(f):data[f.stem,t['area']].append(t)
    out=[]
    for t in table(O/'reading-check.tsv'):
        x=int(t['box'].split()[0])
        for r in ('1','2'):
            points=data[r,t['area']]
            j=min(range(len(points)),key=lambda i:abs(int(points[i]['x'])-x))
            for i,z in enumerate(points):
                d=int(z['x'])-x
                if abs(i-j)<=1 or abs(d)<=15:
                    out.append(dict(ink=t['ink'],reader=r,offset=d,nearest=int(i==j),assigned=int(z['x']==t['x'+r]),**z))
    write(O/'near.tsv',out)
if __name__=='__main__':run()

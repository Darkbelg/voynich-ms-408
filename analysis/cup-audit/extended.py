"""Look beyond the five signs. Save source pixels and keep all comparable continuations."""
from corpus import *
import tempfile
def main():
    src=sources()
    live=source('live')
    by={(m['ink'],m['part']):m for m in live}
    lines=corpus('live')[1]
    seq=codes(lines[199,10])[1:13]
    hits=[]
    for ed in ['live','strict','pre']:
        for (n,i),ms in (lines if ed=='live' else corpus(ed)[1]).items():
            c=codes(ms)
            for j in range(len(ms)-8):
                if c[j:j+9]!=seq[:9]:continue
                q=ms[j:j+12]
                hits.append(dict(edition=ed,scan=n,row=i,position=j+1,ink=q[0].ref,ids=' '.join(m.ref for m in q),signs=shown(codes(q)),
                        exact=int(codes(q)==seq),before=ms[j-1].c if j else '',after=ms[j+12].c if j+12<len(ms) else '',gap=q[5].l-q[4].r))
    save('results/extended.tsv',hits)
    print(Counter((h['edition'],h['exact']) for h in hits))
    rows=[]
    for label,ink in [('A','195017023'),('B','162007029'),('C','199013007'),('D','199010002'),('E','192029015')]:
        h=next(t for t in hits if t['ink']==ink and t['edition']=='live')
        n=h['scan'];j=h['position']-1
        q=lines[n,h['row']][j:j+12]
        rects=[by[m.id,m.part] for m in q]
        l=min(m.l for m in q);r=max(m.r for m in q)
        t=min(m.y for m in q);b=max(m['bottom'] for m in rects)
        x=l-85;y=(t+b)//2-106;w=r-l+170
        target='comparison/'+label+'.png'
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(['vips','crop',src[n]['file'],tmp+'/original.tif',str(x),str(y),str(w),'212'],check=True)
            subprocess.run(['vips','resize',tmp+'/original.tif',target,'2','--kernel','linear'],check=True)
        rows.append(dict(label=label,scan=n,row=h['row'],ink=ink,source=src[n]['file'],yale=src[n]['yale_original_url'],
             x=x,y=y,w=w,h=212,start=170,stop=2*(r-x),top=2*(t-y),bottom=2*(b-y),file=target,ids=h['ids'],signs=h['signs']))
    save('results/extended-clips.tsv',rows)
    save('comparison/spans.tsv',[{k:d[k] for k in ('label','file','start','stop','top','bottom')} for d in rows])
if __name__=='__main__':main()

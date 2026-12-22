"""Generate colour cutouts and links to the current visual book."""
from corpus import *
def main():
    SCANS[203]='context'  # A known comparison shown only in the viewer.
    rows,_=load(live=True)
    src={int(d['order']):d for d in read(ROOT.parent/'grounding/sources.tsv') if int(d['order']) in SCANS}
    save(ROOT/'gallery-sources.tsv',src.values())
    (ROOT/'plates/gallery').mkdir(parents=True,exist_ok=True)
    run(['vips','crop',src[195]['file'],'plates/division.png','762','2020','359','247'])
    run(['vips','resize','plates/division.png','plates/division4.png','4'])
    run(['vips','crop',src[195]['file'],'plates/line37.png','570','2030','1060','208'])
    data={}
    def photo(row,j,k,id,obs=None,box=None):
        marks=row.m[j:k];n=row.n
        assert any(z.id==id for z in marks)
        f=src[n]
        if box is None:
            l,r=min(z.l for z in marks),max(z.r for z in marks)
            t,b=min(z.t for z in marks),max(z.b for z in marks)
            w=max(230,r-l+36);h=max(142,b-t+28)
            left=(l+r-w)//2;top=(t+b-h)//2
        else:left,top,w,h=box
        png=f'plates/gallery/{id}.png'
        run(['vips','crop',f['file'],png,*map(str,(left,top,w,h))])
        data[id]=dict(scan=n,folio=f['yale_label'],row=row.i,box=[left,top,w,h],png=png,local=f['file'],yale=f['yale_original_url'],
                marks=[[z.id,z.part,z.label,z.s,z.l,z.t,z.r,z.b] for z in marks],reads=obs)
    for id in ['195036011','195036018','195036048','195037018','195038014','203019050','203019057']:
        row=rows[int(id[:3]),int(id[3:6])]
        j=next(i for i,z in enumerate(row.m) if z.id==id)
        end=next(i for i in range(j+1,len(row.m)) if row.m[i].c=='G75')
        photo(row,j-(2 if row.n==203 else 0),end+1,id)
    row=rows[195,37]
    for id,length in [('195037012',5),('195037025',4),('195037030',5)]:
        j=next(i for i,z in enumerate(row.m) if z.id==id)
        assert [m.c for m in row.m[j:j+3]]==['G3','G296','G296']
        photo(row,j,j+length,id)
    row=rows[199,16]
    for id in ('199016001','199016025'):
        j=next(i for i,z in enumerate(row.m) if z.id==id)
        photo(row,j,j+5,id)
    run(['vips','crop',src[199]['file'],'plates/gallery/line16.png','90','980','2180','228'])
    for d in read(OUT/'details.tsv'):
        if d['pair']=='0':continue
        row=rows[int(d['scan']),int(d['row'])]
        # The number of guides may change before or within this example.
        j=next(i for i,z in enumerate(row.m) if z.id==d['ink'] and z.part==int(d['part']))
        k=j+1
        while k<len(row.m) and row.m[k].id in d['ids'].split()[1:]:
            k+=1
        k=min(k+1,len(row.m))
        if d['ink']=='199016051':k+=1
        if d['after']=='G64' and k<len(row.m) and row.m[k].c=='G75':k+=1
        first=j
        if d['ink']!='199016051' and j and row.m[j-1].c!='?' and row.m[j-1].r>=row.m[j].l-28:first-=1
        observations=[[d[s+'_'+v] for v in ('observation','shafts','count','bar')] for s in 'ab']
        photo(row,first,k,d['ink'],observations)
    pairs=[dict(id=int(p['pair']),a=p['a_ink'],b=p['b_ink'],verified=int(p['strict']),direction=int(p['direction']),
                counts=int(p['counts']),bars=int(p['bars']),same=int(p['a_after']==p['b_after'] and p['a_before']==p['b_before']))
           for p in read(OUT/'audit.tsv')]
    assert len(data)==80 and pairs[19]['a']=='86010040'
    code='const photos='+json.dumps(data,ensure_ascii=False,indent=1)+'\nconst pairs='+json.dumps(pairs,indent=1)+'\n'
    (ROOT/'photos.js').write_text(code)
    print(len(data),'photos',sum(len(p['marks']) for p in data.values()),'signs')
    for k,p in data.items():
        if k.startswith(('195','203','144')):print(k,p['box'],''.join(m[3] for m in p['marks']))
if __name__=='__main__':main()

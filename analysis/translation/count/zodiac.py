from stations import *
def zodiac(pp,z):
    panels={(int(r['scan']),int(r['segment'])):r['panel'] for r in rows(ROOT/'analysis/grounding/frequency/sky-register.tsv') if r['section']=='zodiac' and r['site']=='figure'}
    idx=defaultdict(list)
    for scan in range(127,135):
        for l in pp[scan]:
            if l and l[0].kind=='label':
                for seg,mm in itertools.groupby(l,key=lambda x:x.seg):
                    idx[scan,seg].extend(mm)
    data=[]
    for (s,j),mm in sorted(idx.items()):
        panel=panels.get((s,j),'')
        w=seq(mm)
        form=next((k for k,g in zip(('A','B','C','E'),(A,B,C,E)) if z[g[0]-1]==w and all(m.certain for m in mm)),'')
        data.append(dict(scan=s,panel=panel,seg=j,slot=sum(r['panel']==panel for r in data)+1,rank=j,
             ink=addr(mm),box=boxes(mm),strict=' '.join(w),form=form,uncertain=addr([m for m in mm if not m.certain])))
    out('zodiac',data)
    for panel in sorted(set(r['panel'] for r in data)):
        rr=[r for r in data if r['panel']==panel]
        print(panel,len(rr),[(r['slot'],r['form'],r['seg']) for r in rr if r['form']])
if __name__=='__main__':
    pp=pages()
    zodiac(pp,material(pp))

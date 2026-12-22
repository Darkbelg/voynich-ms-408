from ear import *
F=('G5','G296','G87','G54')
add={'juice':milk,'leek':F,'together':milk+F,'back':F+milk,'full':('G3','G87')+milk+F+('G63',)}
def scan(pp):
    dr,refs,texts=landmarks(pp)
    tag=next(r for r in rows(HERE/'properties.tsv') if r['property']=='juice')
    valerian={r['targets'] for r in rows(HERE.parent/'herbal-index/choices.tsv') if r['id'].startswith('atlas-') and r['taxon']=='Valeriana officinalis'}
    spots=[];result=[];local=[];whole=[]
    for mode in ('index','trial','line'):
        for k,ll in texts.items():
            n=Counter()
            for l in ll:
                U=list(units([l],mode))
                cut={id(u[0]) for u in U};end={id(u[-1]) for u in U}
                z=word(l)
                for name,query in add.items():
                    for i in span(z,query):
                        g=l[i:i+len(query)]
                        if mode!='line':
                            if id(g[0]) not in cut or id(g[-1]) not in end:continue
                            if name in ('leek','juice') and id(g[0]) not in {id(u[0]) for u in U if len(u)==len(g)}:continue
                        if clean(g):n[name]+=1
                        spots.append(dict(mode=mode,place=k,term=name,**location(g)))
            result.append(dict(mode=mode,place=k,tag=tag.get(dr.get(k,{}).get('plant',''),''),rival=int(k in valerian),**{t:n[t] for t in add}))
        for t in rows(HERE/'crowns/captions.tsv'):
            if t['mode']!=mode or t['certain']!='1' or int(t['length'])<4:continue
            val=tuple(t['code'].split())
            for l in texts[t['assigned']]:
                U=list(units([l],mode))
                for i in span(word(l),val):
                    g=l[i:i+len(val)]
                    if not clean(g) or (mode!='line' and g not in U):continue
                    p=l[max(0,i-3):i];q=l[i+len(g):i+len(g)+3]
                    local.append(dict(mode=mode,figure=t['figure'],label=t['caption'],vessel=t['assigned'],role=t['role'],
                        before=string(word(p)),after=string(word(q)),prev=addr(p),next=addr(q),**location(g)))
    for s,ll in pp.items():
        for l in ll:
            for name in ('together','back','full'):
                for i in span(word(l),add[name]):
                    g=l[i:i+len(add[name])]
                    whole.append(dict(kind=l[0].kind,term=name,**location(g)))
    put('leek',result);put('leek-ink',spots);put('leek-local',local);put('leek-all',whole)
    controls=[]
    for mode in ('index','trial','line'):
        for tag in ('attested','unknown',''):
            group=[r for r in result if r['place'].startswith('H') and r['place'] not in ['H050','H078','H082','H087','H119'] and r['mode']==mode and r['tag']==tag]
            controls.append(dict(mode=mode,tag=tag or 'unassigned',panels=len(group),**{t:sum(r[t]>0 for r in group) for t in add}))
    put('leek-rate',controls)
if __name__=='__main__':scan(pages())

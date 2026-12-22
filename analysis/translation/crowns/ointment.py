"""Populeon. Do the neighbouring ingredients identify the four as violet?"""
from qualify import *
from itertools import chain
def main():
    pp=pages()
    sites={m.ink:m for ll in pp.values() for l in ll for m in l}
    def effect(ids):
        return [sites[int(i)] for i in ids.split()]
    readings={r['id']:effect(r['ink']) for r in rows(HERE/'labels/register.tsv') if r['id'] in ['F011','F067']}
    readings.update({r['plant']:effect(r['source_ink']) for r in rows(HERE/'ointment.tsv') if r['strict']=='1' and r['control']=='0'})
    label={'poppy':terms['upper'],'violet':T,'short':('G64','G13.1')}
    counts=[];positions=[]
    for mode,style in product(['index','trial','line'],['tips','pooled']):
        pattern={k:encode(u,style) for k,u in readings.items()}|label
        if style=='pooled':pattern['short']=('G64','G13')
        order={v:k for k,v in pattern.items()}
        measure=Counter()
        def slots(ll):
            place=0
            for l in ll:
                U=list(units([l],mode if mode!='line' else 'index'))
                number=[place+i for i,u in enumerate(U) for m in u]
                pos=0
                q=encode(l,style)
                for u in U:
                    for n in (set(map(len,order)) if mode=='line' else [len(u)]):
                        for i in (range(pos,pos+len(u)) if mode=='line' else [pos]):
                            if i+n<=len(l) and q[i:i+n] in order and clean(l[i:i+n]):
                                yield order[q[i:i+n]],l[i:i+n],number[i],number[i+n-1]
                    pos+=len(u)
                place+=len(U)
        for typ,pool in [('row',((str(l[0].ink),[l]) for ll in pp.values() for l in ll if l[0].kind=='line')),('entry',chapters(pp).items())]:
            found=Counter()
            for k,ll in pool:
                v=list(slots(ll))
                if not v:continue
                for name,u,i,j in v:
                    positions.append(dict(mode=mode,style=style,scope=typ,tag=name,start=i,end=j,**coord(k,u,style)))
                r=[x[0] for x in v]
                for a in pattern:found[a]+=int(a in r)
                for name in ['H094','short','H055','F011','F067']:
                    for a,b in ([(name,'violet')] if name[0]!='F' else [('violet',name)]):
                        sep=[i-j-1 for x,u,_,j in v for y,t,i,_ in v if x==a and y==b and i>=j and not {m.ink for m in u}&{m.ink for m in t}
                            and (i>j or u[-1].box[0]<t[0].box[0])]
                        for n in [1,3,999]:
                            found[name+'_to_'+str(n)]+=int(any(d<=n for d in sep))
                for name in ['H094','short']:
                    for m,steps in [('trio',[name,'H055','violet']),('full',['poppy',name,'H055','violet'])]:
                        p=0
                        for z in r:
                            if p<len(steps) and z==steps[p]:p+=1
                        found[name+'_'+m]+=int(p==len(steps))
            counts.append(dict(mode=mode,style=style,scope=typ,**dict(found)))
    put('partners',counts);put('partners-ink',positions)
if __name__=='__main__':main()

"""Re-score the registered inscriptions without using the new readings to assign objects."""
from neck import *
def classify():
    a,b=[{r['id']:r for s in group for r in rows(HERE/f'part-{s}/observations.tsv')} for group in ('ace','bdf')]
    labels={r['item']:r for r in rows(D/'labels.tsv') if r['kind']=='specimen' and r['style']=='tips'}
    reg=list(rows(HERE/'labels/register.tsv'))
    assert len(a)==len(b)==len(reg)==238
    shared=Counter(r['label_id'] for r in reg)
    tab=[]
    for r in reg:
        k=r['id']
        x,y=a[k]['class'],b[k]['class']
        assert x in ['blade','both','other','root'] and y in ['blade','both','other','root'],(k,x,y)
        d=labels.get(r['label_id'],{})
        tab.append(dict(id=k,scan=r['scan'],old={'leaf':'blade','mixed':'both','unclear':'other'}.get(r['part'],r['part']),
            first=x,second=y,agree=x if x==y else '-',reserve=int(r['scan'] not in ['161','177','178','179']),
            strong=int(a[k].get('confidence')!='low' and b[k].get('confidence')!='low'),
            label=r['label_id'],status=r['status'],ok=d.get('ok',0),unique=int(shared[r['label_id']]==1),
            **{p:int(d.get(p,0)) for p in Q},words=r['words'],actual=d.get('actual',''),ink=d.get('ink',''),box=r['box']))
    put('class',tab)
    rec=[]
    for cutoff,who,placement,contrast in product(['reserve','all'],['agree','strong','old','first','second'],['clear','assigned'],['blade','both','either']):
        comp=[r for r in tab if (cutoff=='all' or r['reserve']) and r['ok']=='1' and r['unique'] and (placement=='assigned' or r['status']=='clear') and (who!='strong' or r['strong'])]
        which='agree' if who=='strong' else who
        pos=['blade','both'] if contrast=='either' else [contrast]
        sub=[r for r in comp if r[which] in pos+['root']]
        for term in Q:
            yes=[r for r in sub if r[which] in pos]
            no=[r for r in sub if r[which]=='root']
            both={r['scan'] for r in yes}&{r['scan'] for r in no}
            for block in ['scan','none']:
                if not yes or not no or (block=='scan' and not both):p=exp=''
                else:
                    d=assess(sub,lambda r:r['scan'] if block=='scan' else 'all',lambda r:r[which] in pos,lambda r:r[term])
                    p=d['p'];exp=d['expected']
                poshits=[r['id'] for r in yes if r[term]]
                neghits=[r['id'] for r in no if r[term]]
                rec.append(dict(sample=cutoff,reader=who,placed=placement,comparison=contrast,term=term,block=block,
                    yes=len(yes),with_term=len(poshits),roots=len(no),roots_with_term=len(neghits),expected=exp,p=p,
                    p5=round(min(1,p*5),7) if p!='' else '',both_scans=' '.join(sorted(both)),
                    yes_ids=' '.join(poshits),root_ids=' '.join(neghits)))
    put('rates',rec)
if __name__=='__main__':classify()

"""Plant-part predictions on the earlier assignment of prose blocks."""
from root import *
# Only borrow physical location assignments. Follow crowns/coil.py shelves.
def shelves(pp):
    omit={int(w) for r in rows(HERE/'labels/queries.tsv') for w in r['words'].split()}|{int(r['run']) for r in rows(HERE/'vessels/inscriptions.tsv') if r['run']}
    return {'V%02d'%int(r['vessel']):select(pp[int(r['scan'])],lambda m:m.word not in omit and m.kind=='line' and int(r['first'])<=m.line<=int(r['last']))
        for r in rows(HERE/'paired_labels/mapping.tsv') if int(r['first'])}

def main(pp):
    drawings={r['id']:r['agree'] for r in rows(HERE/'blades/class.tsv')}
    shelves_by_id={r['vessel']:r for r in rows(HERE/'vessels/vessels.tsv')}
    data=[];sites=[];rates=[]
    terms={first:'ring',('G5',)+first[1:]:'raised',('G2',)+first[1:2]+first[3:]:'short',('G5',)+first[1:2]+first[3:]:'high'}
    for v,ll in shelves(pp).items():
        r=shelves_by_id[v]
        counts=Counter(drawings[x] for x in r['drawings'].split())
        for mode in ('index','trial'):
            U=[u for u in units(ll,mode) if ok(u)]
            hits=Counter()
            for u in U:
                if code(u) not in terms:continue
                k=terms[code(u)]
                hits[k]+=1
                sites.append(dict(vessel=v,mode=mode,term=k,**loc(u)))
            data.append(dict(vessel=v,mode=mode,scan=int(r['scan']),folio=r['folio'],specimens=r['drawings'],total=sum(counts.values()),root=counts['root'],blade=counts['blade'],both=counts['both'],unknown=counts['-'],words=len(U),**{t:hits[t] for t in terms.values()}))
    for mode,sample,k in product(('index','trial'),('all','outside162'),('root','blade')):
        for how in ('pure','more','present'):
            def select_group(r):
                if how=='pure':return r[k]==r['total']
                if how=='more':return r[k]>r['blade' if k=='root' else 'root']
                return r[k]>0
            part=[r for r in data if r['mode']==mode and (sample=='all' or r['scan']!=162) and select_group(r)]
            rates.append(dict(mode=mode,sample=sample,part=k,rule=how,n=len(part),blocks=string(r['vessel'] for r in part),words=sum(r['words'] for r in part),
                              **{t:sum(r[t] for r in part) for t in terms.values()},either=sum(bool(r['ring']+r['raised']) for r in part)))
    put('shelves',data);put('shelf-ink',sites);put('shelf-tests',rates)
if __name__=='__main__':main(pages())

"""Sensitivity of the masked pivot test to removing labels and two ambiguous rows."""
from csv import DictWriter
from pathlib import Path
from check import collect, score, pairings, votes, fields, read, verify

HERE = Path(__file__).resolve().parent
detached = {(139,r) for r in [*range(1,9),25,45]} | {(145,r) for r in range(1,11)} | {(158,55),(158,56)}
ambiguous = {(82,1),(136,36)}
variants = {'original':set(), 'detached':detached, 'ambiguous':ambiguous, 'both':detached|ambiguous}

def affected(t,mask):
    # collect() requires adjacent numbered straight rows. Every candidate has
    # row n and receives its status from the transition from n-1 to n.
    return (t['scan'],t['row']) in mask or (t['scan'],t['row']-1) in mask

def write(name,rows):
    with (HERE/name).open('w') as f:
        out = DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def main():
    data = list(collect())
    masks = []
    for group in ('detached','ambiguous'):
        for s,n in sorted(variants[group]):
            a = [t for t in data if affected(t,{(s,n)})]
            masks.append(dict(group=group,scan=s,row=n,candidates=len(a),
                              eligible_edges=sum(bool(t['context']) and not t['offset'] for t in a),
                              eligible_internal=sum(bool(t['context']) and bool(t['offset']) for t in a),
                              excluded_ink=' '.join(str(t['ink']) for t in a)))
    write('excluded.tsv',masks)
    summary,counts,details = [],[],[]
    for name,mask in variants.items():
        # Filter before refitting every development fold and the reserve model.
        selected = [dict(t) for t in data if not affected(t,mask)]
        score(selected)
        for label in ('dev','reserve'):
            ts = [t for t in selected if (t['band']==0)==(label=='reserve')]
            if name=='original':
                verify(ts,label)
            for role in ('ordinary','opening'):
                eligible = [t for t in ts if t['context'] and t['condition']==role]
                edges = [t for t in eligible if not t['offset']]
                inside = [t for t in eligible if t['offset']]
                counts.append(dict(mask=name,sample=label,condition=role,edges=len(edges),
                                   starts7=sum(t['initial']==7 for t in edges),starts3=sum(t['initial']==3 for t in edges),
                                   internal7=sum(t['initial']==7 for t in inside),internal3=sum(t['initial']==3 for t in inside),
                                   wide7=sum(t['initial']==7 and t['width']=='wide' for t in inside),
                                   wide3=sum(t['initial']==3 and t['width']=='wide' for t in inside)))
            tests = list(dict.fromkeys((r['test'],r['match']) for r in read(label+'-pairs.tsv')))
            assert len(tests)==16
            for test,match in tests+[('extent','scan')]:
                pairs = list(pairings(ts,'edge' if test=='extent' else test,match))
                if test=='extent':
                    pairs = [(a,b) for a,b in pairs if abs(a['length']-b['length'])<=5 and abs(a['extent']-b['extent'])<=100]
                key = dict(mask=name,sample=label,test=test,match=match)
                n = len({(a['scan'],a['ink']) for a,b in pairs})
                for k in fields:
                    v = votes(pairs,k)
                    summary.append(dict(**key,score=k,distinct_positive=n,
                                        **dict(zip(('scans','pairs','win','tie','loss','pct','page_pct'),v,strict=True))))
                for prefix in ('','pool_'):
                    l,r = prefix+'left',prefix+'right'
                    win = sum(a[l]>b[l] and a[r]>b[r] for a,b in pairs)
                    summary.append(dict(**key,score=prefix+'both_strict',distinct_positive=n,
                                        scans=len({a['scan'] for a,b in pairs}),pairs=len(pairs),win=win,
                                        tie='',loss='',pct=round(100*win/len(pairs),2) if pairs else '',page_pct=''))
                if test.endswith('_wide') and match=='scan':
                    for a,b in pairs:
                        details.append(dict(mask=name,sample=label,test=test,scan=a['scan'],return_ink=a['ink'],
                                            shafts_ink=b['ink'],same_prev=int(a['prev']==b['prev']),same_row=int(a['row']==b['row']),
                                            **{k:round(a[k]-b[k],7) for k in fields}))
    write('sensitivity.tsv',summary)
    write('eligible.tsv',counts)
    write('wide.tsv',details)

if __name__=='__main__':
    main()

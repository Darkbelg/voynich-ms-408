"""F083 and F084, the six-position opening and the medicine list prediction."""
from corpus import *
from pairs import selector
from opening import A,B
def main():
    pp=pages()
    h={k:v for k,v in herbal(pp,plants()).items() if k not in ('H051','H079','H083','H087','H120')}
    near=selector(h)
    targets=['H015','H026','H045','H110']
    exclude=set(targets+['H044','H063','H010','H089','H121','H072','H009','H109','H118'])
    neighbours={k:[i for i in near[k] if i not in exclude][:5] for k in targets}
    star={f"{x['scan']}-{x['start']}":[l for l in pp[int(x['scan'])] if
        l and l[0].kind=='line' and int(x['start'])<=l[0].line<=int(x['end'])]
          for x in rows(HERE/'formulas/stars.tsv') if x['rule']=='group' and x['pooled']=='0'}
    other={'V38':select(pp[180],lambda m:19<=m.seg<=23),
            'F153+162':select(pp[178],lambda m:10<=m.seg<=19),
            'V20-prose':[l for l in pp[175] if l and l[0].kind=='line']}
    words={m.word:[] for l in pp[175] for m in l}
    for l in pp[175]:
        for m in l:words[m.word].append(m)
    table=[]; comparisons=[]
    for strict in (True,False):
        names={r['id']:seq(words[int(r['words'])],strict) for r in rows(HERE/'labels/register.tsv') if 'F080'<=r['id']<='F086'}
        names.update(A=A,B=B,V20=seq(words[17511501],strict))
        assert names['V20'][-1]=='?'
        group={}
        for k,ll in (h|star|other).items():
            dd=candidates(ll,'index',strict)
            hits={}
            for key,q in names.items():
                hits[key]=dd[q] if key!='V20' else [u for z,v in dd.items() if z[:-1]==q[:-1] for u in v]
            hits['ending']=[u for z,v in dd.items() if z[-3:]==names['F084'] for u in v]
            hits['different']=[u for u in hits['ending'] if seq(u,strict)!=names['F083']]
            hits['both']=hits['A'][:1] if hits['B'] else []
            row=group[k]={key:len(v) for key,v in hits.items()}
            row['extra']=sum(bool(hits['F0'+str(n)]) for n in (80,81,82,86))
            table.append(dict(strict=int(strict),context=k,control_for=' '.join(t for t,v in neighbours.items() if k in v),
                              **row,ink=' | '.join(key+' '+addr(u) for key,v in hits.items() for u in v if key not in ('both','different'))))
        for key in ['A','B','both','F083','F084','ending','different','extra']:
            for name,ids in [('campion',targets),('controls',[z for sub in neighbours.values() for z in sub]),
                             ('herbal',[k for k in h if k not in exclude]),('stars',list(star)),
                             ('stars with 83',[k for k in star if group[k]['F083']])]:
                found=[k for k in ids if group[k][key]>0]
                comparisons.append(dict(strict=int(strict),expression=key,section=name,found=len(found),total=len(ids),
                                        examples=' '.join(found)))
    save('capsules.tsv',table)
    save('capsule-tests.tsv',comparisons)
if __name__=='__main__':main()

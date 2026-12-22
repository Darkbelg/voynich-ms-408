"""Recount transition scores and make descriptive sensitivity checks after scoring."""
from pathlib import Path
from statistics import mean
from collections import defaultdict
import re
import measure as m

def main(split):
    def data(name):
        return list(m.model.table(m.HERE/(split+'-'+name+'.tsv')))
    sites={(r['scan'],r['row']):r for r in data('sites')}
    stats={(r['scan'],r['kind']):r for r in data('scans') if r['test']=='groups'}
    rows=defaultdict(list)
    for p in data('pairs'):
        s=p['scan']
        assert (int(s) in m.model.RESERVE)==(split=='reserve') and int(s) not in m.EXCLUDE
        a,b=[sites[s,p[k]] for k in ('row','second')]
        assert int(a['row'])+1<int(b['row']) and a['kind']==b['kind']==p['kind']
        distance=max(abs(int(a[k])-int(b[k])) for k in ('left_length','right_length'))
        assert (distance<=15)==(p['within15']=='1')
        if distance>15:
            continue
        def multiple(r):
            return min(len(r[k].split()) for k in ('left_inks','right_inks'))>1
        for test,keep in [('groups',True),('within5',distance<=5),('multiple',multiple(a) and multiple(b)),
                          ('five_or_more_swaps',int(stats[s,'entry']['swaps'])>=5 if (s,'entry') in stats else False)]:
            if keep:
                d=float(p['margin'])
                rows[test,s,p['kind']].append((float(d>0)+0.5*(d==0),a['row'],b['row']))
    out=[]
    for test in sorted({k[0] for k in rows}):
        pages=sorted({s for t,s,k in rows if t==test and (test,s,'entry') in rows and (test,s,'wrap') in rows},key=int)
        for k in ['wrap','entry','interior']:
            used=[s for s in pages if (s,k) in stats]
            if k=='interior':
                if test!='groups':
                    continue
                out.append(dict(sample=test,kind=k,scans=len(used),transitions='',swaps=sum(int(stats[s,k]['swaps']) for s in used),
                                macro=round(mean(float(stats[s,k]['correct']) for s in used),6),pooled=''))
                continue
            all_scores=[]
            means=[]
            unique=set()
            for s in used:
                v=rows[test,s,k]
                scores=[t[0] for t in v]
                if test=='groups':
                    assert len(scores)==int(stats[s,k]['swaps'])
                    assert sum(scores)==int(stats[s,k]['won'])+0.5*int(stats[s,k]['tied'])
                unique.update((s,n) for _,a,b in v for n in (a,b))
                means.append(mean(scores))
                all_scores.extend(scores)
            out.append(dict(sample=test,kind=k,scans=len(used),transitions=len(unique),swaps=len(all_scores),
                            macro=round(mean(means),6),pooled=round(mean(all_scores),6)))
    m.model.write(m.HERE/(split+'-checks.tsv'),out)

if __name__=='__main__':
    for split in ('development','reserve'):
        main(split)
    report=m.HERE/'README.md'
    if report.exists():
        for path in re.findall(r'\]\((/[^)#]+)',report.read_text()):
            assert Path(path).exists(),path

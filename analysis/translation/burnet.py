"""F005 and the apparent carry across lines. See burnet-plan.md."""
from corpus import *
def main():
    pp=pages()
    h=herbal(pp,plants())
    groups=defaultdict(list)
    for ll in pp.values():
        for l in ll:
            for m in l:groups[m.word].append(m)
    labs={r['id']:r for r in rows(HERE/'labels/register.tsv') if r['status']=='clear' and r['id'] not in ('F005','F110')
          and r['ink'] and not r['open'] and not r['tentative']}
    data=[];scores=[]
    for strict in (True,False):
        def read(mm):
            return tuple(m.base if m.base=='G3' and not strict else m.strict for m in mm)
        for z in (0,1):
            stem=('G87','G3','G57','G54')+('G75',)*z
            continuation=('G63','G13.2')
            for k,ll in h.items():
                rec=Counter()
                for l in ll:
                    q=read(l)
                    for i in range(len(q)-len(stem)+1):
                        j=i+len(stem)
                        if q[i:j]!=stem or not all(m.certain for m in l[i:j]):continue
                        unit=l[i].before and l[j-1].after and l[i].word==l[j-1].word
                        follow=q[j:j+2]==continuation and all(m.certain for m in l[j:j+2])
                        pair=unit and follow and l[j].before and l[j+1].after and l[j].word==l[j+1].word
                        rec.update(window=1,unit=int(unit),follow=int(follow),pair=int(pair))
                        a=l[i:j+2] if follow else l[i:j]
                        data.append(dict(strict=int(strict),tail=z,drawing=k,scan=l[0].scan,ink=addr(a),box=boxes(a),
                            codes=' '.join(seq(a)),unit=int(unit),follow=int(follow),pair=int(pair)))
                scores.append(dict(strict=int(strict),tail=z,drawing=k,section='herbal',
                              **{t:rec[t] for t in ('window','unit','follow','pair')}))
            for k,r in labs.items():
                units_here=[read(groups[int(w)]) for w in r['words'].split()]
                assert all(units_here) and units_here,k
                scores.append(dict(strict=int(strict),tail=z,drawing=k,section=r['part'],
                    window=int(any(q[i:i+len(stem)]==stem for q in units_here for i in range(len(q)))),unit=int(stem in units_here),follow='',pair=''))
    save('burnet.tsv',scores)
    save('burnet-ink.tsv',data)
    for strict in (1,0):
        pool=[r for r in scores if r['strict']==strict]
        for sec in sorted(set(r['section'] for r in pool)):
            seqs=[r for r in pool if r['section']==sec]
            print(strict,sec,len(seqs)//2,*(len(set(r['drawing'] for r in seqs if r[k])) for k in ('window','unit','follow','pair')))
        for r in pool:
            if r['drawing'] in ('H029','H049','H122','H055') or r['section']!='herbal' and r['window']:
                print(r['drawing'],*[r[k] for k in ('tail','window','unit','follow','pair')])
if __name__=='__main__':main()

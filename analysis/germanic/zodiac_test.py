"""Recurrent clauses across signs. Use the reviewed inventory, reusing only panel boundaries."""
import ast, unicodedata
from collections import defaultdict, Counter
from test import ROOT,book,save
source=ROOT.parent/'grounding/centres/rings.py'
panels=ast.literal_eval(next(a.value for a in ast.parse(source.read_text()).body
                             if isinstance(a,ast.Assign) and a.targets[0].id=='panels'))
sections=dict(Aries=(29,115),Taurus=(116,160),Gemini=(161,219),Cancer=(220,268),
              Leo=(269,333),Virgo=(334,380),Libra=(381,425),Scorpio=(426,465),
              Sagittarius=(466,522),Pisces=(605,641))

def codes(m,mode):
    if m['code']!='G13': return [m['code'] if mode=='pooled' else m['variant'] or m['code']]
    if mode=='expanded':
        return ['G57']+['G8']*m['slants']+[m.get('returnVariant') or 'G9']
    return ['G13.'+str(m['slants'])+('' if mode=='pooled' else m.get('returnVariant') or '')]

def reference(budgets):
    lines=(ROOT/'ref/data/ref_F116_diplomatic.txt').read_text().splitlines()
    data=[]
    for sign,(a,b) in sections.items():
        w=[(unicodedata.normalize('NFC',x.lower()),i) for i in range(a,b+1) for x in lines[i-1].split()]
        hits=[i for i in range(len(w)-1) if [w[i][0],w[i+1][0]]==['dû','mön']]
        data.append(dict(sign=sign,start=a,end=b,words=len(w),runs=budgets[sign],
            first_word=hits[0]+1 if hits else '',lines=' '.join(str(w[i][1]) for i in hits),
            full=len(hits),limited=sum(i+2<=budgets[sign] for i in hits)))
    save('moon',data)
    for k in ['full','limited']: print(k,sum(r[k]>0 for r in data))

def main():
    words,runs,segments=book.collect()
    bands={}
    budgets=Counter()
    for scan,folio,sign,*_,bounds in panels:
        for i,(a,b) in enumerate(bounds,1):
            ids=[w for w,r in words.items() if int(r['scan'])==scan and a<=int(r['segment'])<=b]
            assert ids
            bands[scan,folio,sign,i]=ids
            budgets[sign]+=len(ids)
    print(len(bands),'bands',sum(budgets.values()),'runs',sum(w in runs for ids in bands.values() for w in ids),'complete')
    reference(budgets)
    summaries,examples=[],[]
    for mode in ('index','expanded','pooled'):
        for unit,size in [('runs',2),('runs',3),('sites',6),('sites',5)]:
            found=defaultdict(list)
            total=0
            for (scan,folio,sign,i),ids in bands.items():
                seq=[]
                for w in ids:
                    marks=runs.get(w,[])
                    if not marks:
                        seq.append((None,w,[]))
                    elif unit=='runs':
                        seq.append((tuple(c for m in marks for c in codes(m,mode)),w,marks))
                    else:
                        seq.extend(((c,),w,[m]) for m in marks for c in codes(m,mode))
                for j in range(len(seq)):
                    window=(seq+seq)[j:j+size]
                    if any(c is None for c,w,m in window): continue
                    key=tuple(c for c,w,m in window)
                    mm=[m for c,w,ms in window for m in ms]
                    boxes=list(zip(*(m['box'] for m in mm)))
                    total+=1
                    found[key].append(dict(scan=scan,folio=folio,sign=sign,band=i,wrap=int(j+size>len(seq)),
                        start_run=window[0][1],last_run=window[-1][1],first=mm[0]['id'],last=mm[-1]['id'],
                        box=' '.join(str((min if n<2 else max)(col)) for n,col in enumerate(boxes))))
            cover={k:len({r['sign'] for r in rows}) for k,rows in found.items()}
            best=max(cover.values())
            meta=dict(mode=mode,unit=unit,length=size,coverage=best)
            summaries.append(dict(meta,windows=total,distinct=len(found),tied=sum(v==best for v in cover.values())))
            for k,rows in found.items():
                if cover[k]==best:
                    examples.extend(dict(meta,groups=' / '.join(' '.join(t) for t in k),**row) for row in rows)
    save('bands',examples)
    save('coverage',summaries)
if __name__=='__main__': main()

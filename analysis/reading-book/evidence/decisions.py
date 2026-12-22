"""One trial decision after each book position. Never alter the source runs."""
from .model import HERE, rows, fits, fold, distance, table, write, Counter

def classify(row,model,a,b,role,l,r,revised=True):
    d=distance(a,b,role)
    score,pair,outer,label,(wide,n)=model.score(l,r)
    ratio=score if score!=None else 0
    signals=n>=20 and ratio>=.60 and label>0
    strong=signals and ratio>=.75
    contrary=n>=20 and ratio<.20
    gap=a.reason in ('possible','clear')
    last=a is row.sites[-1]
    restart=None
    if role=='wrap' and not (row.bad or row.next.bad):
        restart=sum(model.restart(l,r)[1])
    if a.reason=='inside':
        return 'stop','tentative','The visible line seems to end inside this indexed row. Check the reading order in Page notes.'
    if last and row.end:
        if restart!=None:
            solid=restart>=2 and len(r)==5 and all(x.codes for x in r)
            return 'stop','strong' if solid else 'tentative',(
                f'Reviewed entry break. The next opening scores {restart:+.2f} bits against ordinary wraps. '
                'An entry could contain several statements.')
        return 'stop','tentative','Reviewed layout break. No comparable following line to test a restart. See Page notes.'
    if last and row.unsure:
        return 'none','open','Possible entry end. See the alternative in Page notes.'+(
            f' Next opening {restart:+.2f} bits against wraps.' if restart!=None else '')
    if role=='edge':
        return 'none','open','End of the indexed stretch. No secure continuation or separate closing.'
    if role in ('wrap','join'):
        why='Line wrap.' if role=='wrap' else 'Physical interruption.'
        if row.bad or (row.next and role=='wrap' and row.next.bad):
            return 'none','open',why+' The row order needs checking.'
        if signals:
            return 'space','tentative',why+' Both repeated spacing and detached endings favour a division. Continuity remains uncertain.'
        return 'none','open',why+' The surrounding forms do not give two clear reasons to separate here.'
    if d>150 or a.reason=='wide':
        return 'none','open','The interval exceeds the ordinary spacing range. Check the drawing and layout.'
    prefix=f'Boxes {d:g} px apart. ' if d>=0 else f'Boxes overlap by {-d:g} px. '
    if n:
        prefix+=f'Same pair in other scans, {wide}/{n} wide among decisive intervals. Context score {ratio:.2f}. '
    else:
        prefix+='No reliable pair comparison. '
    if gap:
        # Hooks, diagonal tails and arms obscure the distance between low bodies.
        if contrary and d<13 and not (revised and (role!='line' or a.last in (54,63) or b.first==54)):
            return 'none','open',prefix+'Short interval conflicts with the earlier dot. Inspect the low strokes.'
        if strong and d>=20 and role=='line':
            return 'space','strong',prefix+'Detached edges also favour a cut.'
        return 'space','tentative',prefix+'Recorded gap. '+('Check the angle.' if role!='line' else 'Evidence for a separate word is limited.')
    if strong and ratio>=.80 and d>=10 and role=='line':
        return 'space','tentative',prefix+'New cut. Detached edges also support it.'
    if d>=20 or signals or (not n and d>=10):
        return 'none','open',prefix+'Unmarked interval worth checking.'
    return 'none','joined',prefix+'Keep together provisionally.'

def assign(pages,review=True,record=None,revised=True):
    corrections={}
    if review:
        for t in table(HERE/'review.tsv'):
            idx=int(t['scan']),int(t['ink']),int(t['part'])
            assert idx not in corrections
            corrections[idx]=t
    rs=rows(pages)
    for p in pages:p['evidence']=[]
    totals=Counter()
    changes=[]
    for f,model in fits(rs,range(7)):
        for scan,rr in rs.items():
            if fold(scan)!=f:continue
            p=pages[scan-1]
            assert p['scan']==scan
            ev=p['evidence']
            for row in rr:
                for a,b,role,l,r in row.contexts():
                    for part in a.ms[:-1]:
                        ev.append(('none','joined','Parts share one ink location. Their independence is unresolved.'))
                    assert len(ev)==a.idx
                    decision,grade,detail=classify(row,model,a,b,role,l,r,revised)
                    ref=scan,a.ink,a.part
                    if ref in corrections:
                        t=corrections.pop(ref)
                        assert int(t['row'])==row.n and (decision,grade)==(t['before'],t['grade'])
                        decision,grade=t['after'],t['strength']
                        detail=t['basis']
                    ev.append((decision,grade,detail))
                    totals[decision,grade]+=1
                    prev=('space' if a.reason in ('clear','possible') else 'none' if a.reason in ('','join','wide') else 'stop')
                    if record is not None and (decision!=prev or grade=='open' or decision=='stop'):
                        changes.append(dict(scan=scan,row=row.n,kind=role,ink=a.ink,part=a.part,
                              box=' '.join(map(str,a.box)),next=b.ink if b else '',previous=prev,proposal=decision,strength=grade))
    assert not corrections
    if record is not None:
        record.extend(sorted(changes,key=lambda c:(c['scan'],c['row'],c['ink'])))
    print('Before paired inspection',dict(totals))
    return rs

if __name__=='__main__':
    from .model import book
    ps=book()
    changes=[]
    assign(ps,record=changes)
    write(HERE/'arms/decisions.tsv',changes)

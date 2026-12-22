"""Reconcile the two physical readings at each challenged site."""
import csv
from collections import Counter
from io import StringIO
from ..model import HERE, table

FOLDER = HERE/'inspection'

def pair(t):
    return tuple(int(t[k]) for k in ('scan','row','left','right'))

def reports():
    result = {}
    for batch in [*range(10),'early','late','leaf','hooks','pockets','pivot','cupend','distances','flanks','cupnumber','hidden','progression','slot16','carry17','restart18','link19','link20','turn21']:
        folder = FOLDER if isinstance(batch,int) else HERE/({'hooks':'carry','pockets':'pockets','pivot':'pivot','cupend':'cupend','distances':'distances','flanks':'flanks','cupnumber':'cupnumber','hidden':'hidden','progression':'progression','slot16':'slot16','carry17':'carry17','restart18':'restart18','link19':'link19','link20':'link20','turn21':'turn21'}.get(batch,'arms'))
        files = [table(folder/f'{batch}{suffix}.tsv') for suffix in ('','a','b')]
        for g,a,b in zip(*files,strict=True):
            key = pair(g)
            assert key == pair(a) == pair(b) and key not in result
            assert all(t['gap'] in ('wide','close','unsure') and t['evidence'] for t in (a,b))
            result[key] = (batch,g,a,b)
        if isinstance(batch,int): assert len(result)==70*(batch+1)
    assert len(result)==807
    return result

def render(rows):
    f = StringIO()
    out = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t',lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
    return f.getvalue()

def apply(pages, rs, layout):
    data = reports()
    veto = {pair(t)[:3] for t in table(HERE/'challenge'/'agreement.tsv')
            if 'close' in (t['a'],t['b'])}
    veto.update((int(t['scan']),int(t['row']),int(t['ink']))
                for t in table(HERE/'ink'/'agreement.tsv') if '0' in (t['left'],t['right']))
    reviewed = {(int(t['scan']),int(t['row']),int(t['ink']))
                for t in table(HERE/'review.tsv') if t['strength']=='open'}
    source = csv.DictReader(StringIO(layout), delimiter='\t')
    by_scan, results = [], []
    for p,src in zip(pages,source,strict=True):
        s = p['scan']
        assert s == int(src['scan'])
        c = Counter()
        for row in rs.get(s,[]):
            for site,nxt,role,_,_ in row.contexts():
                dec,grade,detail = p['evidence'][site.idx]
                prev = ('space' if site.reason in ('clear','possible') else
                        'none' if site.reason in ('','join','wide') else 'stop')
                k = s,row.n,site.ink,nxt.ink if nxt else None
                if role=='line' and dec!=prev:
                    assert k in data, ('new change requires inspection', k)
                if k in data:
                    assert role=='line'
                    batch,g,a,b = data.pop(k)
                    assert int(g['x'])==(site.box[2]+nxt.box[0])//2
                    assert int(g['y'])==(site.box[1]+site.box[3]+nxt.box[1]+nxt.box[3])//4
                    prior = dec
                    kind = 'control' if prev==dec else 'addition' if dec=='space' else 'withdrawal'
                    if kind!='control':
                        accepted = (a['gap']==b['gap']=='wide' and k[:3] not in veto|reviewed)
                        dec,grade = ('space','tentative') if accepted else ('none','open')
                        reason = ('Keep a tentative space.' if accepted else
                                  'Leave open after individual review.' if k[:3] in reviewed else
                                  'Leave open. A previous reader saw close writing.' if k[:3] in veto else
                                  'Leave open. The readers did not both find clear separation.')
                        if batch in ('pockets','pivot','cupend','distances','flanks','cupnumber','hidden','progression','slot16','carry17','restart18','link19','link20','turn21'):
                            detail = reason+' '+detail
                        else:
                            detail = reason+' Before the paired check, '+detail[0].lower()+detail[1:]
                    for name,t in zip('AB',(a,b)):
                        px = '' if t['px']=='?' else f" (about {t['px']} px)"
                        detail+=f" Reader {name} judged the gap {t['gap']}{px}. {t['evidence']}"
                    p['evidence'][site.idx] = (dec,grade,detail)
                    results.append(dict(g,batch=batch,kind=kind,earlier=prev,before=prior,
                                        a=a['gap'],b=b['gap'],prior_close=int(k[:3] in veto),
                                        reviewed_open=int(k[:3] in reviewed),decision=dec,strength=grade))
                c[dec,grade]+=1
                if dec!=prev:
                    c['added_stops' if dec=='stop' else 'new' if dec=='space' else 'removed' if prev=='space' else 'reopened']+=1
        by_scan.append(dict(scan=s,folio=src['folio'],strong_spaces=c['space','strong'],
                            tentative_spaces=c['space','tentative'],strong_stops=c['stop','strong'],
                            tentative_stops=c['stop','tentative'],open=c['none','open'],joined=c['none','joined'],
                            added_spaces=c['new'],removed_spaces=c['removed'],removed_stops=c['reopened'],
                            added_stops=c['added_stops'],photograph=src['photograph'],yale=src['yale']))
    assert not data and sum(r['kind']=='control' for r in results)==97
    print('Reviewed totals', {k:sum(r[k] for r in by_scan) for k in list(by_scan[0])[2:-2]})
    return {HERE/'coverage.tsv':render(by_scan), FOLDER/'outcomes.tsv':render(results)}

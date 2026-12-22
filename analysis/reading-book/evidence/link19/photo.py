"""Score fresh visual readings separately from the numerical reference."""
from .base import *
def main():
    obs=list(table(OUT/'observations.tsv'))
    rows18={(a['scan'],a['row']):a for a in table(HERE/'fresh18/rows.tsv')}
    sites18={a['ink']:a for a in table(HERE/'fresh18/sites.tsv')}
    recent={i for name in ('restart18','doublerow18') for a in table(HERE/name/'areas.tsv') for i in a['inks'].split()}
    exposure=[]
    for a in obs:
        k=a['ink']
        b=rows18[a['scan'],a['row']]
        exposure.append(dict(area=a['area'],**sites18[k],row_flags=' '.join(s for s in ('narrative','packet','review','direct','crop','buffer','mask','adjacent') if int(b[s])),review18=int(k in recent)))
    write(OUT/'exposure.tsv',exposure)
    trials=[]
    for t in table(OUT/'selected.tsv'):
        def locate(i):
            a,=[r for r in obs if r['area'].startswith(('fir','bay','oak')) and r['ink']==i]
            return a
        l,r=map(locate,(t['prev'],t['ink']))
        assert l['area']==r['area']
        def vote(k):
            if l['use'+k]==r['use'+k]=='1':
                return {('clear','close'):'L',('close','clear'):'R'}.get((l['gap'+k],r['gap'+k]),'?')
            return '?'
        a,b=vote('1'),vote('2')
        trials.append(dict(area=r['area'],**t,firstVote=a,secondVote=b,consensus=a if a==b else '?'))
    assert len(trials)==31
    write(OUT/'votes.tsv',trials)
    for k in ('firstVote','secondVote','consensus'):
        print(k,Counter(t[k] for t in trials),[sum(t[k]==t[f] for t in trials) for f in ('short','long','widest','book')])
    holes=[]
    for name,prefix,rows_,fields in (
        ('ending',('lily','reed'),[a for a in table(OUT/'holes.tsv') if a['mask']=='1' and a['direction']=='forward' and a['book']=='whole' and a['guess2']!=a['guess4']],['guess2','guess4']),
        ('across',('hazel',),table(HERE/'unexpected19/targets.tsv'),['near','short','long'])):
        for t in rows_:
            x,=[r for r in obs if r['area'].startswith(prefix) and r['ink']==t['ink']]
            a,b=x['reading1'],x['reading2']
            def norm(g):
                g=g.strip('[]')
                return 'G9' if g in ('G9a','G9b') else g
            g=norm(a) if norm(a)==norm(b) and a and b else '?'
            holes.append(dict(test=name,area=x['area'],ink=x['ink'],first=a,second=b,agreed=g,firm=int(a==b==g and g!='?'),near=t.get('near',''),short=t[fields[-2]],long=t[fields[-1]]))
        v=[z for z in holes if z['test']==name and z['agreed']!='?']
        print(name,len(v),sum(z['firm'] for z in v),[sum(z['agreed']==z[f] for z in v) for f in ('near','short','long')])
    assert len(holes)==26
    write(OUT/'answers.tsv',holes)
if __name__=='__main__':main()

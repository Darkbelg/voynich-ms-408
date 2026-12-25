from edge import *
from collections import defaultdict,Counter
def vote(cnt):
 if not cnt:return ''
 winners=cnt.most_common()
 if len(winners)>1 and winners[1][1]==winners[0][1]:return ''
 return winners[0][0]
def counts(q):
 return ' / '.join(k+' '+str(n) for k,n in q.most_common())
pool=[];sums=[];deficits=[];bases=[]
for mode,form in [('index','whole'),('trial','whole'),('index','expanded'),('index','tagged')]:
 ref=defaultdict(Counter)
 for a in cases('early',mode,form):
    if a['place']=='inner':
        for b in (a['base'],''):ref[b][a['lastcode']]+=1
 for z in ('early','pools','late','leaf'):
    rs=list(cases(z,mode,form))
    allbase=defaultdict(Counter);byleaf=defaultdict(Counter)
    for r in rs:
        if r['place']=='inner':
            allbase[r['base']][r['lastcode']]+=1
            byleaf[f.block[r['scan']],r['base']][r['lastcode']]+=1
    meta=dict(zone=z,mode=mode,form=form)
    for near in ('G87','G57'):
        sumsbase=Counter()
        for r in rs:
            if r['place']=='last' and r['near']==near:sumsbase[r['base']]+=1
        found=Counter();expected=Counter();n=0
        for r in rs:
            base=allbase[r['base']]
            if r['near']!=near or r['place']!='last' or not base:continue
            n+=1;found[r['lastcode']]+=1
            for k,v in base.items():expected[k]+=v/sum(base.values())
        for code in ('G799','G54','G63','G75','G87','G13.1','G13.2','G9','other'):
            vv=('G799','G54','G63','G75','G87','G13.1','G13.2','G9')
            obs=found[code] if code!='other' else n-sum(found[g] for g in vv)
            ex=expected[code] if code!='other' else n-sum(expected[g] for g in vv)
            deficits.append(dict(**meta,near=near,ending=code,n=n,actual=obs,expected=round(ex,2),difference=round(obs-ex,2)))
        for b,num in sumsbase.most_common():
            bases.append(dict(**meta,near=near,base=b,edge=num,edge_forms=counts(Counter(a['lastcode'] for a in rs if a['base']==b and a['place']=='last')),inside=counts(allbase[b])))
    hh=list(matched(meta,rs));idx={a['first']:a for a in rs}
    for ending in ('G799','G63','G54'):
        q=defaultdict(Counter);loc=defaultdict(list)
        for t in hh:
            if t['end']==ending and t['near'] in ('G57','G87'):
                q[t['on_edge']][t['inner']]+=1;loc[t['on_edge']].append(t['inside'])
        result=[]
        for i,cts in q.items():
            r=idx[i];base=r['base'];answer=next(iter(cts)) if len(cts)==1 else ''
            rule='G54' if r['near']=='G87' else 'G63'
            others=allbase[base]-byleaf[f.block[r['scan']],base]
            guesses=dict(main=rule,always54='G54',always63='G63',prior_mode=vote(ref['']),early_base=vote(ref[base]),other_leaf=vote(others))
            rec=dict(**meta,end=ending,first=i,near=r['near'],base=base,prior=r['prior'],results=counts(cts),examples=' '.join(map(str,loc[i])),single=answer,**guesses)
            result.append(rec);pool.append(rec)
        for near in ('*','G87','G57'):
            ss=[r for r in result if near=='*' or r['near']==near]
            sums.append(dict(**meta,end=ending,near=near,sources=sum(r['place']=='last' and r['lastcode']==ending and r['prior']!='' and r['near'] in (('G57','G87') if near=='*' else (near,)) for r in rs),matched=len(ss),unique=sum(bool(r['single']) for r in ss),**{k:sum(r['single']==r[k] and r[k]!='' for r in ss) for k in ('main','always54','always63','prior_mode','early_base','other_leaf')},all_in_pair=sum(set(q[r['first']])<={'G54','G63'} for r in ss),observed=sum(r['main'] in q[r['first']] for r in ss)))
for n,r in [('predictions',pool),('scores',sums),('deficits',deficits),('bases',bases)]:c.save(d/(n+'.tsv'),r)

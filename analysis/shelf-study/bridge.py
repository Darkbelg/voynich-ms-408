"""Reconcile vessel placements and compare every ingredient row with every herbal line."""
from corpus import *
from labels import assigned,center,rect
import gzip
out=D/'results'
def audit(rr):
    vessels=[v for f in ['vessels.tsv','vessels-late.tsv'] for v in read(D/f) if v['confidence']=='high' and v['object'].startswith('V')]
    for x in assigned(rr):
        dx,dy=center(rect(x['box']))
        for v in vessels:
            if x['scan']!=int(v['scan']): continue
            l,t,r,b=rect(v['label_box'])
            if l<=dx<=r and t<=dy<=b:
                assert x['assigned']!='vessel' or v['object']==x['object']
                if x['assigned']!='vessel':x['alt']=x['object']
                x['assigned']='vessel';x['object']=v['object'];break
        if x['scan']==180 and x['row']==115:x['assigned']='edge';x['object']='103r'
        yield x
def main():
    rr=load(True)
    rows=list(audit(rr))
    print(Counter(x['assigned'] for x in rows))
    table(out/'placements.tsv',rows)
    ans=[];hits=[]
    for n in sorted(set(len(x['actual'].split()) for x in rows)):
        bins=defaultdict(list)
        for x in rows:
            t=tuple(x['actual'].split())
            if len(t)!=n or t.count('?')>1 or x['tentative'] or x['assigned']=='edge':continue
            u=tuple(map(norm,t))
            key=x['first']
            for i in range(n):
                if '?' not in u or u[i]=='?':bins[i,u[:i]+u[i+1:]].append((key,t,u))
            if n==1:bins[-1,u].append((key,t,u))
        if not bins:continue
        for r in rr:
            if not (r.s in herbs and r.k=='line'):continue
            for j in range(len(r.m)-n+1):
                k=j+n
                if not ok(r,j,k):continue
                b=r.base[j:k];a=r.strict[j:k]
                seen=set()
                for i in (range(n) if n>1 else [-1]):
                    for key,t,u in bins.get((i,b[:i]+b[i+1:] if i>=0 else b),()):
                        if key in seen:continue
                        seen.add(key)
                        diff=[p+1 for p in range(n) if t[p]!=a[p]]
                        kind='open' if '?' in t else 'known'
                        hit=dict(source=key,kind_source=kind,strict_diff=','.join(map(str,diff)),base_diff=(i+1 if u!=b else ''),**r.at(j,k))
                        hits.append(hit)
    with gzip.open(out/'plant-hits.tsv.gz','wt') as f:
        w=csv.DictWriter(f,fieldnames=hits[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(hits)
    freq=defaultdict(list)
    for x in hits:freq[x['source']].append(x)
    for x in rows:
        t=x['actual'].split()
        status='edge' if x['assigned']=='edge' else 'tentative' if x['tentative'] else 'multiple open' if t.count('?')>1 else 'open' if '?' in t else 'known'
        matches=freq[x['first']]
        direct=[z for z in matches if not z['strict_diff']]
        ans.append(dict(scan=x['scan'],row=x['row'],first=x['first'],object=x['object'],attachment=x['assigned'],status=status,length=len(t),exact=len(direct),pages=len(set(z['scan'] for z in direct)),group=sum(bool(z['group']) for z in direct),trial=sum(z['trial'] for z in direct),both=sum(bool(z['group']) and z['trial'] for z in direct),one_extra=sum(z['strict_diff'].isdigit() for z in matches),pooled=sum(not z['base_diff'] for z in matches),pooled_extra=sum(bool(z['base_diff']) for z in matches),page_numbers=','.join(map(str,sorted(set(z['scan'] for z in direct))))))
    table(out/'plant-summary.tsv',ans)
    stats=[]
    for mode in ['all','apart','close','vessel']:
        for cutoff in [1,4,6,7,8]:
            s=[x for x in ans if x['status']=='known' and x['length']>=cutoff and (mode=='all' or mode=='apart' and x['attachment']!='vessel' or mode==x['attachment'])]
            m=lambda *keys:sum(any(x[k] for k in keys) for x in s)
            stats.append(dict(mode=mode,min_length=cutoff,sources=len(s),exact=m('exact'),group=m('group'),trial=m('trial'),both=m('both'),up_to_one=m('exact','one_extra'),pooled=m('pooled'),pooled_up_to_one=m('pooled','pooled_extra')))
    table(out/'plant-totals.tsv',stats)
    pairs={('F094','H134'),('F120','H083'),('F203','H072'),('F204','H001')}
    for e in read(D/'evidence.tsv'):
        pairs.update((a,b) for a in e['yale'].split() if a.startswith('F') for b in e['yale'].split() if b.startswith('H'))
    for i in ('F203','F204','F120','F094'):
        pairs.update((i,h) for h in ('H001','H004','H072'))
    tab=[]
    for f,h in sorted(pairs):
        l=[x for x in rows if x['object']==f]
        for x in l or [None]:
            a=[v for v in freq[x['first']] if v['scan']==artbox(h)[0]] if x else []
            tab.append(dict(fragment=f,plant=h,attachment=x['assigned'] if x else 'no assigned row',first=x['first'] if x else '',unknown=x['actual'].count('?') if x else '-',exact=sum(not v['strict_diff'] for v in a),one_extra=sum(v['strict_diff'].isdigit() for v in a),pooled=sum(not v['base_diff'] for v in a),pooled_extra=sum(bool(v['base_diff']) for v in a),locations=' '.join(str(v['first']) for v in a)))
    table(out/'pair-tests.tsv',tab)
    print(len(hits),len(pairs))
if __name__=='__main__':main()

"""Explore the next site with and without a wide gap before the double loop."""
from .select import OUT,table,write
from collections import defaultdict, Counter
def main():
    z=list(table(OUT/'transfer.tsv'))
    totals=[]
    for sample in ['all','reserve']:
        for group in ['five','cups','other']:
            for tail in ('0','1'):
                data=[t for t in z if t['tail']==tail and (sample=='all' or t['sample']==sample) and
                      (int(t['size'])>=2 if group=='cups' else t['size']==('5' if group=='five' else '0'))]
                for category in ('all','close','middle','wide'):
                    selected=[t for t in data if category=='all' or category==('close' if int(t['gap'])<=6 else 'wide' if int(t['gap'])>=20 else 'middle')]
                    known=[t for t in selected if t['after_loop']]
                    totals.append(dict(sample=sample,group=group,tail=tail,gap=category,scans=len({t['scan'] for t in selected}),
                       total=len(selected),known=len(known),pocket=sum(t['after_loop']=='75' for t in known),
                       arch=sum(t['after_loop'].split()[0]=='57' for t in known)))
    write(OUT/'follow.tsv',totals)
    rows=[]
    for n in (0,1,2):
        matches=defaultdict(list)
        for t in z:
            if t['tail']!='1' or not t['after_loop'] or not all(t['extra'].split('|')[:n]):continue
            key=t['scan'],tuple(t['extra'].split('|')[:n])
            matches[key].append(t)
        for (scan,key),items in matches.items():
            short=[t for t in items if int(t['gap'])<=6]
            wide=[t for t in items if int(t['gap'])>=20]
            if not short or not wide:continue
            def prop(a,code):
                return sum(t['after_loop'].split()[0]==code for t in a)/len(a)
            rows.append(dict(extra=n,sample=items[0]['sample'],scan=scan,context='|'.join(key),close=len(short),wide=len(wide),
                arch_gain=prop(wide,'57')-prop(short,'57'),pocket_gain=prop(wide,'75')-prop(short,'75'),
                short_ids=' '.join(t['loop'] for t in short),wide_ids=' '.join(t['loop'] for t in wide)))
    write(OUT/'within.tsv',rows)
    for n in (0,1,2):
        for s in ('dev','reserve'):
            q=[r for r in rows if r['extra']==n and r['sample']==s]
            print(n,s,len(q),len({t['scan'] for t in q}),sum(t['close'] for t in q),sum(t['wide'] for t in q),Counter((t['arch_gain']>0)-(t['arch_gain']<0) for t in q),sum(t['arch_gain'] for t in q)/(len(q) or 1))
if __name__=='__main__':main()

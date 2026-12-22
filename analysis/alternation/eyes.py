"""Align independent inventories. Counts do not depend on a book match."""
from corpus import *
COLOUR=[115,116,159,161,175,176]
def link(v):
    return '?' if v=='?' else 'yes' if v in ('linked','raised') else 'no'
def agree(a,b,field):
    v=a.get(field,'?')
    return v if v==b.get(field) else '?'
def align(n):
    def records(s):
        data=list(read(READ/f'{n}{s}.tsv'))
        for i,a in enumerate(data):
            a['line']=i+2
            a['bridge']=link(a['following'])
            a['plain']='?' if a['following']=='?' else ('yes' if a['following']=='linked' else 'no')
            a['multiple']='yes' if a['following'] in ('linked','raised','separate') else 'no'
        return data
    A,B=records('a'),records('b')
    edges=[]
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            dx=int(a['x'])-int(b['x']);dy=int(a['y'])-int(b['y'])
            if max(abs(dx),abs(dy))<=25:edges.append((dx*dx+dy*dy,i,j))
    ax={};bx={}
    for _,i,j in sorted(edges):
        if i not in ax and j not in bx:ax[i]=j;bx[j]=i
    items=[(a,B[ax[i]] if i in ax else {}) for i,a in enumerate(A)]+[({},b) for j,b in enumerate(B) if j not in bx]
    for a,b in items:
        yield dict(scan=n,folio=FACES[n]['yale_label'],paired=int(bool(a and b)),
            **{s+'_'+k:v.get(k,'') for s,v in [('a',a),('b',b)] for k in A[0]},
            **{k:agree(a,b,k) for k in ('shafts','cross','bridge','plain','multiple','following','gap')})
def inventory():
    data=[d for n in COLOUR for d in align(n)]
    save(OUT/'passages.tsv',data)
    rows=[]
    for s in ['a_','b_','']:
        for k in ['plain','bridge','multiple','tight']:
            for t in ['1','2']:
                part=[d for d in data if d[s+'shafts']==t and d[s+'cross']=='no' and
                    (k!='multiple' or d[s+'multiple']=='yes') and (k!='tight' or d[s+'gap']=='tight')]
                key=s+('plain' if k=='plain' else 'bridge')
                hits=[d for d in part if d[key]=='yes']
                n=len(part)-sum(d[key]=='?' for d in part)
                rows.append(dict(reader=s.strip('_') or 'joint',criterion=k,shafts=t,linked=len(hits),known=n,uncertain=len(part)-n,
                                 scans=' '.join(map(str,sorted(set(d['scan'] for d in hits))))))
    save(OUT/'passage-counts.tsv',rows)
    matched=[d for d in data if d['paired']]
    print('inventories',len(data),'paired',len(matched),'agreement within paired')
    for key in ['shafts','cross','bridge','following']:
        print(key,Counter(d[key] for d in matched))
def masked():
    def side(s):
        data=[d for part in s for d in read(READ/f'low-{part}.tsv')]
        lookup={(d['panel'],d['tile']):d for d in data}
        assert len(data)==len(lookup)==85
        return lookup
    A=side('ac');B=side('bd')
    data=[]
    for d in read(ROOT/'design/strip-key.tsv'):
        key=d['panel'],d['tile']
        a=A[key];b=B[key]
        count=agree(a,b,'count');bar=agree(a,b,'bar')
        def check(value,ref):return '?' if value=='?' else 'yes' if value==ref else 'no'
        data.append(dict(**d,**{s+'_'+k:v[k] for s,v in [('a',a),('b',b)] for k in ['count','alternative','bar','observation']},
                          count=count,bar=bar,correct_count=check(count,d['cups']),correct_bar=check(bar,['no','yes'][int(d['linked'])]),
                          firm=int(a['alternative']==b['alternative']=='-' and count!='?')))
    save(OUT/'masked.tsv',data)
    base=[d for d in data if d['sample']!='example']
    for k in ['count','bar','correct_count','correct_bar','firm']:
        print(k,Counter(d[k] for d in base))
    print('joint both',Counter((d['correct_count'],d['correct_bar']) for d in base))
    for k in ['G7','G3']:
        for c in ['2','3']:
            print(k,c,Counter((d['linked'],d['correct_count'],d['correct_bar']) for d in base if d['code']==k and d['cups']==c))
if __name__=='__main__':
    run(['sha256sum','-c','--quiet','design/eyes.sha256','design/second.sha256'])
    inventory()
    masked()

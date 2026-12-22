"""Run from 06-challenge after plants/recurrence.py and local/check.py."""
import re,csv
from collections import Counter
with open('plants/pages.csv') as f: pages=list(csv.DictReader(f))
data={}
for edition in ('ZL3b','IT2a'):
    use={int(n) for row in pages if row['edition']==edition for n in row['file_lines'].split()}
    data[edition]={}
    with open('../../../handoff/sources/'+edition+'-n.txt') as f:
        for i,s in enumerate(f,1):
            if i not in use or 'P0>' not in s: continue
            locus=s[1:s.index(',')]
            body=s.split('>',1)[1].strip().replace('<%>','').replace('<$>','')
            if re.fullmatch('[a-z.,]+',body):
                data[edition][locus]=body
z,t=data.values()
def join(s): return re.sub('[.,]','',s)
loci=sorted(k for k in z.keys()&t.keys() if join(z[k])==join(t[k]))
print('herbal P0 identical unspaced clean lines',len(loci))
positions=[]
for edition in data:
    c=Counter()
    eligible={}
    for k in loci:
        groups=data[edition][k].split('.')
        pos=len(join(groups[0]))
        for prev,next_ in zip(groups,groups[1:]):
            pos+=len(join(next_))
            if not prev.isalpha() or not next_.isalpha():continue
            prediction='aiin' if prev[-1] in 'rs' else 'daiin'
            c['opportunities']+=1
            if next_ in ('aiin','daiin'):
                c[next_]+=1
                eligible[k,pos]=next_
                c['correct']+=int(prediction==next_)
            if k=='f35v.12': print(edition,k,pos,prev,next_,prediction)
    print(edition,c)
    positions.append(eligible)
a,b=positions
print('ZL only, IT only, shared, disagreements',len(a.keys()-b.keys()),len(b.keys()-a.keys()),len(a.keys()&b.keys()),[p for p in a.keys()&b.keys() if a[p]!=b[p]])
# Re-admit two labels with composite leading comments. Keep the full label and check in each P0 line.
with open('local/inputs.tsv') as f: raw=list(csv.DictReader(f, delimiter='\t'))
for locus in ('f100r.16','f100r.18'):
    for edition in data:
        label,=[r['raw'] for r in raw if r['edition']==edition and r['locus']==locus]
        word=re.sub('^<![^>]+>','',label)
        print(edition,locus,label)
        for mode,pattern in [('strict',word),('optional','[.,]*'.join(word))]:
            print(mode, [r['locus'] for r in raw if r['edition']==edition and r['kind']=='P0' and re.search('(?:^|[.,])'+pattern+'(?:[.,]|$)',r['raw'].replace('<%>','').replace('<$>',''))])

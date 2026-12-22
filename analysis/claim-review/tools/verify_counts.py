import re,csv,collections
t=open('PLANTS.md').read()
w=t[t.index('## Working names'):t.index('## Repeated and broader')]
rep=t[t.index('## Repeated and broader'):t.index('## Open drawings by batch')]
op=t[t.index('## Open drawings by batch'):]
names=re.findall(r'^(\d+)\. \*\*(.+?)\*\*',w,re.M)
print('names',len(names),names[0],names[-1])
prim=re.findall(r'^\d+\. .*?compare/([HF]\d{3})/',w,re.M); print('primary',len(prim),len(set(prim)))
r=re.findall(r'^\* .*?compare/([HF]\d{3})',rep,re.M); print('repeats',len(r),r)
ass=set(prim)|set(r)|{'F203','F204'}
print('assigned',len(ass),'H',sum(a[0]=='H' for a in ass),'F',sum(a[0]=='F' for a in ass))
conf=collections.Counter(re.findall(r'\*\*(high|moderate)\*\*',w+rep)); print(conf)
v=list(csv.DictReader(open('analysis/herbal-index/voynich.tsv'),delimiter='\t'))
ids=[x['id'] for x in v]; print('index',len(ids),len(set(ids)),'H',sum(i[0]=='H' for i in ids),'F',sum(i[0]=='F' for i in ids),'scans',len({x['scan'] for x in v}))
F={int(i[1:]) for i in ids if i[0]=='F'}; print('F gaps',sorted(set(range(1,max(F)+1))-F),'max',max(F))
openids=set(re.findall(r'\b([HF]\d{3})\b',op))
first=set(re.findall(r'^\* \[[^\]]*?· ([HF]\d{3})\]',op,re.M))
print('mentioned in open',len(openids),'itemised',len(first))
missing=set(ids)-ass-openids; print('unaccounted',sorted(missing)); print('assigned but itemised open',sorted(ass&first))
print('unknown ids',sorted((ass|openids)-set(ids)))

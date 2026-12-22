import csv, collections, re, sys
VIS='./analysis/dictionary/10-review/visual/symbols'
rows=list(csv.DictReader(open(VIS+'/words.tsv'),delimiter='\t'))
print('rows',len(rows))
st=collections.Counter(r['status'] for r in rows); print(st)
rot=collections.Counter((r['status'],r['rotation']) for r in rows); print(rot)
pat=collections.Counter()
ex={}
for r in rows:
    for t in r['ascii'].split():
        p=re.sub(r'[!#$%&*:]','X',t)
        pat[p]+=1; ex.setdefault(p,(t,r['word'],r['status']))
for p,c in pat.most_common(60): print(repr(p),c,ex[p])
# any ascii with spaces inside brackets?
br=[r['ascii'] for r in rows if r['ascii'].count('[')!=r['ascii'].count(']')]
print('unbalanced',len(br),br[:5])
inb=[r['ascii'] for r in rows if re.search(r'\[[^\]]* [^\]]*\]',r['ascii'])]
print('space inside bracket',len(inb),inb[:5])
# compare symbols length vs tokens
mism=0
for r in rows:
    if len(r['ascii'].split())!=len(re.sub(r'\[[^\]]*\]','B',r['symbols']).replace('~','')): mism+=1
print('symbols/ascii token count mismatch',mism)
print(collections.Counter(r['before'] for r in rows)); print(collections.Counter(r['after'] for r in rows))

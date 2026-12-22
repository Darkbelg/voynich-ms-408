from views import *
assert hashlib.sha256((H/'first.tsv').read_bytes()).hexdigest()==(H/'first.sha256').read_text().split()[0]
p=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def load(name):
    with open(p/(name+'.tsv')) as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if int(r.get('scan','6')) in sources]
book=load('locations')
words=load('words')
held=load('held')
key=load('key')
a=[]
for ref,word in zip(['A','B','C','D','E1','E2','C comparison'],['600104','4300208','4302006','4900602','17801605','17801606','4301806']):
    w=next(u for u in words if u['word']==word)
    left,right=map(int,[w['box'].split()[0],w['box'].split()[2]])
    same=[r for r in words if r['scan']==w['scan'] and r['segment']==w['segment']]
    i=same.index(w)
    xleft=left-int(same[i-1]['box'].split()[2]) if i else ''
    xright=int(same[i+1]['box'].split()[0])-right if i+1<len(same) else ''
    print(ref,word,w['before'],xleft,xright,w['after'])
    for b in [r for r in book if r['word']==word]:
        assert b['code'] in {q['code'] for q in key} or b['ink'] in {q['ink'] for q in held}
        a.append(dict(target=ref,**b,before=w['before'],left_gap=xleft,right_gap=xright,after=w['after']))
with open(H/'book.tsv','w') as f:
    out=csv.DictWriter(f,fieldnames=a[0].keys(),delimiter='\t',lineterminator='\n')
    out.writeheader()
    out.writerows(a)

import csv,random
r=random.Random(652)
keys=list(csv.DictReader(open('key.csv')))
assign=['AB','AC','AD','BC','BD','CD']*4
r.shuffle(assign)
p={a:[] for a in 'ABCD'}
for row in open('options.txt'):
    i,b,c,d=row.split()
    k,=[x for x in keys if x['set']==i]
    present=assign.pop() if int(i)>0 else ''
    for a in p:
        options=[b,c,k['genus'] if a in present else d]
        r.shuffle(options)
        p[a].append(' '.join([k['card']]+options))
assert not assign
for a in p:
    r.shuffle(p[a])
    open(a+'.txt','w').write('\n'.join(p[a])+'\n')

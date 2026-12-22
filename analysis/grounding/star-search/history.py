from corpus import *
def sequence_file(path):
    d=defaultdict(str)
    with path.open() as f:
        for m in csv.reader(f,delimiter='\t'):d[int(m[1])]+= ('?' if m[6]=='1' else m[5])
    return d
def find(d):
    lookup=defaultdict(set)
    for r in words:
        if not r['skip'] and '?' not in d[r['w']]:lookup[d[r['w']]].add(r['w'])
    forms={t:''.join(d[w] for w in ws) for t,ws in sites.items() if ws}
    return forms,{t:{w for w in lookup[k] if index[w]['n']!=index[sites[t][0]]['n']} for t,k in forms.items()}
if __name__=='__main__':
    old=sequence_file(root/'../frequency/projection.tmp')
    new=sequence_file(root/'book.tsv.tmp')
    a,x=find(old);b,y=find(new)
    print('changes at source',[(t,a[t],b[t]) for t in a if a[t]!=b[t]])
    print('changed since 15:05',Counter(index[w]['n'] for w in index if new[w]!=index[w]['k']))
    print('any match changes')
    for t in x:
        if bool(x[t])!=bool(y[t]) or t.startswith(('S','R')) and x[t]!=y[t]:
            print(t,a[t],b[t],len(x[t]),len(y[t]),[(w,old[w],new[w]) for w in list(x[t]^y[t])[:4]])
    changes=[dict(run=w,panel=r['p'],section=r['sec'],before=old[w],after=new[w],original_box=r['box']) for w,r in index.items() if old[w]!=new[w]]
    save('changes.tsv',changes)

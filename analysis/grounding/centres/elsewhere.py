from rings import *
pats=['▲■◆▲◈','▲■✦▼▼▷▲■◆▲◈','▲■●▲◈✦◈']
def save(name,rs):
    with open(here/name,'w') as f:
        out=csv.DictWriter(f,fieldnames=rs[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(rs)
def clean(ms):
    return ''.join(m[5] if m[6]=='0' and m[11]=='0' else '?' for m in ms)
if __name__=='__main__':
    data=collections.defaultdict(list)
    for row in subprocess.check_output(['node',str(here.parent/'display.cjs'),*map(str,range(1,214))],text=True).splitlines():
        m=row.split('\t')
        data[int(m[1])].append(m)
    hits=[]
    byseg=collections.defaultdict(list)
    for r in rows(here/'../../dictionary/10-review/visual/symbols/words.tsv'):
        w=int(r['word'])
        if r['span'] or r['features'] or int(r['segment'])>=900 or not data[w]:continue
        n=int(r['scan'])
        ms=data[w]
        byseg[n,int(r['segment'])]+=ms
        for t in pats:
            text=clean(ms)
            if t not in text:continue
            hit=dict(pattern=t,signs=text,whole=int(text==t),scan=n,folio=r['folio'],run=w,segment=r['segment'],gaps=r['before']+' '+r['after'],box=r['box'],rotation=r['rotation'],ink=' '.join(m[2] for m in ms))
            hits.append(hit)
    save('outside.tsv',hits)
    for pat in pats:
        print(pat,'whole',sum(r['whole'] for r in hits if r['pattern']==pat),'including embedded',sum(r['pattern']==pat for r in hits))
        print('within segment ignoring spaces',[(n,s) for (n,s),ms in byseg.items() if pat in clean(ms)][:26])
    for r in hits:
        if r['whole'] and r['pattern']==pats[0]:print(*r.values())

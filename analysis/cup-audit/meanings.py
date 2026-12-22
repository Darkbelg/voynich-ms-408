"""Recalculate the predictions in design/tests.md on the current edition."""
from corpus import *
tall={'G3','G4','G6','G7'}
def on_page(n,stage):return (n<195)==(stage=='earlier')
def run():
    totals=[];exact=[];inside=[];positions=[];gaps=[];intervals=[];tails=[];vary=[];examples=[]
    raw=read('../readings-g7/results/inscriptions.tsv')
    oldlabels=[w for w in raw if w['kind']=='drug' and w['before']=='start' and w['after']=='end']
    assert len({w['run'] for w in oldlabels})==len(oldlabels)
    for ed in ['pre','guided','live','strict','collapsed']:
        runs,lines=corpus(ed)
        def norm(seq):return collapse(seq) if ed=='collapsed' else seq
        bank=defaultdict(list)
        for w in oldlabels:
            ms=runs[int(w['scan']),int(w['run'])]
            seq=codes(ms)
            if '?' not in seq and 4<=len(seq)<=9:bank[norm(seq)].append(w)
        maximum=max(map(len,bank))
        root=norm(codes(runs[162,16231001]))
        print(ed,'label locations',sum(map(len,bank.values())),len(bank),'unique',shown(root))
        for stage in ['earlier','later']:
            sample={k:lines[k] for k,d in stars.items() if on_page(k[0],stage) and d['eligible']=='1'}
            base={'edition':ed,'stage':stage}
            for star in [1,0]:
                group={k:ms for k,ms in sample.items() if int(stars[k]['star'])==star}
                for label in ('G7','other','G3','tall'):
                    subset={k:ms for k,ms in group.items() if (ms[0].c=='G7' if label=='G7' else ms[0].c!='G7' if label=='other' else ms[0].c in tall if label=='tall' else ms[0].c=='G3')}
                    positions.append(dict(**base,star=star,initial=label,starts=len(subset),total=len(group),
                        scans=len({n for n,i in subset}),leaves=len({folds[n] for n,i in subset})))
                    for shift in (0,1):
                        hits=set();labels=set();root_hits=set();matched=[]
                        for (n,i),ms in subset.items():
                            after=ms[1+shift:];y=()
                            for j,m in enumerate(after):
                                y+=norm((m.c,))
                                if len(y)>maximum or '?' in y:break
                                if y not in bank:continue
                                hits.add((n,i))
                                if y==root:root_hits.add((n,i))
                                labels.add(y)
                                for src in bank[y]:
                                    matched.append(folds[int(src['scan'])])
                                    if label in ('G7','other'):
                                        exact.append(dict(**base,star=star,scan=n,line=i,initial=ms[0].c,shift=shift,
                                            initial_ink=ms[0].ref,hit_ink=' '.join(x.ref for x in after[:j+1]),guides=shown(codes(after[:j+1])),
                                            source_scan=src['scan'],source_run=src['run'],source_ink=' '.join(x.ref for x in runs[int(src['scan']),int(src['run'])]),
                                            source_label=src['label'],root=int(y==root)))
                        totals.append(dict(**base,star=star,initial=label,offset=1+shift,rows=len(subset),hits=len(hits),
                            hit_leaves=len({folds[n] for n,i in hits}),distinct_labels=len(labels),source_leaves=len(set(matched)),root_hits=len(root_hits)))
                        if star and label in ('G7','other') and ed=='live':print(stage,label,1+shift,len(hits),len(subset))
                for g in ('G7','G3'):
                    inner=[m.c for ms in group.values() for m in ms[1:] if m.c!='?']
                    inside.append(dict(**base,star=star,code=g,interior=inner.count(g),readable=len(inner)))
                    pairs=[(n,i,m,ms[j-1]) for (n,i),ms in group.items() for j,m in enumerate(ms) if j>0 and m.c==g and ms[j-1].c!='?']
                    for threshold in (15,25):
                        far=[(n,i,m) for n,i,m,prev in pairs if m.l-prev.r>=threshold]
                        gaps.append(dict(**base,star=star,code=g,gap=threshold,eligible=len(pairs),separated=len(far),leaves=len({folds[n] for n,i,m in far})))
            rowgroups=defaultdict(list)
            for d in read('../blocks/tests/stars.tsv'):
                n=int(d['scan'])
                if on_page(n,stage):rowgroups[n].append(int(d['row']))
            for n,ids in rowgroups.items():
                for lo,hi in zip(ids,ids[1:]):
                    if lo<=0 or hi<=lo or not all((n,j) in sample for j in range(lo,hi+1)):continue
                    ms=lines[n,lo];nfirst=codes(ms).count('G7')
                    allmarks=[m for i in range(lo,hi) for m in lines[n,i]]
                    intervals.append(dict(**base,scan=n,first=lo,stop=hi,ink=ms[0].ref,opens=int(ms[0].c=='G7'),first_row=nfirst,
                        all=codes(allmarks).count('G7'),unresolved=codes(allmarks).count('?')))
            # Learn continuation sets on distinct leaf components only.
            refs=defaultdict(list);events=[]
            for (n,i),ms in sample.items():
                for j,m in enumerate(ms[:-4]):
                    if m.c not in ('G3','G7'):continue
                    y=codes(ms[j+1:j+5])
                    if '?' in y:continue
                    y=norm(y)
                    zone='inside' if j else 'opening' if stars[n,i]['star']=='1' else 'continuation'
                    refs[m.c,y].append((n,i,j))
                    events.append((n,i,j,m.c,y,zone))
            zones=['opening','continuation','inside']
            for g,h in [('G7','G3'),('G3','G7')]:
                for z in zones:
                    eligible=[e for e in events if e[3]==g and e[5]==z]
                    both=[];control=[]
                    for n,i,j,_,y,_ in eligible:
                        if any(folds[m]!=folds[n] for m,_,_ in refs[g,y]):control.append(y)
                        other=[t for t in refs[h,y] if folds[t[0]]!=folds[n]]
                        if not other:continue
                        both.append(y)
                        if ed=='live' and g=='G7':
                            m,k,q=other[0]
                            examples.append(dict(**base,zone=z,scan=n,line=i,position=j+1,ink=lines[n,i][j].ref,
                                tail=shown(y),other_scan=m,other_line=k,other_position=q+1,other_ink=lines[m,k][q].ref))
                    tails.append(dict(**base,code=g,zone=z,n=len(eligible),same_elsewhere=len(control),opposite_elsewhere=len(both),distinct=len(set(both))))
            # Compare the same continuation after a line-initial and a non-initial shaft.
            # Sum within-tail pairs, retaining how many distinct continuations contributed.
            for z1,z2 in [('opening','inside'),('opening','continuation'),('continuation','inside')]:
                tab=defaultdict(Counter)
                for n,i,j,g,y,z in events:tab[y][z,g]+=1
                opposite=[];reverse=[]
                for y,a in tab.items():
                    opposite.append(a[z1,'G7']*a[z2,'G3'])
                    reverse.append(a[z1,'G3']*a[z2,'G7'])
                vary.append(dict(**base,earlier_position=z1,later_position=z2,forward_pairs=sum(opposite),reverse_pairs=sum(reverse),
                    tails_forward=sum(x>y for x,y in zip(opposite,reverse)),tails_reverse=sum(x<y for x,y in zip(opposite,reverse)),
                    tied_nonzero=sum(x==y and x>0 for x,y in zip(opposite,reverse))))
    for file,data in [('labels',totals),('matches',exact),('position',positions),('interior',inside),('gaps',gaps),('intervals',intervals),
                      ('tails',tails),('contrasts',vary),('examples',examples)]:
        save('results/g7-'+file+'.tsv',data)
    for stage in ['earlier','later']:
        x=[d for d in intervals if d['edition']=='live' and d['stage']==stage]
        print('intervals',stage,len(x),sum(d['opens'] for d in x),sum(d['opens'] and d['all']==1 for d in x))
if __name__=='__main__':run()

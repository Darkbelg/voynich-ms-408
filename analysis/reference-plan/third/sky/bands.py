"""Exploratory follow-up. Run as the last step of check.py."""
def analyse():
    data=defaultdict(list)
    twos=defaultdict(list)
    target=fine([17603004])
    obs=[]
    for r in table(A/'translation/paired_labels/blocks.tsv'):
        if int(r['scan']) not in scans:continue
        vs=r['vessel']
        panel=r['panel']
        ws=list(map(int,r['words'].split()))
        assert all(w in marks for w in ws)
        data[panel].append((vs,ws))
        for i,w in enumerate(ws):
            if base([w])==base([17603004]):
                x,y,a,b=box([w])
                prev=box([ws[i-1]])[2] if i>0 else None
                nxt=box([ws[i+1]])[0] if i+1<len(ws) else None
                g=[n['box'][0]-m['box'][2] for m,n in zip(marks[w],marks[w][1:])]
                obs.append((vs,panel,r['line'],i+1,len(ws),int(fine([w])==target),w,ids([w]),join(box([w])),x-prev if prev else '',join(g),nxt-a if nxt else ''))
            if i+1<len(ws) and valid(ws[i:i+2]) and words[ws[i+1]]['segment']==words[w]['segment']:
                twos[base(ws[i:i+2]),cuts(ws[i:i+2])].append((vs,panel,int(r['scan']),tuple(ws[i:i+2])))
    save('bands.tsv','vessel panel row index runs same_details word ink box gap_before gaps_inside gap_after',obs)
    same=[]
    for (seq,lengths),dest in twos.items():
        for d,e in combinations(dest,2):
            if d[2]==e[2]:continue
            same.append((len(seq),join(lengths),d[0],e[0],join(d[3]),join(e[3]),int(fine(d[3])==fine(e[3])),int(firm(d[3]) and firm(e[3]))))
    save('duplicated.tsv','n lengths first second wordsA wordsB variants firm',sorted(same,reverse=True))
    print('twos',sum(map(len,twos.values())),len(twos),len(same),sum(int(t[0]>=9) for t in same))
    report=[]
    for strict in (1,0):
        rng=random.Random(408)
        for panel,entries in data.items():
            # Keep each row's opening and ending, cycle only the internal runs.
            rows=[]
            for vs,ws in entries:
                byid={w:(fine([w]) if strict else base([w])) for w in ws if valid([w]) and len(marks[w])>=3}
                rows.append((vs,[(i+2,byid[w],w) for i,w in enumerate(ws[1:-1]) if w in byid],len(ws)-2))
            def simultaneous(draw=False):
                count=defaultdict(list)
                for vs,items,n in rows:
                    a=rng.randrange(n) if draw and n>0 else 0
                    for i,form,w in items:count[(i-2+a)%n+2,form].append((vs,w))
                return max(((len({v for v,w in items}),len(items),pos,join(w for v,w in items)) for (pos,f),items in count.items()),default=(0,0,0,''))
            observed=simultaneous()
            draws=9999 if len({v for v,ws in entries})>=4 else 0
            high=0
            high5=0
            for t in range(draws):
                result=simultaneous(True)
                high+=result[:2]>=observed[:2]
                high5+=result[:2]>=(4,5)
            report.append((strict,panel,len({v for v,ws in entries}),len(entries),*observed,high if draws else '',high5 if draws else ''))
    save('columns.tsv','strict panel bands rows covered hits position words cycles_ge_observed_of_9999 cycles_ge_4and5_of_9999',report)
analyse()

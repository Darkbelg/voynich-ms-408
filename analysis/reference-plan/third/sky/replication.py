"""Descriptive comparisons prompted by the V16 and V25 pair."""
def check():
    samples={'A':[16300902,16300903],'B':[16300913,16300914],'control':[16200801,16200802]}
    forms={base(ws):sample for sample,ws in samples.items()}
    results=[]
    for (n,seg),ws in segments.items():
        series=collect(ws)
        seq=tuple(m['code'] if m['good'] else None for m in series)
        for size in {8,9,13}:
            for i in range(len(seq)-size+1):
                sample=forms.get(seq[i:i+size])
                if sample is None:continue
                selected=series[i:i+size]
                one=selected[0]
                last=selected[-1]
                whole=one==marks[one['word']][0] and last==marks[last['word']][-1]
                runs=list(dict.fromkeys(m['word'] for m in selected))
                div=whole and cuts(runs)==cuts(samples[sample])
                results.append((sample,n,seg,one['id'],last['id'],int(whole),int(div),join(runs),join(m.get('variant') or '-' for m in selected),join(box(runs))))
    save('span.tsv','sample scan segment first last whole divisions runs variant enclosing_box',results)
    print('spans',Counter((r[0],r[5],r[6]) for r in results))
    rows=defaultdict(list)
    rowid={}
    for r in table(A/'translation/paired_labels/blocks.tsv'):
        if int(r['scan']) not in scans:continue
        panel=r['panel']
        for w in r['words'].split():
            rowid[int(w)]=panel,len(rows[panel])
        rows[panel].append(r['vessel'])
    sites=[]
    for r in table(here/'duplicated.tsv'):
        u=rowid[int(r['wordsA'].split()[0])]
        v=rowid[int(r['wordsB'].split()[0])]
        sites.append((int(r['n']),u,v))
    def scores(assign):
        counts=defaultdict(list)
        for val,(p,i),(q,j) in sites:counts[assign[p][i],assign[q][j]].append(val)
        return tuple(max((sum(vals[:2]) for vals in counts.values() if len(vals)>=2 and vals[1]>=cut),default=0) for cut in (3,7,8))
    # duplicated.tsv sorted by combined number of sites, longest first.
    assert sorted(sites,key=lambda a:-a[0])==sites
    rng=random.Random(408)
    observed=scores(rows)
    out=[]
    for method in ('random','rotation'):
        counts=Counter()
        for i in range(9999):
            def reorder(row):
                if method=='random':return rng.sample(row,len(row))
                a=rng.randrange(len(row))
                return row[a:]+row[:a]
            counts[scores({p:reorder(values) for p,values in rows.items()})]+=1
        for k,cut in enumerate((3,7,8)):
            out.append((method,cut,observed[k],sum(freq for score,freq in counts.items() if score[k]>=observed[k])))
    save('row-check.tsv','test min_pair_size largest_sum at_least_observed_of_9999',out)
    print('rows',out)
check()
# Follow-up: keep adjacent labels and allow a longer final run at the destination.
def follow():
    found=[]
    for (n,seg),ws in segments.items():
        series=collect(ws)
        seq=tuple(m['code'] if m['good'] else None for m in series)
        for k,m in enumerate(series):
            if k and series[k-1]['word']==m['word']:continue
            for l in range(1,max_len+1):
                if k+l>=len(seq):break
                if series[k+l-1]['word']==series[k+l]['word']:continue
                for a in index.get(seq[k:k+l],[]):
                    for z in range(1,max_len+1):
                        end=k+l+z
                        if end>=len(seq):break
                        if series[end-1]['word']!=series[end]['word']:continue
                        for b in index.get(seq[k+l:end],[]):
                            if key(a,b) not in pairs:continue
                            found.append((n,seg,a,b,int(key(a,b) in neighbours),m['id'],series[k+l]['id'],series[end-1]['id'],series[end]['id'],series[end]['code']))
    save('longer.tsv','scan segment first second nearest start second_start last following following_code',found)
follow()

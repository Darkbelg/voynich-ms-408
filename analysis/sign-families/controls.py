"""Post-forecast checks of overgeneralisation, visual judgements and space choices."""
from study import *
def main():
    for src,key,cols in [('ink','window',['shafts','bar']),('visual','point',['role'])]:
        items=get(src+'/key.tsv')
        def keyfn(r):return (r.get('page'),int(r[key]))
        for side in 'ab':
            answers={keyfn(t):t for t in get(src+'/'+side+'.tsv')}
            assert len(items)==len(answers)
            for r in items:
                for k in cols:r[side+'_'+k]=answers[keyfn(r)][k]
        save(src+'/checked.tsv',items)
        print(src,Counter((r['role'],r.get('token'),*[r[s+'_'+c] for s in 'ab' for c in cols]) for r in items))
    summary=[]
    cp=[]
    for part in parts+['all']:
        data=d[part] if part in d else sum(d.values(),[])
        segments=defaultdict(list)
        for r in data:segments[r['scan'],r['segment']].append(r)
        for mid in ['','◆','●','●●','◉']:
            for mark in forms:
                word='◇▲'+mark+mid+'●★✚'
                group=[r for r in data if r['text']==word]
                across=sum(''.join(r['text'] for r in rs).count(word) for rs in segments.values())
                summary.append(dict(partition=part,sequence=word,whole=len(group),firm=sum(map(firm,group)),scans=len(set(r['scan'] for r in group)),blocks=len(set(r['block'] for r in group)),ignoring_gaps=across))
                if part!='all':cp.extend(dict(partition=part,**r)for r in group)
                if part=='all':print(word,summary[-1])
    save('controls.tsv',summary)
    save('related.tsv',cp)
    items=[]
    for r in d['test']:
        m=re.fullmatch('(◇▲|▲|)([△■])(◆?)(●★?✚)',r['text'])
        if not m or (m[1],m[4])==('◇▲','●★✚'):continue
        items.append(dict(**r,mask=m[1]+'_'+m[4],bar=int(bool(m[3])),triangle=int(m[2]=='△')))
    save('predicted-runs.tsv',items)
    for keys in [('block','mask'),('scan','mask'),('scan','row','mask')]:
        bins=defaultdict(lambda:[[],[]])
        for r in items:
            if 'row' in keys and not r['row']:continue
            bins[tuple(r[k] for k in keys)][r['bar']].append(r['triangle'])
        print(keys, Counter('higher' if mean(b)>mean(a) else 'lower' if mean(b)<mean(a) else 'tie' for a,b in bins.values() if a and b))
    for part in ['test','development']:
        cnt=Counter(r['text'] for r in d[part])
        for add in ['','◆','●','●●','◉']:
            print(part,add, [sum(cnt[p+sign+add+t] for p in ['','▲','◇▲'] for t in ['●✚','●★✚'] if p+t!='◇▲●★✚') for sign in forms])
    for group,records in itertools.groupby(sorted(sum(d.values(),[]),key=lambda r:r['region']),lambda r:r['region']):
        rr=list(records)
        print(group, '7-symbol runs',sum(len(r['text'])==7 and '?' not in r['text'] for r in rr),'target',sum(bool(target.fullmatch(r['text']))for r in rr))
if __name__=='__main__':main()

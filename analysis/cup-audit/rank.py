"""Flag discrepancies between the display and image comparisons. No automatic edits."""
from inventory import *
labels=['G296','G2','G2+G296','G296+G296','G2+G296+G296','G296+G296+G296']
def main():
    current=load()
    sites=read('design/sites.tsv')
    guides=read('design/guides.tsv')
    votes=read('results/votes.tsv')
    rows=collections.defaultdict(list)
    scores={}
    for v in votes:
        rows[v['site']].append(v)
    with open('results/visual.tsv') as f:
        for i,row in enumerate(f):
            site,ord,n,paper,contrast,trace,_=row.split('\t',6)
            assert [votes[i][k] for k in ('site','ordinal','scan')]==[site,ord,n]
            scores[site,ord]=tuple(map(float,(contrast,trace)))
    assert len(scores)==len(votes)==len(sites)+len(guides)
    results=[]
    for s in sites:
        group=rows[s['site']]
        marks=s['pattern'].split('+')
        assert len(group)==len(marks)+1
        for v,pat in zip(group,[s['pattern'],*marks]):
            assert (labels.index(pat) if pat in labels else -1)==int(v['earlier'])
        alt=[v for v in group if v['image']!=v['earlier'] and v['earlier']!='-1']
        share=max([float(v['share']) for v in alt] or [0])
        contrast=min(scores[s['site'],v['ordinal']][0] for v in group)
        flags=[]
        if group[0]['earlier']=='-1':flags.append('rare')
        if any(current[int(s['pos'])+j]['tentative'] for j in range(len(marks))):flags.append('tentative')
        if contrast<25:flags.append('faint')
        if any(v['ordinal']=='0' for v in alt):flags.append('span')
        if any(v['ordinal']!='0' for v in alt):flags.append('guide')
        priority='strong' if share>=.70 else 'check' if flags else 'no_flag'
        results.append(dict(site=s['site'],scan=s['scan'],ink=s['ink'],part=s['part'],book=s['pattern'],
            joint=labels[int(group[0]['image'])],individual='+'.join(labels[int(v['image'])] for v in group[1:]),
            priority=priority,flags=' '.join(flags),alternative_share=share,contrast=contrast,trace=scores[s['site'],'0'][1],
            panel=(int(s['site'])-1)//24+1,tile=(int(s['site'])-1)%24+1))
    save('results/screen.tsv',results)
    print(collections.Counter(d['priority'] for d in results))
    print(collections.Counter(k for d in results for k in d['flags'].split()))
    print(collections.Counter((d['book'],d['joint']) for d in results if d['priority']=='strong').most_common(10))
    print('guides disputed',sum(v['ordinal']!='0' and v['image']!=v['earlier'] for v in votes))
    print('sites with both agreeing', sum(d['individual']==d['joint']==d['book'] for d in results))
if __name__=='__main__':main()

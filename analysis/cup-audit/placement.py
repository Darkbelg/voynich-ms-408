"""Report whether one leaf drives the G7 association with a starred opening."""
from meanings import *
def main():
    _,lines=corpus('live')
    detail=[];stats=[];roots=[]
    for stage in ['earlier','later']:
        sample={k:lines[k] for k,d in stars.items() if on_page(k[0],stage) and d['eligible']=='1'}
        leaves=sorted({folds[n] for n,i in sample})
        root=('G2','G296','G87','G64','G75')
        for (n,i),ms in sample.items():
            seq=codes(ms)
            for j in range(len(ms)-4):
                if seq[j:j+5]==root:
                    roots.append(dict(stage=stage,scan=n,line=i,star=stars[n,i]['star'],position=j+1,ink=ms[j].ref,
                              previous=seq[j-1] if j else '',following=seq[j+5] if j+5<len(seq) else '',ids=' '.join(m.ref for m in ms[j:j+5])))
        for keep in ['all','one','omit']:
            for leaf in ([None] if keep=='all' else leaves):
                p=Counter();s=defaultdict(Counter)
                for (n,i),ms in sample.items():
                    if leaf and (folds[n]==leaf)!=(keep=='one'):continue
                    zone='opening' if stars[n,i]['star']=='1' else 'continuation'
                    p[zone,'all']+=1
                    p[zone,ms[0].c]+=1
                    if ms[0].c in tall:p[zone,'tall']+=1
                    for j,m in enumerate(ms[:-4]):
                        if m.c not in {'G7','G3'}:continue
                        post=codes(ms[j+1:j+5])
                        if '?' in post:continue
                        s[post]['inside' if j else zone,m.c]+=1
                def frac(zone,limit):
                    if limit=='pair':d=p[zone,'G7']+p[zone,'G3']
                    else:d=p[zone,limit]
                    return p[zone,'G7']/d if d else None
                rec=dict(stage=stage,selection=keep,component=leaf or '')
                for zone in ['opening','continuation']:
                    for k in ['all','G7','G3','tall','?']:rec[zone+'_'+k]=p[zone,k]
                for limit in ['all','tall','pair']:
                    a,b=[frac(z,limit) for z in ('opening','continuation')]
                    rec['difference_'+limit]=round(a-b,5) if a is not None and b is not None else ''
                count=Counter()
                for post,c in sorted(s.items()):
                    f=c['opening','G7']*c['inside','G3']
                    rev=c['opening','G3']*c['inside','G7']
                    if not f+rev:continue
                    count['wins' if f>rev else 'losses' if rev>f else 'ties']+=1
                    if keep=='all':
                        detail.append(dict(stage=stage,following=shown(post),codes=' '.join(post),start7=c['opening','G7'],
                              start3=c['opening','G3'],inside7=c['inside','G7'],inside3=c['inside','G3'],forward=f,reverse=rev))
                for k in ['wins','losses','ties']:rec[k]=count[k]
                stats.append(rec)
    save('results/g7-omit.tsv',stats)
    save('results/g7-matched-tails.tsv',detail)
    save('results/g7-root.tsv',roots)
if __name__=='__main__':main()

"""Exploratory test conditioned on the two preceding and one following guides."""
from corpus import *
def main():
    report=[];records=[];baseline=[]
    for ed in ('live','strict'):
        _,lines=corpus(ed)
        phrase=('G2','G296','G87','G64','G75')
        extra=('G1','G87','G3','G296','G87','G64','G75')
        rows=[]
        for (n,i),ms in lines.items():
            seq=codes(ms)
            for j in range(len(ms)-5):
                x=seq[j:j+5]
                if x[-2:]!=phrase[-2:] or '?' in x or seq[j+5]=='?':continue
                prefix=seq[j-1] if j else ''
                width=ms[j+5].l-ms[j+4].r
                continuation=seq[j+5:j+12]
                record=dict(edition=ed,scan=n,line=i,position=j+1,ink=ms[j].ref,ids=' '.join(m.ref for m in ms[j:j+6]),
                    before=prefix,sequence=shown(x),target=int(x==phrase),gap=width,next=seq[j+5],
                    continuation=shown(continuation),complete=int(len(continuation)==7 and '?' not in continuation),exact=int(continuation==extra),
                    component=folds[n])
                rows.append(record)
        records.extend(rows)
        eligible={(d['scan'],d['line']) for d in rows if d['target']}
        for scope in ['all','other_leaves','same_lines']:
            groups=defaultdict(list)
            for (n,i),ms in lines.items():
                if scope=='other_leaves' and folds[n] in {folds[162],folds[199]}:continue
                if scope=='same_lines' and (n,i) not in eligible:continue
                seq=codes(ms)
                for j in range(len(ms)-5):
                    x=seq[j:j+5]
                    if '?' in x or seq[j+5]=='?':continue
                    k=next((k for k in (5,4,3,2,1) if x[-k:]==phrase[-k:]),0)
                    groups[k].append((ms[j+5].l-ms[j+4].r,folds[n]))
            for k,items in sorted(groups.items()):
                gaps=[a for a,_ in items]
                baseline.append(dict(edition=ed,scope=scope,longest_suffix=k,end=shown(phrase[-k:]) if k else 'other',
                    n=len(items),median=statistics.median(gaps),ge15=sum(x>=15 for x in gaps),ge25=sum(x>=25 for x in gaps),
                    components=len({b for a,b in items})))
        for scope in ['all','other_leaves','same_lines']:
            a=[d for d in rows if scope=='all' or (scope=='other_leaves' and d['component'] not in {folds[162],folds[199]}) or
                (scope=='same_lines' and (d['scan'],d['line']) in eligible)]
            for kind in ['target','G7','G3','other','controls']:
                b=[d for d in a if (not d['target'] if kind=='controls' else d['target'] and
                      (kind=='target' or d['before']==kind or kind=='other' and d['before'] not in ('G3','G7')))]
                for follow in ['any','G1','other']:
                    c=[d for d in b if follow=='any' or (d['next']=='G1')==(follow=='G1')]
                    if not c:continue
                    gaps=[d['gap'] for d in c]
                    report.append(dict(edition=ed,scope=scope,kind=kind,following=follow,n=len(c),leaf_groups=len({d['component'] for d in c}),
                        median=statistics.median(gaps),ge15=sum(x>=15 for x in gaps),ge25=sum(x>=25 for x in gaps),
                        full_seven=sum(d['complete'] for d in c),exact=sum(d['exact'] for d in c)))
    save('results/suffix.tsv',baseline)
    save('results/boundaries.tsv',report)
    save('results/boundary-sites.tsv',records)
if __name__=='__main__':main()

"""Preserve disagreements in the two fresh inventories of nearby drawings."""
from study import *
def annotate():
    flags='plant person tube stream ring vessel'.split()
    maps=[]
    for who in 'ab':
        rows=list(read(READ/f'windows-{who}.tsv'))
        assert sorted(int(r['sample']) for r in rows)==list(range(1,41))
        assert all(r['note'] and all(r[k] in ('0','1','?') for k in flags) for r in rows)
        maps.append({int(r['sample']):r for r in rows})
    cases=sorted(read(DES/'windows.tsv'),key=lambda r:(int(r['pair']),r['role']))
    out=[]
    for row in cases:
        a,b=[m[int(row['sample'])] for m in maps]
        n=int(row['scan'])
        combined={k:a[k] if a[k]==b[k] and a[k]!='?' else '?' for k in flags}
        context='figures' if 135<=n<=154 else 'elsewhere'
        out.append(dict(context=context,**{k:row[k] for k in ('sample','pair','role','scan','run','x','y','seq')},
                        **combined,note_a=a['note'],note_b=b['note']))
    save(RES/'openings.tsv',out)
    records=[]
    for context in ('elsewhere','figures'):
        for role in ('case','comparison'):
            rows=[r for r in out if r['context']==context and r['role']==role]
            for k in flags:
                tally=Counter(r[k] for r in rows)
                hits=[r for r in rows if r[k]=='1']
                records.append(dict(context=context,role=role,feature=k,examples=len(rows),yes=tally['1'],no=tally['0'],
                    unclear=tally['?'],leaves=len(apart(int(h['scan']) for h in hits)),runs=' '.join(h['run'] for h in hits)))
    save(RES/'opening-counts.tsv',records)
if __name__=='__main__':annotate()

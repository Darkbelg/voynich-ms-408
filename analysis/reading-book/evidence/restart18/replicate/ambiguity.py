"""Count independently supported central splits, testing the flexible subset."""
from match import *
def main():
    data=list(table(OUT/'extracted.tsv'))
    guesses=load(OUT/'cuts.tsv')
    decisions=[]
    summary=[]
    for mode in ('book','px'):
        for band in range(7):
            train=[split_words(t) for t in data if t['mode']==mode and int(t['band']) not in {0,band}]
            A,B=map(set,zip(*train))
            lengths={tuple(map(len,w)) for w in train}
            for t in data:
                if t['mode']!=mode or int(t['band'])!=band or key(t) not in guesses:continue
                g=guesses[key(t)]; w=split_words(t); seq=w[0]+w[1]; n=len(seq)
                options=[i for i in range(1,n) if seq[:i] in A and seq[i:] in B and (i,n-i) in lengths]
                assert bool(options)==bool(int(g['flank_coverage']))
                decisions.append(dict(mode=mode,split='reserve' if band==0 else 'development',role=t['role'],first=t['first'],last=t['last'],n=n,
                     structural=min(7,n-1)-max(1,n-7)+1,possible=len(options),positions=' '.join(map(str,options)),cut=g['cut'],
                     listed=int(int(g['cut']) in options),gap=g['max_hit'],flank=g['flank_hit'],role_hit=g[t['role']+'_hit'],freq=g['freq_hit']))
        for split in ('reserve','development'):
            for role in ('stop','join','turn'):
                rows=[r for r in decisions if r['mode']==mode and r['split']==split and r['role']==role]
                for label in ('all','ambiguous'):
                    cases=[r for r in rows if label=='all' or r['possible']>=2]
                    summary.append(dict(mode=mode,split=split,role=role,subset=label,n=len(cases),forced=sum(r['structural']==1 for r in cases),
                     single=sum(r['possible']==1 for r in cases),**{k:round(sum(float(r[k]) for r in cases),4) for k in ('listed','freq','flank','role_hit','gap')}))
    write(OUT/'options.tsv',decisions);write(OUT/'ambiguous.tsv',summary)
if __name__=='__main__':main()

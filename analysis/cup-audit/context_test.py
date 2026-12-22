"""Post hoc controls for the shared twelve-guide string."""
from corpus import *
def main():
    report=[];examples=[]
    for ed in ('live','strict','pre'):
        runs,lines=corpus(ed)
        members={(m.id,m.part):r for (n,r),ms in runs.items() for m in ms}
        string=codes(lines[199,10])[1:13]
        assert shown(string)=='◆●▲★✚◇▲■●▲★✚'
        freq=Counter()
        for (n,i),ms in lines.items():
            seq=codes(ms)
            for j in range(len(ms)-11):
                x=seq[j:j+12]
                if '?' in x:continue
                if n in (162,199):freq[n,x]+=1
                if x!=string:continue
                marks=ms[j:j+12]
                gaps=[b.l-a.r for a,b in zip(marks,marks[1:])]
                m=[members[u.id,u.part] for u in marks]
                lengths=[len(list(group)) for k,group in itertools.groupby(m)]
                examples.append(dict(edition=ed,scan=n,row=i,pos=j+1,ink=marks[0].ref,signs=shown(x),
                    internal_gaps=' '.join(map(str,gaps)),max_after=gaps.index(max(gaps))+1,run_parts='+'.join(map(str,lengths)),
                    left_edge=int(j==0 or members[ms[j-1].id,ms[j-1].part]!=m[0]),
                    right_edge=int(j+12==len(ms) or members[ms[j+12].id,ms[j+12].part]!=m[-1])))
        a,b=[{x for (p,x) in freq if p==n} for n in (162,199)]
        common=a&b
        report.append(dict(edition=ed,distinct162=len(a),distinct199=len(b),common=len(common),starts_with_five=sum(y[:5]==string[:5] for y in common),
            before_count=freq[162,string],after_count=freq[199,string],other_shared=' '.join(sorted(shown(y) for y in common if y!=string))))
    save('results/twelve.tsv',examples)
    save('results/twelve-context.tsv',report)
if __name__=='__main__':main()

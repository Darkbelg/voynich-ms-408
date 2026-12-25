"""Link the two independent visual estimates to each site without inferring word spaces."""
from screen import HERE, out, read
from statistics import median
from collections import Counter
import hashlib
def run():
    # The first and last pairs and first development photo were reviewed separately.
    # Take the centre of each stated range. Original observations are in readers.md.
    initial={'183030024':('103r',4,39,4,40),'196009019':('111v-a',9,31,9,31),'198017019':('112v-a',10,42,12,41)}
    packet={r['target_x0_y0_x1_y1']:r for r in read(HERE/'packet.tsv')}
    logs={letter:{} for letter in 'ab'}
    for letter,estimates in logs.items():
        for j in range(1,5):
            for r in read(HERE/'spacing'/f'{letter}{j}.tsv'):
                n=int(r['n'])
                assert (n-1)//11==j-1 and n not in estimates
                estimates[n]=[int(r['gap1']),int(r['gap2'])]
        assert set(estimates)==set(range(1,45))
    rows=[]
    for r in read(HERE/'boundary.tsv'):
        head=r['inks'].split()[0]
        if head in initial:
            stem,*gaps=initial[head]
            photo='ink/'+stem+'.png'
            n='initial'
        else:
            p=packet[r['box']]
            assert p['scan']==head[:3]
            n=int(p['n'])
            photo=p['photo']
            assert hashlib.sha256((HERE/photo).read_bytes()).hexdigest()==p['sha256']
            gaps=logs['a'][n]+logs['b'][n]
        a,b,c,d=gaps
        rows.append([r['sample'],r['folio'],r['line'],r['inks'],r['box'],n,photo,r['after_second'],
                     a,b,c,d,int(b>a and d>c),min(b-a,d-c)])
    assert len(rows)==len(packet)+len(initial)==47
    out('spacing.tsv','sample folio line inks box review photo book_gap a_before a_after b_before b_after both_wider_after minimum_difference',rows)
    for which in ('fit','check','both'):
        cases=[r for r in rows if which=='both' or r[0]==which]
        print(which,len(cases),'both wider',sum(r[-2] for r in cases))
        print('min median max',[(min(x),median(x),max(x)) for x in zip(*(r[8:12] for r in cases))])
        print('smallest difference',min(cases,key=lambda r:r[-1]))
if __name__=='__main__':run()

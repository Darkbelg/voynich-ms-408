"""From the original index, output only aggregate pixel extents for the requested regions."""
from pathlib import Path
D=Path(__file__).resolve().parent
targets={(138,19):[(17,22),(25,29),(36,39),(49,53)],(155,5):[(1,6),(18,22),(40,43)]}
def regions():
    for (scan,row),spans in targets.items():
        boxes={}
        cur=None
        for line in (D/f'../../dictionary/10-review/visual/readings/{scan}.txt').read_text().splitlines():
            tokens=line.partition('|')[0].split()
            if not tokens:continue
            if tokens[0]=='@':
                cur=int(tokens[1]);n=0
                continue
            if cur!=row or tokens[0][0] in ('!','#'):continue
            for field in tokens[2:]:
                pre,_,region=field.partition(':')
                if '#' in pre:ink=int(pre.partition('#')[2])
                else:n+=1;ink=n
                boxes[ink]=list(map(int,region.split('/')[0].split(',')))
        for start,end in spans:
            selected=[boxes[i] for i in range(start,end+1)]
            yield scan,row,start,end,*[(min if i<2 else max)(b[i] for b in selected) for i in range(4)]
if __name__=='__main__':
    for r in regions():print(*r)

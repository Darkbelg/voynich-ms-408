"""Current visual reading book. Withhold reserve text until hypotheses are saved."""
from collections import Counter,defaultdict
from pathlib import Path
import csv,json,re,hashlib
D=Path(__file__).resolve().parent
A=D.parent
P=D/'predictions'
HOLD={*range(87,97),*range(127,132),*range(151,155),*range(179,183),*range(195,206)}
def read(path,delim='\t'):
    with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=delim))
def table(path,rows,header=None):
    rows=list(rows)
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=header or list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)
def sha(f):
    with open(f,'rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
raw=A/'reading-book/readings.js'
def norm(code):return re.sub('[a-z]$','',code)
def full(m):return m[2] or m[1]
def bbox(marks):return tuple(op(m[5][i] for m in marks) for i,op in enumerate((min,min,max,max)))
def slug(t):return ' '.join(t)
def domain(s):
    if s in (161,162,163,164) or 175<=s<=182:return 'ingredient'
    if 183<=s<=205:return 'stars'
    if 127<=s<=134:return 'zodiac'
    if 135<=s<=154:return 'water'
    if 121<=s<=126 or 155<=s<=158:return 'wheels'
    if s in herbs:return 'herbal'
    return 'other'
art={r['id']:r for r in read(A/'herbal-index/voynich.tsv')}
herbs={int(r['scan']) for k,r in art.items() if k.startswith('H')}
def artbox(k):
    x=art[k];return int(x['scan']),tuple(map(int,x['box'].split(',')))
class Row:
    def __init__(self,s,n,k,runs,e,star):
        self.s,self.n,self.k,self.d,self.star=s,n,k,domain(s),star
        self.id=f'{s}:{k}:{n}'
        self.m=[m for r in runs for m in r[5]]
        self.first=self.m[0][0]
        self.strict=tuple(full(m) for m in self.m)
        self.base=tuple(m[1] for m in self.m)
        self.e=e
        assert len(e)==len(self.m)
        self.groups={}
        j=0
        for r in runs:
            end=j+len(r[5]);self.groups[j,end]=r[0];j=end
        self.trial=set()
        j=0
        for i,(b,g,*_) in enumerate(e,1):
            if b!='none' or i==len(e):
                if not any(t[1]=='open' for t in e[j:i-1]) and not (k=='ring' and (not j or i==len(e)) and e[-1][0]=='none'):
                    self.trial.add((j,i))
                j=i
    def at(self,j,k):
        m=self.m[j:k]
        return dict(scan=self.s,kind=self.k,row=self.n,offset=j,first=m[0][0],part=m[0][3],last=m[-1][0],lastpart=m[-1][3],box=','.join(map(str,bbox(m))),actual=slug(self.strict[j:k]),trial=int((j,k) in self.trial),group=self.groups.get((j,k),''),tentative=int(any(x[4] for x in m)),star=int(self.star),domain=self.d,sample='holdout' if self.s in HOLD else 'fit')
def load(release=False):
    if release:assert (P/'frozen.sha256').is_file()
    pages=json.loads(raw.read_text().split('=',1)[1].strip().rstrip(';'))['pages']
    starts={(int(x['scan']),int(x['next_row'])) for x in read(A/'sentences/endings.tsv') if x['star_next']=='1' and (release or int(x['scan']) not in HOLD)}
    rr=[]
    for p in pages:
        s=p['scan']
        if not release and s in HOLD:continue
        pos=0
        for n,k,runs in p['lines']:
            last=pos+sum(len(r[5]) for r in runs)
            rr.append(Row(s,n,k,runs,p['evidence'][pos:last],(s,n) in starts and k=='line'))
            pos=last
        assert pos==len(p['evidence'])
    return rr
def ok(r,j,k):return '?' not in r.base[j:k] and not any(m[4] for m in r.m[j:k])
if __name__=='__main__':
    rr=load()
    print(len(rr),sum(len(r.m) for r in rr),Counter((r.d,r.k) for r in rr))
    for s in (4,7,74,175,177,183,126,133):
        row=[r for r in rr if r.s==s]
        print(s,Counter(r.k for r in row),[slug(r.strict[:7]) for r in row[:2]])

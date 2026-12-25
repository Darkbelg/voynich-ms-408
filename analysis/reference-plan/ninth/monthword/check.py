"""Use two duplicated emblems to predict eight other positions on f67r1."""
import ast, csv, hashlib, sys
from pathlib import Path
from collections import defaultdict
from itertools import permutations

HERE = Path(__file__).resolve().parent
A = HERE.parents[2]
sys.path.insert(0,str(A / 'handmer'))
from book import collect, table

def save(name, cols, rows):
    with (HERE/(name+'.tsv')).open('w',newline='') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(cols.split())
        out.writerows(rows)

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

assert digest(HERE/'plan.md') == 'b2c3563a6d228da97ac51f3ff873a0273fed94351fb01e270e7edee460be0633'
words, runs, segments = collect()
# Use only layout limits and position IDs from earlier studies.
panels = ast.literal_eval(next(x.value for x in ast.parse((A/'grounding/centres/rings.py').read_text()).body
                              if isinstance(x,ast.Assign) and x.targets[0].id=='panels'))
wheels = defaultdict(list)
samples = {'bands':[], 'figures':[]}
spokes = [segments[121,str(i)] for i in range(51,63)]
assert all(ms and all(m['word'] in runs for m in ms) for ms in spokes)
for scan,folio,subject,*_,bands in panels:
    wheels[subject].append(folio)
    for num,(lo,hi) in enumerate(bands,1):
        samples['bands'].append((folio, str(num), [m for j in range(lo,hi+1) for m in segments[scan,str(j)]]))
for row in table(A/'reference-plan/third/zodiac/labels.tsv'):
    folio, place = row['position'].split('-',1)
    ids = list(map(int,row['runs'].split()))
    if ids and all(i in runs for i in ids):
        samples['figures'].append((folio,place,[m for i in ids for m in runs[i]]))
assert list(map(len,samples.values()))==[36,228]
subjects = list(wheels) # index 0 Pisces, 1 Aries, 2 Taurus
assert subjects[:3]==['Pisces','Aries','Taurus']
rest = [0,*range(3,10)]
def code(m):
    if m['word'] not in runs:
        return None
    g = m['code']
    if g=='G13':
        return 'G13.'+str(m['slants'])+('' if pool else m.get('returnVariant') or '')
    return g if pool else m['variant'] or g

def detail(ms):
    xyuv=zip(*(m['box'] for m in ms))
    box=' '.join(str(op(nums)) for op,nums in zip([min,min,max,max],xyuv))
    return [' '.join(str(m['id'])+('.'+str(m['part']) if m['part'] else '') for m in ms),
            box, ' '.join(str(m['word']) for m in ms), ' '.join(str(words[m['word']]['rotation']) for m in ms)]

def pieces(ms):
    val=tuple(map(code,ms))
    for k in range(3,len(ms)+1):
        for i in range(len(ms)-k+1):
            yield val[i:i+k], ms[i:i+k]

def perform(kind,mode):
    wanted = {q for ms in spokes for q,_ in pieces(ms)}
    found = defaultdict(list)
    for f,place,ms in samples[kind]:
        tail = ms[:7] if kind=='bands' else []
        for i in range(len(ms)):
            seq=(ms+tail)[i:i+8]
            for k in range(3,len(seq)+1):
                q=tuple(map(code,seq[:k]))
                if q in wanted:
                    found[f,q].append((place,seq[:k]))
    scores={}
    for i,spoke in enumerate(spokes):
        for j,sub in enumerate(subjects):
            forms = [(q,p) for q,p in pieces(spoke) if all((f,q) in found for f in wheels[sub])]
            length=max((len(q) for q,p in forms),default=0)
            scores[i,j]=length
            for q,p in forms:
                if len(q)!=length:
                    continue
                others=' '.join(f for _,f,*_ in panels if (f,q) in found)
                for f in wheels[sub]:
                    for place,ms in found[f,q]:
                        details.append([kind,mode,i+51,sub,length,int(length==len(spoke)),' '.join(q),
                                        *detail(p),others,f,place,*detail(ms)])
        matrix.append([kind,mode,i+51,len(spoke),*(scores[i,j] for j in range(10))])
    orientations=[]
    for start in range(12):
        for direction in (1,-1):
            a=[(start+direction*(j-1))%12 for j in range(10)]
            train=sum(scores[a[j],j] for j in [1,2])
            test=sum(scores[a[j],j] for j in rest)
            whole=[int(scores[a[j],j]==len(spokes[a[j]])) for j in range(10)]
            orientations.append((train,test,a,whole))
    for train,test,a,whole in sorted(orientations,reverse=True):
        top=train==max(t[0] for t in orientations)
        n=sum(s>=test for _,s,*_ in orientations)
        alt=sum(sum(scores[a[j],r] for j,r in zip(rest,p))>=test for p in permutations(rest)) if top else ''
        row=[kind,mode,a[1]+51,a[2]+51,train,int(top),test,n,alt,sum(whole[1:3]),sum(whole)-sum(whole[1:3]),
             *(str(i+51)+'/'+str(scores[i,j]) for j,i in enumerate(a))]
        tests.append(row)
        if top:
            print(*row)

pool=False
save('spokes','segment G ink box runs rotations',([i+51,' '.join(map(code,ms)),*detail(ms)] for i,ms in enumerate(spokes)))
tests=[]; matrix=[]; details=[]
for kind in samples:
    for pool in (False,True):
        perform(kind,'pooled' if pool else 'strict')
save('scores','sample mode segment length '+' '.join(subjects),matrix)
save('orders','sample mode Aries_segment Taurus_segment fit best test orders_ge assignments_ge full_fit full_test '+' '.join(subjects),tests)
save('hits','sample mode segment subject length whole G source box_1 runs_1 rotations_1 all_wheels wheel position hit box_2 runs_2 rotations_2',details)
sources=[]
for row in table(A/'dictionary/10-review/corpus/sources.csv',','):
    if int(row['order']) in [121,*range(127,135)]:
        assert digest(A.parent/row['file'])==row['sha256']
        sources.append([row['order'],row['yale_label'],'../../../../'+row['file'],row['yale_original_url'],
                        row['institution'],row['image_id'],row['retrieved'],row['sha256']])
save('sources','scan label local original author version retrieved sha256',sources)

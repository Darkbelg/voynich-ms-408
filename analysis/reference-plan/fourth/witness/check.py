"""Look backwards from the last 13 positions and forwards from the first eight."""
import csv,sys,hashlib
from pathlib import Path
from collections import Counter
d=Path(__file__).resolve().parent
a=d.parents[2]
sys.path.insert(0,str(a/'translation'))
import corpus as c
book=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
left='G2 G296 G87 G54 G3 G296 G296 G64'.split()
right='G87 G3 G296 G296 G64 G75 G1 G87 G3 G296 G296 G64 G75'.split()
src={int(x['order']):x for x in c.rows(a/'dictionary/10-review/corpus/sources.csv')}
def box(ms):return ' '.join(map(str, [f(m.box[j] for m in ms) for j,f in enumerate((min,min,max,max))]))
def display(ms):
    return ' '.join(m.strict+('?' if not m.certain else '')+(' /' if m.after else '') for m in ms).strip(' /')
def write(name,rows,keys):
    with open(d/name,'w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(keys.split());w.writerows(rows)
seen=set()
for side,key in [('right',right),('left',left)]:
 hits=[]
 for s,lines in book.items():
    for line in lines:
        for i,m in enumerate(line):
            if m.base!=key[0]: continue
            j=i+len(key)
            target=line[i:j]
            if list(c.seq(target,False))!=key or not all(q.certain for q in target):continue
            seen.add(s)
            strict=(list(c.seq(target))==key)
            divisions=' '.join(str(x+1) for x,q in enumerate(target) if q.after)
            trial=' '.join(str(x+1) for x,q in enumerate(target) if q.trial!='none')
            space=' '.join(words[q.word]['after'] for q in target if q.after)
            previous=list(c.units([line[:i]]))[-2:]
            following=list(c.units([line[j:]]))[:2]
            around=sum(previous,[])+target+sum(following,[])
            hits.append([s,src[s]['yale_label'],m.line,m.kind,int(strict),int(m.before),divisions,trial,space,c.addr(target),box(target),display(sum(previous,[])),display(target),display(sum(following,[])),box(around),c.addr(around)])
 write(side+'.tsv',hits,'scan folio row kind strict starts_run cuts trial_cuts after target box preceding sequence following around_box around_ink')
rows=[]
for s in sorted(seen):
    q=src[s]
    p=a.parent/q['file']
    status='unextracted'
    if p.exists():
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==q['sha256']
        status='verified'
    rows.append([s,q['yale_label'],'../../../../'+q['file'],q['yale_original_url'],q['institution'],q['image_id'],q['retrieved'],q['sha256'],status])
write('sources.tsv',rows,'scan label local original author version retrieved sha256 state')
def probe():
    found=[]
    for scan,ll in book.items():
        for line in ll:
            for i,m in enumerate(line):
                if not m.before or m.base!=left[0]:continue
                key=line[i:i+4]
                if list(c.seq(key))!=left[:4] or not all(q.certain for q in key) or any(q.after for q in key[:3]):continue
                tail=line[i+4:]
                if not tail:continue
                next_part=next(c.units([tail]))
                if not all(q.certain for q in next_part):continue
                start=list(c.seq(next_part,False))[:4]==left[4:]
                z=key+next_part
                found.append([scan,m.line,c.addr(key),box(z),int(key[-1].after),int(start),display(next_part),c.addr(next_part)])
    write('first.tsv',found,'scan row first_four span_box break_after_four target_opening next next_ink')
probe()

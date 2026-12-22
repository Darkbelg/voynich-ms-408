"""Count the entire space between figures separately from each indexed word-like run."""
from places import *
def write(name,items):
    with (here/name).open('w') as f:
        out=csv.DictWriter(f,fieldnames=items[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(items)
def dump(rs):return ' '.join(x['groups'] for x in rs)
def compare(rows):
    by=defaultdict(list)
    for r in rows:
        if r['known']:by[r['groups']].append(r['refs'])
    print(len(rows),sum(map(len,by.values())),len(by),Counter(len(v) for v in by.values()),'rows with repeats',sum(len(v) for v in by.values() if len(v)>1))
    return {k:v for k,v in by.items() if len(v)>1}
def record(rs):
    return dict(refs=' '.join(r['word'] for r in rs),known=int(bool(rs) and all(r['secure'] for r in rs)),groups=dump(rs),signs=' '.join(r['tokens'] for r in rs))
slots=[]
data=[]
for z,(p,i,d) in enumerate(places()):
    start=next(k for k,(_,a) in enumerate(d) if a=='H1')
    d=d[start:]+d[:start]
    groups={}
    for angle,a in d:
        if a.startswith('H'):
            index=int(a[1:])
            groups[index]=[]
        else:
            s,j=map(int,a.split('.'))
            groups[index].append(runs[s][j-1])
    for h,rs in groups.items():
        tx,ty=heads[z][h-1]
        rec=dict(panel=p,band=['inner','outer' if p<3 else 'middle','top' if p==3 else 'outer'][i],head=h,x=tx,y=ty,segments=' '.join(str(s) for s in dict.fromkeys(r['seg'] for r in rs)),**record(rs))
        slots.append(rec)
        data.append([rec,[[int(r['word']),r['tokens'],r['groups'],r['after'],[int(m[2]) for m in raw[int(r['word'])]],list(map(int,r['box'].split())),int(r['rotation'])] for r in rs]])
assert sorted([w[0] for _,lst in data for w in lst])==sorted(int(r['word']) for s,rs in runs.items() if kind(s)=='label' for r in rs)
assert len(slots)==90 and sum(not row['refs'] for row in slots)==1
if __name__=='__main__':
    write('spaces.tsv',slots)
    allrows=[{k:r[k] for k in ['role','panel','seg','word','tokens','groups','secure','before','after','box','rotation','ink']} for s,rs in runs.items() for r in rs]
    write('runs.tsv',allrows)
    full=[r for r in slots if r['refs']]
    print('full',compare(full))
    print('single',compare([r for r in full if len(r['refs'].split())==1]))
    for p in range(1,5):
        print('panel',p,compare([r for r in full if r['panel']==p]))
    print('all short segments',compare([record(rs) for s,rs in runs.items() if kind(s)=='label']))
    for k in ['label','ring']:
        rows=[r for s,rs in runs.items() if kind(s)==k for r in rs]
        print(k)
        dupl=compare([record([r]) for r in rows])
        if k=='label':print(dupl)
        print(k,'firm')
        compare([record([r]) for r in rows if 'possible' not in [r['before'],r['after']]])
    (here/'slots.js').write_text('const spaces='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
    # Orientation is a photograph convention. This is a count of the two ends.
    edges=[]
    for p in [1,2,3,4,0]:
        rows=[r for r in slots if r['refs'] and (not p or r['panel']==p)]
        complete=[r for r in rows if r['known']]
        bands=[r['tokens'] for s,rs in runs.items() if kind(s)=='ring' and (not p or panel(s)==p)
               for r in rs if r['secure'] and 'possible' not in (r['before'],r['after'])]
        for pool,seqs in [('full',[''.join(r['signs'].split()) for r in complete]),
                          ('single',[r['signs'] for r in complete if len(r['refs'].split())==1]),
                          ('visible pair',[''.join(r['signs'].split()) for r in rows if '?' not in ''.join(r['signs'].split())[:2]]),
                          ('ring firm',bands)]:
            left=sum(w.startswith('▲■') for w in seqs)
            right=sum(w.endswith('▲■') for w in seqs)
            broad=sum(w.startswith(('▲■','▲△')) for w in seqs)
            edges.append(dict(panel=p or 'all',pool=pool,total=len(seqs),left=left,right=right,first_with_G7_also=broad))
    write('edges.tsv',edges)
    print('whole circular occurrences of the sequence after the two dividers',
          [r['word'] for s,rs in runs.items() if kind(s)=='ring' for r in rs if r['secure'] and r['tokens']=='▲■●●✚'])
    assert len(full)==89 and sum(r['known'] for r in full)==76
    assert len(set(r['groups'] for r in full if r['known']))==70
    assert {r['segments'] for r in full if r['known'] and r['signs']=='▲■●●✚ ✦◈✚'}=={'70','99'}

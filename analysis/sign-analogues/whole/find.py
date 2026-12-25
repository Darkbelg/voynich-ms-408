"""Find longer replacements between the same two whole groups on other scans."""
from pathlib import Path
import sys,csv,hashlib
from collections import defaultdict, Counter
d=Path(__file__).resolve().parent
a=d.parents[1]
sys.path.insert(0,str(a/'handmer'))
from book import collect,table

def save(file,header,rows):
    with (d/file).open('w',newline='') as f:
        doc=csv.writer(f,delimiter='\t',lineterminator='\n')
        doc.writerow(header.split());doc.writerows(rows)

def run(words,runs,segments):
    linegroups=[]
    for (s,segment),ms in segments.items():
        ids=list(dict.fromkeys(m['word'] for m in ms))
        if {m['line'] for m in ms}=={None}:continue
        linegroups.append(ids)
    def form(m):
        if m['code']=='G13':return 'G13.'+str(m['slants'])+(m.get('returnVariant') or '')
        return m['variant'] or m['code']
    shapes={w:tuple(map(form,ms)) for w,ms in runs.items() if all(m['line'] is not None for m in ms)}
    out=[];hits=[];ct=[]
    for mode in ['book','broad','ends']:
        def key(w,side):
            if w not in shapes:return None
            if mode=='book':return shapes[w]
            if mode=='broad':return tuple(m['code'] if m['code']!='G13' else 'G13.'+str(m['slants']) for m in runs[w])
            if len(shapes[w])<2:return None
            return shapes[w][-2:] if side=='left' else shapes[w][:2]
        frames=defaultdict(list)
        for group in linegroups:
            for i,left in enumerate(group):
                for n in (1,2,3):
                    if i+n+1>=len(group):continue
                    span=group[i:i+n+2]
                    if any(w not in shapes for w in span):continue
                    if len({m['line'] for w in span for m in runs[w]})>1:continue
                    k=(key(left,'left'),key(span[-1],'right'))
                    if None not in k:frames[k].append(span)
        for group in linegroups:
            for i,w in enumerate(group):
                if shapes.get(w)!=('G75',) or words[w]['before']!='clear' or words[w]['after']!='clear':continue
                l,r=group[i-1],group[i+1]
                k=(key(l,'left'),key(r,'right'))
                assert None not in k
                if mode=='book':
                    out.append([w,words[w]['folio'],words[w]['ink'],words[w]['box'],l,r,' '.join(k[0]),' '.join(k[1])])
                tally=Counter()
                for span in frames[k]:
                    if words[span[0]]['scan']==words[w]['scan']:continue
                    n=len(span)-2
                    label='same' if n==1 and shapes[span[1]]==('G75',) else 'brief' if n==1 and len(shapes[span[1]])<4 else 'long' if n==1 else 'several'
                    tally[label]+=1
                    hits.append([mode,w,label,words[span[0]]['folio'],' '.join(map(str,span)),' / '.join(' '.join(shapes[t]) for t in span),' / '.join(words[t]['ink'] for t in span)])
                ct.append([mode,w,*[tally[t] for t in ['same','brief','long','several']]])
    save('isolated.tsv','word folio ink box left_word right_word left_forms right_forms',out)
    save('returns.tsv','mode target class folio groups forms ink',hits)
    save('totals.tsv','mode target same_curl other_1_to_3 longer_single two_or_three',ct)
    print(out,ct)

# Post hoc test. The six positions on f86v were found using the neighbours.
# Now exclude those two scans. Search for that exact middle with new neighbours.
def repeat(words,runs,segments):
    out=[]
    for mode in ('book','broad'):
        def tok(m):
            if m['code']=='G13':return 'G13.'+str(m['slants'])+((m.get('returnVariant') or '') if mode=='book' else '')
            return (m['variant'] or m['code']) if mode=='book' else m['code']
        code={w:tuple(map(tok,ms)) for w,ms in runs.items() if all(m['line'] is not None for m in ms)}
        target=code[15700203]
        singles=defaultdict(list);full=[];middle=[]
        for (s,seg),ms in segments.items():
            if s in [109,157]:continue
            ws=list(dict.fromkeys(m['word'] for m in ms))
            for i,w in enumerate(ws):
                if w not in code or code[w] not in [target,('G75',)]:continue
                if code[w]==target:middle.append(w)
                if i==0 or i==len(ws)-1:continue
                l,r=ws[i-1],ws[i+1]
                if l not in code or r not in code:continue
                if runs[l][0]['line']!=runs[w][0]['line'] or runs[r][0]['line']!=runs[w][0]['line']:continue
                if code[w]==target:full.append((w,code[l],code[r]))
                else:singles[code[l],code[r]].append(w)
        print(mode,len(middle),len(full),sum(len(v) for v in singles.values()),[(w,singles[l,r]) for w,l,r in full if singles[l,r]])
        for w in middle:
            matches=[(l,r) for v,l,r in full if v==w]
            out.append((mode,w,words[w]['folio'],words[w]['ink'],words[w]['box'],int(bool(matches)),' '.join(str(t) for k in matches for t in singles[k])))
    save('repeat.tsv','mode word folio ink box comparable_neighbours isolated_counterparts',out)
if __name__=='__main__':
    src=collect()
    run(*src)
    repeat(*src)

# Post-inspection. Treat the disputed fourth position as a ring instead.
def alternative(words,runs):
    found=[]
    for w,ms in runs.items():
        if any(m['line'] is None for m in ms):continue
        if [m['code'] for m in ms]==['G75','G3','G296','G87','G64','G75']:
            found.append([w,words[w]['folio'],words[w]['ink'],words[w]['box'],ms[1]['variant'] or 'untagged'])
    save('ring.tsv','word folio ink box shaft',found)
    print('ring',len(found))
if __name__=='__main__':alternative(*src[:2])

def others(runs,segments):
    q={w:tuple(m['code'] if m['code']!='G13' else 'G13.'+str(m['slants']) for m in ms) for w,ms in runs.items() if all(m['line'] is not None for m in ms)}
    new=('G75','G3','G296','G87','G64','G75')
    frames=defaultdict(list); targets={}
    for (s,k),ms in segments.items():
        if s in [109,157]:continue
        ws=list(dict.fromkeys(m['word'] for m in ms))
        for l,w,r in zip(ws,ws[1:],ws[2:]):
            if any(z not in q for z in [l,w,r]) or len({runs[z][0]['line'] for z in (l,w,r)})!=1:continue
            if q[w]==('G75',):frames[q[l],q[r]].append(w)
            if q[w]==new:targets[w]=q[l],q[r]
    out=[]
    for w,(l,r) in targets.items():
        out.append([w,' '.join(l),' '.join(r),' '.join(str(i) for i in frames[l,r])])
    save('neighbours.tsv','word left right isolated',out)
    print('neighbours',len(targets),sum(bool(row[3]) for row in out))
if __name__=='__main__':others(*src[1:])

"""Cooking and possible alternatives. Run in this directory with python3 -B test.py"""
from collections import Counter, defaultdict
from itertools import chain
from pathlib import Path
import sys, random, json, statistics, re
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import corpus as c
from properties import prob

def save(name, table): c.save('cooking/'+name+'.tsv', table)
def join(iterable):return ' '.join(map(str,iterable))
def books():return json.loads((c.ROOT/'analysis/reading-book/readings.js').read_text().strip().removeprefix('const manuscript=').rstrip(';'))
p=c.pages()
d=c.plants()
h=c.herbal(p,d)
all_lines=list(chain.from_iterable(p.values()))
source={int(r['order']):r for r in c.rows(c.ROOT/'index.csv')}
herb={int(d[k]['scan']):k for k in h}
screen={r['id']:int(r['stratum']) for r in c.rows(c.HERE/'strata.tsv')}
ev=list(c.rows(c.HERE/'history.tsv'))
tagged={k:[(r['ref'],set(r['properties'].lower().split('|'))) for r in ev if r['use']=='tagged' and int(r['plant'])==d[k].get('plant')] for k in h}
A=('G64','G13')
B=('G63','G87')
D=A+B
L=('G1','G87','G3','G87')
X=L+('G54',)+D+('G54',)
Q='G13.2'
tests={'left':A,'right':B,'joint':D,'inverted':B+A,'extended':X,
       'preceding':L+('G54',),'through bowl':X[:7],'following':B+('G54',),
       'without first G54':L+D, 'without either G54':L+D[:3], 'without prefix':D+('G54',)}
def group(n,kind):
    if kind!='line':return kind
    if 183<=n<=205:return 'starred scans'
    if n in herb:return 'herbal scans'
    return 'other scans'
def windows(ll, q, strict=False, certain=True):
    for line in ll:
        for i,m in enumerate(line):
            if m.base!=q[0] or len(line)-i<len(q):continue
            mm=line[i:i+len(q)]
            if certain and any(not z.certain for z in mm):continue
            if c.seq(mm,strict)==q:yield line,i,mm

def cuts(mm,trial=False):
    return [i for i,m in enumerate(mm,1) if i<len(mm) and (m.trial!='none' if trial else m.after)]
def loc(mm):
    n=mm[0].scan; r=source[n]
    return dict(scan=n,folio=r['yale_label'],line=mm[0].line,kind=mm[0].kind,ink=c.addr(mm),codes=join(c.seq(mm)),box=c.boxes(mm),words=join(m.word for m in mm),index_cut_after=join(cuts(mm)),trial_cut_after=join(cuts(mm,True)),gaps=join(a.box[0]-b.box[2] for a,b in zip(mm[1:],mm)),local='../../../'+r['file'],original=r['yale_original_url'])
def counts(ll):
    out={}
    for name,q in tests.items():
        matches=[mm for l,i,mm in windows(ll,q)]
        out[name]=len(matches)
        if name in ['left','right','joint','following','preceding','through bowl','extended']:
            out[name+' entire']=sum(mm[0].before and mm[-1].after and not cuts(mm) for mm in matches)
        if name in ['joint','left']:
            out[name+' 1']=sum(mm[1].strict=='G13.1' for mm in matches)
            out[name+' 2']=sum(mm[1].strict=='G13.2' for mm in matches)
    return out

hits=list(windows(all_lines,D))
def occurrences():
    records=[]; data=[]; variants=[]
    for l,i,mm in hits:
        m=mm[0]
        prec=l[max(0,i-5):i]
        foll=l[i+4:i+9]
        rr=loc(mm)
        rr.update(before=c.addr(prec),preceding=join(c.seq(prec)),starts_index=int(m.before),ends_index=int(mm[-1].after),following=join(c.seq(foll)),after=c.addr(foll))
        records.append(rr)
        for z in prec+mm+foll:
            data.append(dict(hit=m.ink,scan=z.scan,line=z.line,ink=z.ink,part=z.part,aliases=json.dumps(z.aliases),code=z.base,variant=z.strict,tentative=z.tentative,word=z.word,box=join(z.box),trial=z.trial,components=json.dumps(z.components)))
    save('occurrences',records)
    save('positions',data)
    for n,ll in p.items():
        for l in ll:
            # Use whole G13 except in the two explicit expansion checks.
            for i,z in enumerate(l):
                if z.base!='G1':continue
                for length in (9,10,11):
                    mm=l[i:i+length]
                    if len(mm)!=length or not all(a.certain for a in mm):continue
                    y=c.seq(mm,False)
                    short,long=sorted([X,y],key=len)
                    if len(y)==10:
                        if sum(u!=v for u,v in zip(y,X))>1:continue
                    elif not any(short==long[:j]+long[j+1:] for j in range(len(long))):continue
                    variants.append(dict(distance=int(X!=y),**loc(mm)))
    save('long_neighbours',variants)

def prediction_tests():
    reserves={'H086':'bistort and teasel, scan counted once','H010':'poppy','H121':'poppy','H112':'borage family','H040':'vervain, previously seen',
              'H009':'water, identity uncertain','H051':'water, shared drawing','H122':'wine','H132':'wormwood, already screened','H056':'Git, already screened'}
    idlist=list(reserves)+[k for k in h if k not in reserves and k!='H087']
    cases=[dict(id=k,scan=d[k]['scan'],plant=d[k].get('name',''),screened=int(k in screen),prediction=reserves.get(k,''),**counts(h[k])) for k in idlist]
    save('transfer',cases)
    byid={r['id']:r for r in cases}
    tags={t:lambda a,word=t:word in a for t in 'cook boil decoction fever water wine eat bath'.split()}
    tags.update({'cook or boil':lambda a:a&{'cook','boil'}, 'cook or boil or decoction':lambda a:a&{'cook','boil','decoction'}})
    for w in ('water','wine','eat','bath'):
        tags['heat and '+w]=lambda a,word=w: a&{'cook','boil','decoction'} and word in a
    tags['cook and boil']=lambda a:{'cook','boil'}<=a
    rows=[]
    for name,check in tags.items():
        for same in (True,False):
            tagged_ids={k for k in screen if any(check(s) for _,s in tagged[k])} if same else {k for k in screen if check(set.union(set(),*(s for _,s in tagged[k])))}
            for test in ('joint','joint 1','joint 2','left','left entire','right','right entire','extended','without prefix'):
                form={k for k in screen if byid[k][test]}
                params=tuple((len(s),len(s&form),len(s&tagged_ids)) for j in range(4) for s in ({k for k in screen if screen[k]==j},))
                rows.append(dict(tag=name,scope='same row' if same else 'plant',pattern=test,documented=len(tagged_ids),documented_hits=len(tagged_ids&form),others=len(screen)-len(tagged_ids),other_hits=len(form-tagged_ids),same=join(sorted(form&tagged_ids)),missing=join(sorted(tagged_ids-form)),others_with_target=join(sorted(form-tagged_ids)),descriptive_upper=prob(params,len(tagged_ids&form))))
    save('tags',rows)
    save('corpus',[dict(scope=name,groups=sum(len(l) for l in lines),**counts(lines)) for name,lines in [('all',all_lines)]+[(s,[l for l in all_lines if l and group(l[0].scan,l[0].kind)==s]) for s in ['herbal scans','starred scans','other scans','label','ring','turned']]])
    # All line joints from an unbroken traversal, retaining a row break inside the target.
    extra=[]
    for n,ll in p.items():
        flat=list(chain.from_iterable(ll))
        for _,i,mm in windows([flat],D):
            if len({m.line for m in mm})>1:extra.append(dict(test='cross line',**loc(mm)))
        for l in ll:
            expanded=[(k[0],m) for m in l for k in m.components or [[m.base]]]
            for i,(code,m) in enumerate(expanded):
                if code!='G64':continue
                for lead in ('G57','G296'):
                    for nr in range(5):
                        q=('G64',lead)+('G8',)*nr+('G9',)+B
                        elems=expanded[i:i+len(q)]
                        if tuple(a for a,z in elems)!=q:continue
                        mm=[z for j,(a,z) in enumerate(elems) if not j or z!=elems[j-1][1]]
                        if all(z.certain for z in mm):extra.append(dict(test='expanded '+lead+' '+str(nr),**loc(mm)))
    save('extensions',extra)

def permutations():
    # Keep every position within its line. Rearrange its indexed runs as whole units.
    # A hit can only occur on lines containing each of the four signs.
    seed=82423
    rng=random.Random(seed)
    codes={code:chr(97+i) for i,code in enumerate(D)}
    lines=[]
    scans=defaultdict(list)
    for line in all_lines:
        if not line:continue
        parts=[''.join(codes.get(m.base,'?') if m.certain else '?' for m in unit) for unit in c.units([line])]
        flat=''.join(parts)
        if set('abcd')<=set(flat):lines.append(parts)
        end=0
        for part in parts[:-1]:
            end+=len(part)
            # Window immediately before | immediately after an interior cut
            scans[line[0].scan].append((flat[max(0,end-2):end],flat[end:end+2]))
    obs=sum(''.join(parts).count('abcd') for parts in lines)
    assert obs==len(hits)
    # A second control keeps the two signs at each side of a seam and randomly
    # pairs sides within each scan. A meeting of ab + cd counts exactly once.
    edges=[(n,len(xs),sum(a=='ab' for a,b in xs),sum(b=='cd' for a,b in xs),sum(a=='ab' and b=='cd' for a,b in xs)) for n,xs in scans.items()]
    save('seams',[dict(scan=n,seams=t,left=a,right=b,met=x) for n,t,a,b,x in edges])
    nrep=10000
    shuffled=[]
    for _ in range(nrep):
        count=0
        for parts in lines:
            rng.shuffle(parts)
            count+=''.join(parts).count('abcd')
        shuffled.append(count)
    params=tuple((t,a,b) for n,t,a,b,x in edges if a*b)
    actual=sum(x for n,t,a,b,x in edges)
    save('controls',[dict(control='permute runs within line',observed=obs,expected=statistics.mean(shuffled),upper=(1+sum(a>=obs for a in shuffled))/(nrep+1),trials=nrep,seed=seed,eligible=len(lines)),dict(control='pair seam sides in scan',observed=actual,expected=sum(a*b/t for t,a,b in params),upper=prob(params,actual),trials='exact',seed='',eligible=len(params))])
if __name__=='__main__':
    occurrences()
    prediction_tests()
    permutations()

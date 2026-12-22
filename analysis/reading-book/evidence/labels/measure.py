"""Measure label recurrences in reading-book order. Run with --reserved for final tables."""
from collections import Counter, defaultdict
from itertools import groupby, pairwise
from math import hypot
from pathlib import Path
from statistics import mean
import csv
import json
import sys

HERE = Path(__file__).resolve().parent
RESERVED = {i for a,b in [(37,40),(73,76),(101,104),(119,120),(131,132),(145,148),
                            (167,168),(175,176),(191,192),(199,200)] for i in range(a,b+1)}
THRESHOLD = 24


def seq(marks):
    return tuple(m[1] if m[1] != '?' and not m[4] else None for m in marks)


def gaps(kind, marks):
    for a,b in pairwise(marks):
        if a[0] == b[0]:
            yield None
        else:
            l,t,r,d = a[5]
            x,y,u,v = b[5]
            yield x-r if kind == 'line' else hypot(max(0,x-r,l-u),max(0,y-d,t-v))


def sources(pages, start=121):
    """Use whole detached rows. Recorded splits are a separate hypothesis."""
    forms = defaultdict(list)
    for p in pages:
        if p['scan'] in RESERVED or not start <= p['scan'] <= 182:
            continue
        for n,k,rs in p['lines']:
            if k != 'label':
                continue
            marks = [m for r in rs for m in r[5]]
            s = seq(marks)
            if None in s or len(s)<3 or len({m[0] for m in marks})<2:
                continue
            # Editorial splits are a secondary hypothesis only; compare to all
            # eligible alternatives without using any target run boundaries.
            cut = len(rs[0][5]) if len(rs)==2 else 0
            forms[s].append((p['scan'],n,marks,cut,len(rs)))
    return forms


def partitions(forms):
    # Explicitly keep all source labels, even if some have alternative internal cuts.
    halves = defaultdict(list)
    for s,src in forms.items():
        for _,_,m,cut,runs in src:
            if runs!=2 or not (3<=cut<=len(s)-3):
                continue
            for i in range(3,len(s)-2):
                if m[i-1][0]!=m[i][0] and m[0][0]!=m[i-1][0] and m[i][0]!=m[-1][0]:
                    halves[s[:i]].append((s,i,'left',s[i]))
                    halves[s[i:]].append((s,i,'right',s[i-1]))
    return halves


def fragments(page,kind):
    for n,k,runs in page['lines']:
        if k==kind:
            for _,piece in groupby(runs,key=lambda r:r[1]):
                yield n,[m for r in piece for m in r[5]]


def windows(page,kind,lengths):
    """Leave a known neighbour each side in the same source fragment. No editorial cuts."""
    for n,m in fragments(page,kind):
        s = seq(m)
        delta = list(gaps(kind,m))
        for i in range(1,len(m)-1):
            if delta[i-1] is None or s[i-1] is None:
                continue
            for w in lengths:
                j = i+w
                if j>=len(m) or None in s[i:j]:
                    break
                if delta[j-1] is None or s[j] is None:
                    continue
                ds = [x for x in delta[i-1:j] if x is not None]
                if len(ds)<3 or max(ds)>150:
                    continue
                yield n,m,s,i,j,ds


def eligible(page):
    return page['scan']<121 or page['scan']>182


def frequencies(pages):
    counts = Counter()
    for page in pages:
        if page['scan'] in RESERVED or not eligible(page):
            continue
        for _,m in fragments(page,'line'):
            s = seq(m)
            for i in range(len(s)):
                if i and m[i-1][0]==m[i][0]:
                    continue
                for j in range(i+3,min(len(s),i+8)+1):
                    if None in s[i:j]:
                        break
                    if j==len(s) or m[j-1][0]!=m[j][0]:
                        counts[s[i:j]]+=1
    return counts


def enclosed(ds):
    return int(min(ds[0],ds[-1])>max(0,*ds[1:-1]))


def separate(ds,t=THRESHOLD):
    return int(min(ds[0],ds[-1])>=t>max(ds[1:-1]))


def comparison(stats,test,score,control):
    if control:
        stats[test].append((score,mean(control)))


def scan_windows(page,kind,forms,freq,stats,found,sides):
    halves = partitions(forms)
    controls = defaultdict(list)
    tests = []
    cuts = {}
    predicted = [set(),set()]
    lengths = sorted(set(range(3,9))|set(map(len,forms))|set(map(len,halves)))
    for n,m,s,i,j,ds in windows(page,kind,lengths):
        v = s[i:j]
        whole = v in forms
        if whole or v in halves:
            record = (v,page['scan'],n,m[i-1:j+1],ds)
            if whole:
                found.append(record)
            for parent,split,side,other in halves.get(v,[]):
                if (s[j] if side=='left' else s[i-1])!=other:
                    sides[parent,split,side][m[i][0],m[j-1][0]]=record
        if len(v)>8:
            continue
        # Controls are co-located and selected without measuring their outcome.
        # Bin development frequency by integer bit length (zero, one, 2–3, 4–7, ...).
        key = (len(v),len(ds),freq[v].bit_length())
        for test,h in [('length+count',key),('also endpoints',key+v[:1]+v[-1:])]:
            if whole:
                tests.append((test,h,ds))
            else:
                controls[test,h].append(ds)
        for side,a in enumerate((i,j)):
            c = m[a-1][0],m[a][0]
            vals = []
            for width in (1,2):
                context = s[a-width:a+width] if width<=a<=len(s)-width else ()
                vals.append(context if None not in context else ())
            variants = tuple((x[1],x[2]) for x in m[a-2:a+2]) if vals[1] else ()
            cuts[side,c]=(*vals,variants,ds[0 if side==0 else -1])
            if whole:
                predicted[side].add(c)
    for test,h,ds in tests:
        group = controls.get((test,h))
        if group:
            comparison(stats,test,enclosed(ds),[enclosed(d) for d in group])
            for t in (12,THRESHOLD):
                comparison(stats,test+' fixed '+str(t),separate(ds,t),[separate(d,t) for d in group])
    # Each possible physical cut counted once per direction, even for nested labels.
    for width in (1,2,3):
        unlabelled = defaultdict(list)
        for (side,c),row in cuts.items():
            context = row[width-1]
            if context and c not in predicted[side]:
                unlabelled[side,context].append(int(row[-1]>=THRESHOLD))
        for (side,c),row in cuts.items():
            context = row[width-1]
            if context and c in predicted[side]:
                comparison(stats,('after' if side else 'before')+' same '+('4 variants' if width==3 else str(2*width)),
                           int(row[-1]>=THRESHOLD),unlabelled.get((side,context)))


def summary(writer,part,kind,stats,found,sides,forms,sites,scans):
    hits = defaultdict(list)
    for v,scan,n,marks,ds in found:
        hits[v].append(ds)
    def row(test,den,num,control=''):
        extra = scans[test]
        writer.writerow([part,kind,test,den,num,round(num/den,4) if den else '',control,
                         len(extra) if extra else '',sum(d>0 for d in extra) if extra else '',
                         round(mean(extra),4) if extra else ''])
    row('distinct labels recovered',len(forms),len(hits))
    row('all enclosed',len(found),sum(enclosed(r[-1]) for r in found))
    row('all fixed',len(found),sum(separate(r[-1]) for r in found))
    row('all fixed per type',len(hits),round(sum(mean(map(separate,l)) for l in hits.values()),3))
    for title,subset in [('single run',lambda src:all(r[-1]==1 for r in src)),
                         ('multiple runs',lambda src:all(r[-1]>1 for r in src))]:
        candidates = [s for s,src in forms.items() if subset(src)]
        examples = [d for v in candidates for d in hits.get(v,())]
        row(title+' recovered',len(candidates),sum(s in hits for s in candidates))
        row(title+' fixed',len(examples),sum(map(separate,examples)))
    for test,pairs in sorted(stats.items()):
        row(test,len(pairs),sum(a for a,b in pairs),round(mean(b for a,b in pairs),4))
    candidate = {(s,i) for rows in partitions(forms).values() for s,i,_,_ in rows}
    split = {(s,i) for s,src in forms.items() for _,_,_,i,_ in src if (s,i) in candidate}
    row('split recovered whole',len(split),sum(s in hits for s,i in split))
    tests = {'recur':lambda d:1,'enclosed':enclosed,'fixed':separate}
    for name,accept in tests.items():
        success = {(s,i) for s,i in candidate if all(any(accept(r[-1]) for r in sides.get((s,i,t),{}).values())
                                              for t in ('left','right'))}
        row('split both parts '+name,len(split),len(success & split))
        paired=[]
        for s,i in sorted(split):
            others = [int(x in success) for x in candidate-split if x[0]==s]
            if others:
                paired.append((int((s,i) in success),mean(others)))
        if paired:
            row('split vs alternatives '+name,len(paired),sum(a for a,b in paired),round(mean(b for a,b in paired),4))
    # For long labels also ask directly whether the indexed internal split
    # falls on the widest gap when the entire string repeats in another row.
    inside = []
    for v,scan,n,m,ds in found:
        for i in {i for _,_,_,i,r in forms[v] if r==2}:
            delta = list(gaps(kind,m[1:-1]))
            if delta[i-1] is not None and len(ds)>3:
                inside.append(delta[i-1]>max(0,*[d for j,d in enumerate(delta,1) if d is not None and j!=i]))
    row('indexed split widest inside',len(inside),sum(inside))
    for side in ('left','right'):
        records = {key:r for k,entries in sides.items() if k[2]==side and k[:2] in split for key,r in entries.items()}
        row('split '+side+' fixed',len(records),sum(separate(r[-1]) for r in records.values()))
    if sites:
        export(sites,kind,forms,found,sides,split)


def ids(marks):
    return ' '.join(map(str,dict.fromkeys(m[0] for m in marks)))


def export(writer,kind,forms,found,sides,split):
    def write(r,src,role,cut):
        v,scan,n,m,ds = r
        a,b,source,_,runs = src
        box = lambda z: ' '.join(map(str,(min(x[5][0] for x in z),min(x[5][1] for x in z),
                                           max(x[5][2] for x in z),max(x[5][3] for x in z))))
        writer.writerow([kind,a,b,ids(source),box(source),runs,role,cut,scan,n,ids(m[1:-1]),box(m[1:-1]),
                         m[0][0],m[-1][0],' '.join('%g'%d for d in ds),enclosed(ds),separate(ds)])
    used = set()
    for r in found:
        key = (r[0],separate(r[-1]),enclosed(r[-1]))
        if '--all-sites' not in sys.argv and key in used:
            continue
        used.add(key)
        src = forms[r[0]][0]
        write(r,src,'whole',src[3])
    for (s,i,t),entries in sides.items():
        if (s,i) in split:
            src = next(q for q in forms[s] if q[3]==i)
            best = max(entries.values(),key=lambda r:(separate(r[-1]),enclosed(r[-1])))
            write(best,src,t,i)


def main():
    pages = json.loads((HERE.parent.parent/'readings.js').read_text().strip().removeprefix('const manuscript=').removesuffix(';'))['pages']
    final = '--reserved' in sys.argv
    part = 'reserved' if final else 'development'
    if not final:
        pages = [p for p in pages if p['scan'] not in RESERVED]
    freq = frequencies(pages)
    with (HERE/(part+'.tsv')).open('w') as f, (HERE/(part+'-sites.tsv')).open('w') as g:
        out,sites = (csv.writer(h,delimiter='\t',lineterminator='\n') for h in (f,g))
        out.writerow(['partition','kind','test','n','success','rate','mean_control','matched_scans','ahead_scans','mean_scan_difference'])
        sites.writerow('kind source_scan detached_row source_ink source_box runs role cut_after_position scan row ink box previous next box_intervals enclosed fixed'.split())
        for kind in ('line','turned','ring'):
            # On development diagram pages use only detached rows from 135–182.
            # Reserved pages are excluded from sources and frequency counts throughout.
            forms = sources(pages,121 if final or kind=='line' else 135)
            stats,found,sides = defaultdict(list),[],defaultdict(dict)
            scans = defaultdict(list)
            for page in pages:
                if final:
                    if page['scan'] not in RESERVED:
                        continue
                elif not (eligible(page) if kind=='line' else page['scan']<=134):
                    continue
                block = defaultdict(list)
                scan_windows(page,kind,forms,freq,block,found,sides)
                for test,pairs in block.items():
                    stats[test].extend(pairs)
                    scans[test].append(mean(a-b for a,b in pairs))
            summary(out,part,kind,stats,found,sides,forms,sites,scans)


if __name__=='__main__':
    main()

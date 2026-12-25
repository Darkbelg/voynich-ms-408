"""Look up identical outer neighbours first, within the prespecified scans only."""
from pathlib import Path
from collections import defaultdict, Counter
from itertools import groupby
import csv
import subprocess
import json

D = Path(__file__).resolve().parent
A = D.parents[2]
C = A/'dictionary/10-review/visual/symbols/current'
SCANS = (*range(115,121), *range(135,179))


def selected(path):
    sep = ',' if path.suffix=='.csv' else '\t'
    with path.open() as f:
        cols = next(f).rstrip().split(sep)
        i = cols.index('scan')
        for line in f:
            n = int(line.split(sep,i+1)[i])
            if n>max(SCANS):
                break
            if n in SCANS:
                yield dict(zip(cols,next(csv.reader([line],delimiter=sep)),strict=True))


def write(name, cols, rows):
    with (D/(name+'.tsv')).open('w',newline='') as f:
        writer=csv.writer(f, delimiter='\t',lineterminator='\n')
        writer.writerow(cols.split())
        writer.writerows(rows)


words = {int(r['word']):r for r in selected(C/'words.tsv')}
positions = selected(C/'locations.tsv')
held = {int(r['ink']) for r in selected(C/'held.tsv')}
outside = {int(r['ink']) for r in selected(A/'parallel/outside.csv')}
with (C/'key.tsv').open() as f:
    codes={r['code'] for r in csv.DictReader(f, delimiter='\t')}
runs=defaultdict(list)
with subprocess.Popen(['node', A/'parallel/inventory.cjs',*map(str,SCANS)],stdout=subprocess.PIPE) as p:
    for s in p.stdout:
        m=json.loads(s)
        assert m['scan'] in SCANS
        row=next(positions)
        w=m['word']
        assert (int(row['ink']),row['code'],row['variant'],int(row['word']),row['status'],row['part'])==(
            m['id'],m['code'] or '',m['variant'] or '',w,m['status'],str(m['part'] or ''))
        assert not outside.intersection([m['id'],*m['aliases']])
        if words[w]['status']=='comparable':
            assert m['code'] in codes and not (m['feature'] or m['tentative'] or m['id'] in held)
        runs[w].append(m)
    assert p.wait()==0 and next(positions,None) is None
assert all(words[w]['status'].endswith('outside page') or words[w]['status']=='shared outline' for w in set(words)-set(runs))


def place(w):
    return runs[w][0]['scan'], words[w]['segment'], runs[w][0]['line']


def firm(w):
    return all(not words[w][x].startswith('possible') for x in ('before','after'))


def ink(w):
    return runs[w][0]['id'] if w else ''


seq={w:tuple(m['code'] for m in ms) for w,ms in runs.items()
     if words[w]['status']=='comparable' and all(m['line'] is not None and m['line']==ms[0]['line'] for m in ms)}
pairs=[]
ends=[]
prev={}
after={}
for key,ws in groupby(runs,place):
    row=list(ws)
    for i,w in enumerate(row):
        if w not in seq:
            continue
        prev[w] = row[i-1] if i>0 and row[i-1] in seq else None
        after[w] = row[i+1] if i+1<len(row) and row[i+1] in seq else None
        if seq[w][-1]=='G75':
            ends.append(w)
        v=after[w]
        if v and seq[v][-1]=='G75' and len(seq[v])>=3 and len(seq[w])>=2+int(seq[w][-1]=='G75'):
            pairs.append((w,v))


def context(w,v):
    if prev[w] and after[v]:
        return seq[prev[w]],seq[after[v]]


def locality(w,j):
    if place(w)[0]!=place(j)[0]:
        return 'across'
    if place(w)[2]!=place(j)[2]:
        return 'local'


def match(w,j):
    return int(seq[w]==seq[j]) if w and j else ''


def record(w,v,j):
    return [w,v,j,ink(w),ink(v),ink(j),ink(prev[w]),ink(after[v]),ink(prev[j]),ink(after[j]),
            match(prev[w],prev[j]),match(after[v],after[j]),int(all(map(firm,(w,v,j))))]


foot='first_run second_run single_run first_ink second_ink single_ink left_split right_split left_single right_single same_left same_right firm'
same_neighbours=defaultdict(list)
same_text=defaultdict(list)
for j in ends:
    c=context(j,j)
    if c:
        same_neighbours[c].append(j)
    same_text[seq[j]].append(j)

counts=[]
trials=[]
centres=[]
opportunities=[]
used=set()
for k,(inner,drop) in {'omit':(True,True),'ordinary':(False,False),'retain':(True,False)}.items():
    selected_pairs=[(w,v) for w,v in pairs if (seq[w][-1]=='G75')==inner]
    for scope in ('across','local'):
        framed=Counter()
        exact=Counter()
        eligible=[]
        found=[]
        firm_found=[]
        total=set()
        total_by_text=set()
        for w,v in selected_pairs:
            c=context(w,v)
            target=(seq[w][:-1] if drop else seq[w])+seq[v]
            eligible.append((seq[w],seq[v]))
            if c:
                framed['pairs']+=1
                for j in same_neighbours[c]:
                    if locality(w,j)!=scope:
                        continue
                    total.add((w,v,j))
                    same_size=len(target)==len(seq[j])
                    same_centre=seq[j]==target
                    framed['same_context']+=1
                    framed['same_size']+=same_size
                    framed['same_centre']+=same_centre
                    trials.append([scope,k,len(target),len(seq[j]),int(same_centre),*record(w,v,j)])
                    used.update([w,v,j])
            for j in same_text[target]:
                if locality(w,j)!=scope:
                    continue
                total_by_text.add((w,v,j))
                both=bool(c and context(j,j))
                exact['both_available']+=both
                same=both and c==context(j,j)
                exact['both_same']+=same
                firm_sites=all(map(firm,(w,v,j)))
                exact['firm']+=firm_sites
                exact['both_firm']+=firm_sites and both
                found.append((seq[w],seq[v]))
                if firm_sites:
                    firm_found.append(found[-1])
                centres.append([scope,k,*record(w,v,j)])
                used.update([w,v,j])
        assert len(total & total_by_text)==framed['same_centre']==exact['both_same']
        counts.append([scope,k,len(eligible),len(set(eligible)),framed['pairs'],framed['same_context'],
                       framed['same_size'],framed['same_centre'],len(found),len(set(found)),len(set(firm_found)),
                       exact['firm'],exact['both_available'],exact['both_firm']])
        if scope=='across':
            for w,v in selected_pairs:
                opportunities.append([k,w,v,ink(w),ink(v),ink(prev[w]),ink(after[v]),int(firm(w) and firm(v))])
                used.update([w,v])
used.update(ends)
used.update(x for w in list(used) for x in (prev[w],after[w]) if x)
write('summary','scope rule pair_sites pair_types pairs_with_flanks equal_flank_combinations equal_flanks_and_size complete_match central_matches central_types firm_types firm_combinations both_flanks_available both_flanks_available_firm',counts)
write('frames','scope rule expected_size single_size exact '+foot,trials)
write('centres','scope rule '+foot,centres)
write('pairs','rule first_run second_run first_ink second_ink left_ink right_ink firm',opportunities)
write('runs','word scan segment physical_row folio box before after inks parts aliases variants',(
    [w,*place(w),words[w]['folio'],words[w]['box'],words[w]['before'],words[w]['after'],
     ' '.join(str(m['id']) for m in ms),' '.join(str(m['part'] or '-') for m in ms),
     ' '.join(','.join(map(str,m['aliases'])) or '-' for m in ms),
     ' '.join(m['variant'] or m.get('returnVariant') or '-' for m in ms)]
    for w,ms in runs.items() if w in used))
write('scans','scan horizontal_runs ending_in_curl ending_in_curl_with_both_flanks',(
    [n,sum(place(w)[0]==n for w in seq),sum(place(w)[0]==n for w in ends),
       sum(place(w)[0]==n and context(w,w) is not None for w in ends)] for n in SCANS))
print('horizontal runs',len(seq),'curl final',len(ends),'both flanks on curl final',sum(context(w,w) is not None for w in ends))
print((D/'summary.tsv').read_text())

# Distinguish heavily reused locations from separate opportunities.
sizes=[]
for scope,rule,*_ in counts:
    subset=[r for r in trials if r[:2]==[scope,rule] and r[2]==r[3]]
    sizes.append([scope,rule,len(subset),len({r[5] for r in subset}),len({r[7] for r in subset}),
                  sum(r[-1] for r in subset),sum(r[4] for r in subset)])
write('length','scope rule combinations split_sites single_sites firm_combinations complete_matches',sizes)

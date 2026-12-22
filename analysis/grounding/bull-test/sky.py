"""Context on f69r. Uses census.py's inventory.tsv. Prints only.
Join eligible, consecutively indexed runs only within each segment.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

A, B = '▲■✦▼▼▷', '▲■◆▲◈'
left = '✚◆●✚'
segments = defaultdict(list)
with Path(__file__).with_name('inventory.tsv').open() as f:
    for r in csv.DictReader(f, delimiter='\t'):
        n,s,k = int(r['scan']),int(r['segment']),int(r['run'])
        if s >= 900: continue
        t = r['signs']
        if not t or '?' in t or '1' in r['tentative'] or r['flags']: t = '?'
        segments[n,s].append((k,t,r['box']))

def summary(lo,hi):
    words,adj = Counter(), Counter()
    for (n,s),runs in segments.items():
        if not lo<=n<=hi: continue
        words.update(t for _,t,_ in runs if t!='?')
        adj.update((t,u) for (i,t,_),(j,u,_) in zip(runs,runs[1:]) if i+1==j and '?' not in (t,u))
    return [sum(words.values()), words[A], words[B], sum(adj.values()), adj[A,B], adj[left[1:],A]]

print('scans, eligible, A,B, eligible same-segment pairs, AB, ◆●✚+A')
for lo,hi in [(3,120),(121,124),(125,125),(126,126),(127,134),(135,154),(155,158),(159,182),(183,213)]:
    print(lo,hi,*summary(lo,hi))
gaps=[]
for (n,s),runs in segments.items():
    text=''
    prev=None
    for k,t,box in runs:
        if prev is not None and k!=prev+1: text+='?'
        text+=t
        prev=k
    if left+A in text or (n==125 and s<=5) or (n in range(121,127) and any(t in (A,B) for _,t,_ in runs)):
        print(n,s, ' '.join(f'{k}={t}' for k,t,_ in runs))
    if n==125 and 1<=s<=4:
        gaps.extend((int(b.split()[0])-int(a.split()[2]),i) for (i,_,a),(_,_,b) in zip(runs,runs[1:]))
print('horizontal box separations at',len(gaps),'boundaries',sorted(gaps))

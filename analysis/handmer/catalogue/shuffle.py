"""Reassort endings within a leaf. Literal P0 prose tokens with two comma policies."""
import json
import re
from collections import defaultdict
from pathlib import Path
import random

HERE = Path(__file__).resolve().parent
DATA = HERE.parent/'originals/data'
bank = json.loads((DATA/'labels.json').read_text())
pages = json.loads((DATA/'pages.json').read_text())


def leaf(s):
    return re.search(r'\d+',s)[0]


def check(ed,mode,kind='P0',trials=0):
    pairs = defaultdict(set)
    for page in pages:
        for fol,lines in page.get(ed.lower(),{}).items():
            for num,typ,line in lines:
                if typ.startswith(kind) and re.search(r'\d',fol):
                    line = line.replace(',','' if mode=='join' else '.')
                    for part in line.split('|'):
                        seq = part.strip().split('.')
                        for p in zip(seq,seq[1:]):
                            pairs[p].add(leaf(fol))
    groups = defaultdict(list)
    mismatches = []
    for loc,sec,s,parts,_,w in bank[ed][mode]['table']:
        if w:
            l = leaf(loc)
            a,b = parts
            groups[l].append((a,b))
            if bool(w[2]) != bool(pairs[a,b]-{l}):
                mismatches.append(loc)
    scores = [[[int(bool(pairs[a,d]-{l})) for x,d in g] for a,c in g] for l,g in groups.items()]
    mean = sum(sum(map(sum,mat))/len(mat) for mat in scores)
    seen = sum(sum(row[i] for i,row in enumerate(mat)) for mat in scores)
    result = dict(edition=ed, mode=mode, paragraph=kind, n=sum(map(len,scores)), seen=seen,
                  exact_mean=mean, ratio=seen/mean, other_than_site=mismatches)
    if trials:
        rng = random.Random(408)
        tails = 0
        for _ in range(trials):
            total = 0
            for mat in scores:
                order = rng.sample(range(len(mat)),len(mat))
                total += sum(row[j] for row,j in zip(mat,order))
            tails += total >= seen
        result.update(draws=trials, upper=(1+tails)/(1+trials))
    return result


if __name__=='__main__':
    runs = [check(ed,k,kind,19999 if kind=='P0' else 0)
            for ed,k in [('ZL','join'),('IT','join'),('ZL','split')] for kind in ('P0','P')]
    print(runs)
    (HERE/'shuffle.json').write_text(json.dumps(runs,indent=2)+'\n')

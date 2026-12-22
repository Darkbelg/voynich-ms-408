"""Use ring-results.txt from rings.py. Diagnostic only, after the failed fit."""
from ast import literal_eval
import re
def shape(s):
    return [s.index(c) for c in s]
for row in open('ring-results.txt'):
    if row.strip() in ('ZL3b','IT2a'):
        ed=row.strip()
        spiked=False
    elif row.startswith('spiked'):
        spiked=True
    elif row.startswith('joint'):
        spiked=False
    elif row.startswith(('aries joined','taurus joined')) and not spiked:
        words=literal_eval(re.search(r'\[.*?\]', row)[0])
        if row.startswith('aries'):
            all_aries=words
            a_set=[a for a in words if len(set(a))==5]
        else:
            for rival in ('taurus','taurvs'):
                b_set=[b for b in words if shape(b)==shape(rival)]
                fits=[(a,b) for a in a_set for b in b_set if shape(a+b)==shape('aries'+rival)]
                print(ed,rival,b_set,fits)
            print('check only 3 cross-name equalities, no within-name constraints',
                  [(a,b) for a in all_aries for b in words if a[0]==b[1] and a[1]==b[3] and a[4]==b[5]])

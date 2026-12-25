"""Current book snapshot via shared inventory. One alias group per location, G13 remains whole."""
import csv, sys, hashlib
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations, product
D=Path(__file__).resolve().parent
A=D.parents[2]
sys.path.insert(0,str(A/'handmer'))
from book import collect,table,CURRENT
Q=A/'translation/labels/register.tsv'
T=A/'sentences/intervals.tsv'
B=A/'recipe-parallels/formulas/slots.tsv'
def save(name,fields,rows):
    with (D/(name+'.tsv')).open('w',newline='') as h:
        w=csv.writer(h,delimiter='\t',lineterminator='\n')
        w.writerow(fields.split());w.writerows(rows)
def j(z):return ' '.join(map(str,z))
words,runs,segments=collect()
tags={}
for s in table(CURRENT/'locations.tsv'):
    tags[int(s['scan']),int(s['ink']),int(s['part'] or 0)]=tuple(s[k] for k in ('code','variant','slants','return_variant','contact'))
def tag(m): return tags[m['scan'],m['id'],m['part'] or 0]
def cuts(ms):return tuple(i for i in range(1,len(ms)) if ms[i]['word']!=ms[i-1]['word'])
def sig(ms):return tuple(map(tag,ms))
def box(ms):return j(f(m['box'][i] for m in ms) for i,f in enumerate((min,min,max,max)))
def adjacent(x,y):
    l,t,r,s=x['box'];a,b,c,d=y['box']
    return x['panels']==y['panels'] and max(a-r,l-c,b-s,t-d)<=150
def link(ms):return j(m['id'] for m in ms)
def printable(ms):return [link(ms),j(m['part'] or '-' for m in ms),'|'.join(j(m['aliases']) for m in ms),box(ms)]

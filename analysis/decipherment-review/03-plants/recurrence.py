"""Descriptive audit. Run from this directory. Only reads the two local IVTFF files."""
import csv, re
from pathlib import Path
from collections import defaultdict

# thisisntjon s128_p72_label_partner.py lines 106–125, then alternatives and controls.
rows = """P05 f102r2.21 f18v
P06 f102r2.22 f23r
P09 f102v1.18 f19r
P11 f89v2.6 f48v
P13 f89v2.4 f40v
P18 f89r1.4 f57r
P22 f89r2.4 f35v
P23 f89r2.16 f87v
P24 f89r2.16 f87r
P25 f99r.20 f51r
P26 f99r.46 f96v
P27 f99v.2 f44r
P28 f99v.28 f34v
P29 f99v.28 f90v1
P31 f100r.2 f96v
P32 f100v.3 f13v
P33 f100v.6 f90v2
P39 f102v2.14 f36r
A23 f89r2.17 f87v
A24 f89r2.17 f87r
A26 f99r.45 f96v
A28 f99v.27 f34v
A29 f99v.27 f90v1
first f99v.28 f90v1
second f99v.28 f90v1
P30 f99v.31 f55r
local f99v.31 f99v"""
with open('recurrence.csv','w',newline='') as out:
    table = csv.writer(out)
    table.writerow('edition case source line raw_label target query H_faces strict_faces joined_faces target_strict target_joined all_strict_lines all_joined_lines'.split())
    for edition in ('ZL3b','IT2a'):
        pages = defaultdict(list)
        herbal = set()
        labels = {}
        for n,s in enumerate(Path('../../../handoff/sources/'+edition+'-n.txt').read_text().splitlines(),1):
            h = re.match(r'^<(f\w+)>.*\$I=H\b',s)
            if h: herbal.add(h[1])
            m = re.match(r'^<((f\w+)\.\d+),.(P0|Lf|Lc)>\s+(.*)',s)
            if not m: continue
            locus,page,kind,raw = m.groups()
            if kind!='P0':
                labels[locus] = n,raw
                continue
            # Treat interruption, comments, readings in brackets, and non-basic glyphs as barriers.
            body = re.sub(r'<%>|<\$>', '',raw)
            body = re.sub(r'<->','.|.',body)
            body = re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|@\d+;', '|',body)
            pages[page].append((locus,body))
        pool = sorted(herbal.intersection(pages))
        for spec in rows.splitlines():
            case,src,dst=spec.split()
            n,raw=labels[src]
            label=re.sub('<![^>]*>', '',raw)
            if case in ('first','second'): label=label.split('.')[case=='second']
            assert re.fullmatch('[a-z.]+',label) and dst in pages
            strict = re.compile('(?:^|[.,])'+label.replace('.', '[.,]')+'(?:[.,]|$)')
            def matches(p, joined):
                return sorted({loc for loc,part in pages[p] if (label.replace('.','') in re.sub('[.,]','',part) if joined else strict.search(part))})
            vals=[{p:matches(p,j) for p in pool+[dst]} for j in (False,True)]
            table.writerow([edition,case,src,n,raw,dst,label,len(pool)]+
                           [sum(bool(v[p]) for p in pool) for v in vals]+
                           [' '.join(v[dst]) for v in vals]+
                           [' '.join(x for p in pool for x in v[p]) for v in vals])

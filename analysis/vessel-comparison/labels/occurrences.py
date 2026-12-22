"""Link the existing vessel search to the published reading book, including short queries."""
import csv
import json
import re
from collections import defaultdict
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = HERE.parents[1]
BOOK = '../../reading-book/index.html#'


def token(mark):
    return '?' if mark[1]=='?' or mark[4] else chr(1024+int(mark[1][1:]))


def catalogue(selected, trials=None, endings=None):
    # The book uses inventory.cjs in parts mode, including part numbers for G13.
    data = json.loads((A/'reading-book/readings.js').read_text().split('=',1)[1].strip().rstrip(';'))
    text, positions, queries = [], [], {}
    for page in data['pages']:
        scan = page['scan']
        for n, kind, runs in page['lines']:
            for run in runs:
                w, mm = str(run[0]), run[5]
                if endings:
                    codes = tuple('?' if m[4] else m[1] for m in mm)
                    for (origin, tail), rows in endings.items():
                        if w != origin and codes[-len(tail):] == tail:
                            start = mm[-len(tail)]
                            rows.append((scan, 'f'+page['label'], n, kind, w, start[0], start[3], codes))
                if trials and len(mm) == 6:
                    codes = tuple('?' if m[4] else m[1] for m in mm)
                    if codes in trials and w != '17610401':
                        trials[codes].append((scan, mm[0][0], mm[0][3]))
                if w in selected:
                    queries[w] = mm
                for j, m in enumerate(mm):
                    text.append(token(m))
                    positions.append((scan,n,kind,w,j,len(mm),m))
            text.append('\n')
            positions.append(None)
    assert queries.keys()==selected.keys()
    labels = {p['scan']: 'f'+p['label'] for p in data['pages']}
    with (A/'translation/vessels/search.tsv').open() as f:
        previous = {r['run']:r for r in csv.DictReader(f,delimiter='\t')}
    stream = ''.join(text)
    result = {}
    for w, source in selected.items():
        mm = queries[w]
        codes = ['?' if m[4] else m[1] for m in mm]
        assert codes == source['groups'].split()
        fixed = len(mm)-codes.count('?')
        hits = defaultdict(list)
        result[w] = (mm,fixed,hits)
        if not fixed:
            continue
        pattern = ''.join('[^?\n]' if token(m)=='?' else token(m) for m in mm)
        for match in re.finditer('(?='+pattern+')',stream):
            start = match.start()
            a = positions[start]
            if a[3] == w:
                continue
            b = positions[start+len(mm)-1]
            extent = ('across' if a[3]!=b[3] else
                      'whole' if a[4]==0 and b[4]==b[5]-1 else 'part')
            if extent!='whole' and fixed<len(mm):
                continue
            span = positions[start:start+len(mm)]
            forms = ' '.join(x[6][2] or x[6][1] for x in span)
            scan,n,kind = a[:3]
            ink,part = a[6][0],a[6][3]
            where = labels[scan]
            if scan==int(source['scan']) and 'part' in where and scan in (163,179,181,182):
                where = source['folio']
            hits[extent].append((scan,where,n,kind,ink,part,forms))
        for kind in ('whole','part','across') if fixed==len(mm) else ('whole',):
            count = len(hits[kind])
            if count!=int(previous[w][kind]):
                print('Changed since earlier study',w,kind,count,previous[w][kind])
    return result


def display(w,source,result,caption):
    mm,fixed,hits = result
    scan = int(source['scan'])
    url = f'{BOOK}{scan}/{mm[0][0]}/{mm[0][3]}'
    home = f'<a href="{url}" target="_blank" rel="noopener">{source["folio"]} · original</a>'
    parts = [f'<div class="places" id="run-{w}"><div class="origin"><strong>{caption}</strong>{home}</div>']
    if not fixed:
        parts.append('No resolved signs to search.')
    elif fixed<len(mm):
        parts.append(f'{fixed} of {len(mm)} positions known. Only possible matches are shown.')
        if w=='18011301':
            parts.append(' The f83v candidate disagrees with the visible strokes at positions 2 and 4.')
    for extent, label in [('whole','Whole runs' if fixed==len(mm) else 'Possible whole runs'),
                          ('part','Inside longer runs'),('across','Across divisions')]:
        found = hits[extent]
        if not found:
            if extent=='whole' and fixed:
                parts.append('<div>'+('No other whole run.' if fixed==len(mm) else 'No compatible whole run.')+'</div>')
            continue
        count = len(set(t[0] for t in found))
        suffix = 'scan' if count==1 else 'scans'
        parts.append(f'<details><summary>{label} · {len(found)} on {count} {suffix}</summary><div class="links">')
        for s,folio,n,k,ink,p,forms in sorted(found,key=lambda r:r[0]!=scan):
            other = ' · same scan' if s==scan else ''
            href = f'{BOOK}{s}/{ink}/{p}'
            parts.append(f'<a href="{href}" target="_blank" rel="noopener" title="{forms}">'
                         f'<strong>{escape(folio)} · {k} {n}</strong>{other}'
                         f'<span>Scan {s} · ink {ink}'+(f' · part {p}' if p else '')+'</span></a>')
        parts.append('</div></details>')
    return ''.join(parts)+'</div>'

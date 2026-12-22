"""From the repository root run python3 -B analysis/reading-book/evidence/entryecho/check.py."""
import csv
import sys
from pathlib import Path
from collections import defaultdict, Counter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE.parent))
from model import book, rows, PARTS, RESERVE, trans, write

def key(sites):
    if sites and all(a.codes and a.seg == sites[0].seg for a in sites):
        return tuple(a.codes for a in sites)

def tags(window):
    return tuple(tuple(m[2] for m in a.ms) for a in window)

def details(r, i, n):
    sites = r.sites[i:i+n]
    x, y, u, v = [op(a.box[j] for a in sites) for j, op in enumerate((min,min,max,max))]
    start = sites[0]
    source = index[r.s]
    return dict(scan=r.s, folio=source['yale_label'], row=r.n, offset=i+1,
                first=start.ink, last=sites[-1].ink, x=x, y=y, u=u, v=v,
                book=f"{HERE.parents[1]}/index.html#{r.s}/{start.ink}/{start.ms[0][3]}",
                local=str(ROOT/source['file']), yale=source['yale_original_url'])

def sample(data, n):
    for scan, rr in data.items():
        starts = {r.next.n:'entry' if r.end else 'wrap' for r in rr if trans(r)}
        for r in rr:
            if r.kind != 'line' or r.bad:
                continue
            for i in range(len(r.sites)-n+1):
                if (not i and r.n not in starts) or (i and r.sites[i-1].seg != r.sites[i].seg):
                    continue
                code = key(r.sites[i:i+n])
                if code:
                    yield ('internal' if i else starts[r.n]), r, i, code

def closing(data):
    counts = Counter()
    for s, rr in data.items():
        if s in RESERVE:
            continue
        for r in rr:
            if trans(r) and len(r.sites)>=3 and (k:=key(r.sites[-3:])):
                counts[r.end, k, s] += 1
                counts[r.end, k, 0] += 1
    return counts

def study(data, left, n):
    src = defaultdict(list)
    for kind, r, i, k in sample(data, n):
        if not i and r.s not in RESERVE:
            src[kind,k].append(r)
    results = defaultdict(Counter)
    matches = defaultdict(Counter)
    for kind, r, i, k in sample(data, n):
        split = 'reserve' if r.s in RESERVE else 'development'
        by = matches[split, r.s, k[0], kind]
        total = results[split,kind]
        total['eligible'] += 1
        by['eligible'] += 1
        opens = {}
        for tag in ('entry','wrap'):
            hits = [t for t in src.get((tag,k),()) if t.s != r.s]
            opens[tag] = hits
            for threshold in (1,2):
                if len(hits)>=threshold:
                    by[tag,threshold] += 1
                    total[tag,threshold] += 1
        if not opens['entry']:
            continue
        count = len(opens['entry'])
        if n >= 6 and count >= 2:
            record = dict(split=split, length=n, kind=kind, **details(r,i,n),
                          entries=count, entry_scans=len({t.s for t in opens['entry']}),
                          wraps=len(opens['wrap']), gap='', left_entry='', left_wrap='',
                          preceding_G87='', earlier_gap='', first_tag=r.sites[i].ms[0][2])
            if i:
                record['gap'] = r.sites[i].box[0] - r.sites[i-1].box[2]
                record['preceding_G87'] = int(r.sites[i-1].codes == (87,)) if r.sites[i-1].codes else ''
                if i>=2 and r.sites[i-2].seg == r.sites[i].seg:
                    record['earlier_gap'] = r.sites[i-1].box[0] - r.sites[i-2].box[2]
                if i>=3 and (k3:=key(r.sites[i-3:i])):
                    for y, t in enumerate(('wrap','entry')):
                        record['left_'+t] = left[y,k3,0]-left[y,k3,r.s]
            for t, rr in opens.items():
                record[t+'_tag_matches'] = sum(tags(u.sites[:n]) == tags(r.sites[i:i+n]) for u in rr)
                record[t+'_inks'] = ' '.join(str(u.sites[0].ink) for u in rr)
                for u in rr:
                    witnesses[n,t,u.s,u.n] = dict(length=n, kind=t, **details(u,0,n))
            cases.append(record)
    for (split, kind), c in sorted(results.items()):
        for tag in ('entry', 'wrap'):
            for threshold in (1,2):
                a = b = size = 0
                if kind != 'entry':
                    for (group, s, initial, role), ctrl in matches.items():
                        if group != split or role != kind:
                            continue
                        entry = matches.get((split,s,initial,'entry'))
                        if entry:
                            size += entry['eligible']
                            a += entry[tag,threshold]
                            b += entry['eligible'] * ctrl[tag,threshold]/ctrl['eligible']
                scores.append(dict(length=n,split=split,source=tag,min_witnesses=threshold,
                                   test=kind,eligible=c['eligible'],hits=c[tag,threshold],
                                   matched_entries=size or '',entry_hits=a if size else '',
                                   control_expected=round(b,4) if size else ''))

if __name__ == '__main__':
    with (ROOT/'index.csv').open() as f:
        index = {int(row['order']):row for row in csv.DictReader(f)}
    data = rows(p for p in book() if p['scan'] not in PARTS|{129,130})
    left = closing(data)
    scores, cases, witnesses = [], [], {}
    for n in range(4,11):
        study(data, left, n)
    write(HERE/'scores.tsv', scores)
    write(HERE/'matches.tsv', cases)
    write(HERE/'witnesses.tsv', list(witnesses.values()))

"""Original web address of every local source image used in the review, taken from the source tables that already exist in the project. Writes results/provenance.tsv"""
import csv, json, re, sys
from pathlib import Path
csv.field_size_limit(10**8); A = Path(__file__).resolve().parents[1]; P = A.parents[1]
def rd(p): return list(csv.DictReader(open(A / p), delimiter='\t', quoting=csv.QUOTE_NONE))
need = {r['image'] for r in rd('design/deck.tsv')} | {r['image'] for r in rd('design/qcrops.tsv')} | {r['source_path'] for r in rd('design/object-controls.tsv')}
for f in ('design/pairs-ms.tsv', 'design/qcrops.tsv'): need |= set(re.findall(r'analysis/[^"\s,|;]+\.(?:jpg|png|tif|pdf)', open(A / f).read()))
for p in list((A / 'judges').glob('*.tsv')) + list((A / 'results/names').glob('*.tsv')) + list((A / 'challenges').glob('*.tsv')): need |= set(re.findall(r'analysis/[^"\s,|;()#]+\.(?:jpg|png|tif|pdf|txt|html)', open(p).read()))
need = {n for n in need if (P / n).exists() and '/packets/' not in n}; by = {}; url = {}
for n in need: by.setdefault(Path(n).name, []).append(n)
for t in sorted(P.glob('analysis/**/*')):
    if t.suffix not in ('.tsv', '.csv', '.md', '.sources', '.json') or '/packets/' in str(t) or '/dossiers/' in str(t) or '/readers/' in str(t) or t.name in ('provenance.tsv', 'claims.tsv') or not t.is_file() or t.stat().st_size > 6e6: continue
    s = open(t, errors='replace').read()
    if 'http' not in s: continue
    for l in s.split('\n'):
        if 'http' not in l: continue
        u = re.findall(r'https?://[^\s"|<>)\]]+' if t.suffix == '.tsv' else r'https?://[^\s"|<>)\],]+', l)
        if not u: continue
        for w in set(re.findall(r'[\w.\-]+\.(?:jpg|png|tif|pdf|txt|html|jpeg)', l)):
            for n in by.get(w, []):
                near = Path(n).parent.name in l or str(t.parent.relative_to(P)) in n or len(by[w]) == 1
                if near:
                    q = (2 if w in u[0] else 1) + (2 if str(t.parent.relative_to(P)) in n else 0) + (2 if n in l else 0)
                    if q > url.get(n, (0,))[0]: url[n] = (q, u[0], str(t.relative_to(P)))
# checksum of every file; institution and retrieval date from any project table that lists the same checksum, else host name and file date
import hashlib, datetime, urllib.parse, collections
sha = {n: hashlib.sha256((P / n).read_bytes()).hexdigest() for n in need}; back = collections.defaultdict(list)
for n, h in sha.items(): back[h].append(n)
who, when, seen = {}, {}, {}
for t in sorted(P.glob('analysis/**/*')):
    if t.suffix not in ('.tsv', '.csv') or not t.is_file() or t.name == 'provenance.tsv' or t.stat().st_size > 2e7 or '/packets/' in str(t): continue
    s = open(t, errors='replace').read()
    if 'sha256' not in s[:3000].lower() and not re.search(r'[0-9a-f]{64}', s[:5000]): continue
    try: rows = list(csv.DictReader(s.splitlines(), delimiter='\t' if t.suffix == '.tsv' else ','))
    except csv.Error: continue
    for r in rows:
        for v in list(r.values()):
            if isinstance(v, str) and v.strip().lower() in back:
                for n in back[v.strip().lower()]:
                    seen.setdefault(n, str(t.relative_to(P)))
                    for k, x in r.items():
                        if not k or not isinstance(x, str) or not x.strip(): continue
                        if re.search(r'institution|author|library|holder|repository', k, re.I): who.setdefault(n, x.strip())
                        if re.search(r'retriev|date_downloaded|accessed|downloaded', k, re.I) and re.match(r'\d{4}-\d\d', x.strip()): when.setdefault(n, x.strip())
L = ['file url institution_or_host retrieved sha256 recorded_in checksum_also_in'.replace(' ', '\t')]
for n in sorted(need):
    u = url[n][1] if n in url else '-'; host = urllib.parse.urlsplit(u).hostname or '-' if u != '-' else '-'
    L.append('\t'.join(re.sub(r'\s+', ' ', x) for x in (n, u, who.get(n, host), when.get(n, 'file dated ' + datetime.date.fromtimestamp((P / n).stat().st_mtime).isoformat()), sha[n], url[n][2] if n in url else '-', seen.get(n, '-'))))
open(A / 'results/provenance.tsv', 'w').write('\n'.join(L) + '\n')
print(len(need), 'files,', len(url), 'with an address,', len(who), 'with a named institution,', len(when), 'with a recorded retrieval date')

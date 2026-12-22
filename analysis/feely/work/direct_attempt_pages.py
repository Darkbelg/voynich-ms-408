#!/usr/bin/env python3
"""Apply Feely's chart to several pages, not just f78r.

For each page: literal chart key, the best fixed key obtainable from the chart,
free choice per word, and the working key implied by Feely's labels.

Pages: f1r (first text page), f57r, f58r, f67r, f76r, f77r, f77v and f79r
(same section as f78r), f108r, f111r, f113v, f114r, f115r. f78r itself is
included for comparison in multipage_checks.py. Only segments with more than
one word count as prose; standalone groups (labels) are excluded.

Outputs: direct_attempt_pages.tsv, best_fixed_keys_pages.tsv
"""
import csv, re, itertools, collections, os

ROOT = '.'
VIS = ROOT + '/analysis/dictionary/10-review/visual/symbols/words.tsv'
LAT = ROOT + '/analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt'
HERE = os.path.dirname(os.path.abspath(__file__))

ALLOWED = {
    '▲': ['F', 'O', 'B', 'V'],
    '■': ['E'],
    '◆': ['CC', 'CM', 'MC', 'MM'],
    '●': ['C', 'M'],
    '★': ['I', 'EX', 'ME'],
    '□': ['L', 'NE', 'TINC'],
    '✚': ['R'],
    '✦': ['S'],
    '◈': ['A', 'T', 'ST', 'RUM'],
    '◤': ['UND', 'UNDR', 'PERM', 'EM', 'ME', 'MER'],
}
STRICT = {'▲':'F','■':'E','◆':'MM','●':'C','★':'I','□':'L','✚':'R','✦':'S','◈':'T','◤':'UND'}
WORKING = {'▲':'F','■':'E','◆':'MM','●':'C','★':'I','□':'N','✚':'NTR','✦':'S','◈':'T','◤':'UNDU'}
PAGES = [('3','f1r'),('113','f57r'),('115','f58r'),('121','f67r'),('137','f76r'),
         ('139','f77r'),('140','f77v'),('143','f79r'),('193','f108r'),('195','f111r'),
         ('200','f113v'),('201','f114r'),('203','f115r')]

def symbols_of(s):
    out=[]; i=0
    while i < len(s):
        ch=s[i]
        if ch == '[':
            while i < len(s) and s[i] != ']':
                i += 1
            out.append('?')
        elif ch in '] .':
            pass
        elif ch in ALLOWED:
            out.append(ch)
        else:
            out.append('?')
        i += 1
    return out

def decode(s,key):
    return ''.join(key.get(ch,'?') for ch in symbols_of(s))

def free_matches(symbols, latin, prefixes):
    lists=[ALLOWED[ch] for ch in symbols_of(symbols)]
    found=set()
    def dfs(i,cur):
        if i == len(lists):
            if cur in latin:
                found.add(cur.upper())
            return
        for v in lists[i]:
            nxt=cur+v.lower()
            if nxt in prefixes:
                dfs(i+1,nxt)
    dfs(0,'')
    return found

def main():
    rows=list(csv.DictReader(open(VIS), delimiter='\t'))
    latin=set(re.findall('[a-z]+', open(LAT, encoding='utf-8', errors='ignore').read().lower()))
    prefixes=set()
    for w in latin:
        for i in range(len(w)+1):
            prefixes.add(w[:i])
    syms=sorted(ALLOWED)
    keys=list(itertools.product(*[ALLOWED[s] for s in syms]))
    out=[]; keyout=[]
    for scan, folio in PAGES:
        page=[r for r in rows if r['scan']==scan and int(r['segment'])<900]
        byseg=collections.defaultdict(list)
        for r in page: byseg[int(r['segment'])].append(r)
        prose=[r for r in page if len(byseg[int(r['segment'])])>1]
        covered=[r for r in prose if all(ch in ALLOWED for ch in symbols_of(r['symbols']))]
        lit=sum(decode(r['symbols'],STRICT).lower() in latin for r in covered)
        work=sum(decode(r['symbols'],WORKING).lower() in latin for r in covered)
        bestn=-1; bestkey=None
        for combo in keys:
            key=dict(zip(syms,combo))
            n=sum(decode(r['symbols'],key).lower() in latin for r in covered)
            if n>bestn:
                bestn=n; bestkey=key
        free=[]
        for r in covered:
            m=free_matches(r['symbols'], latin, prefixes)
            if m: free.append(r['word'])
        out.append(dict(folio=folio, scan=scan, prose_tokens=len(prose),
                        fully_covered=len(covered),
                        literal_hits=lit, literal_pct=f'{100*lit/len(covered):.1f}%' if covered else '0',
                        best_fixed_hits=bestn, best_fixed_pct=f'{100*bestn/len(covered):.1f}%' if covered else '0',
                        free_choice_words=len(free), free_choice_pct=f'{100*len(free)/len(covered):.1f}%' if covered else '0',
                        working_key_hits=work, working_key_pct=f'{100*work/len(covered):.1f}%' if covered else '0'))
        keyout.append(dict(folio=folio, scan=scan, score=f'{bestn}/{len(covered)}',
                           **{s:bestkey[s] for s in syms}))
        print(out[-1])
    with open(os.path.join(HERE,'direct_attempt_pages.tsv'),'w') as f:
        w=csv.DictWriter(f, fieldnames=list(out[0]), delimiter='\t'); w.writeheader(); w.writerows(out)
    with open(os.path.join(HERE,'best_fixed_keys_pages.tsv'),'w') as f:
        w=csv.DictWriter(f, fieldnames=list(keyout[0]), delimiter='\t'); w.writeheader(); w.writerows(keyout)

if __name__ == '__main__':
    main()

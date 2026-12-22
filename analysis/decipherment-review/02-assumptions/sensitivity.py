"""Descriptive audit. Run with Python 3. No archived code is loaded."""
from pathlib import Path
import csv, re
from collections import Counter

here = Path(__file__).resolve().parent
root = here.parents[2]
def load(book):
    data = {}
    path = root / 'handoff' / 'sources' / (book + '-n.txt')
    for num, line in enumerate(path.read_text(encoding="latin1").splitlines(),1):
        m = re.fullmatch(r'<(f\w+\.\d+),.P.>\s+(.*)',line)
        if m:
            assert m[1] not in data
            data[m[1]] = num, m[2]
    return data

def save(file, header, rows):
    with (here / file).open("w",newline="") as stream:
        out = csv.writer(stream)
        out.writerow(header.split())
        out.writerows(rows)

zl,it = load('ZL3b'),load('IT2a')
# Hold the project's firm-mode exclusions constant. Keep the apostrophe in
# intermediate strings so each affected occurrence can be traced to raw input.
audit, affected = [], []
for name, book in [('ZL3b',zl),('IT2a',it)]:
    rows = []
    for loc, (num,raw) in book.items():
        s = re.sub(r'<!.*?>|<@.*?>|<%>|<\$>','',raw)
        s = re.sub(r'\[[^]]*\]','?',s).replace('{','').replace('}','')
        for block in re.split(r'<[-~]>',s):
            words = block.split('.')
            for left,right in zip(words, words[1:]):
                a,b = left.replace("'",""),right.replace("'","")
                if not re.fullmatch('[a-z]+',a) or b not in ('aiin','daiin','ain','dain','ar','dar','al','dal'):
                    continue
                hit = (a[-1] in 'rs') == (b[0]=='a')
                marked = "'" in left+right
                rows.append((loc,a,b,hit,marked))
                if marked:
                    affected.append((name,num,loc,left,right,b,int(hit),raw))
    with (root/'analysis/aiin/occurrences.csv').open() as stream:
        expected = [(r['locus'],r['previous'],r['actual']) for r in csv.DictReader(stream) if r['transcription']==name]
    assert [r[:3] for r in rows if r[2] in ('aiin','daiin')] == expected
    for target in ['aiin','ain','ar','al']:
        for mode in ('original','exclude_apostrophe_pairs','also_require_longer_left'):
            group = [(a,b,h) for loc,a,b,h,m in rows if b in (target,'d'+target) and
                     (mode=='original' or not m) and (mode!='also_require_longer_left' or len(a)>1)]
            counts = Counter(b for a,b,h in group)
            audit.append((name,target,mode,len(group),counts[target],counts['d'+target],max(counts.values()),sum(h for a,b,h in group)))
save('sensitivity.csv','edition base policy n plain prefixed majority_hits rule_hits',audit)
save('apostrophes.csv','edition line locus left right normalized_target original_hit raw_locus_text',affected)

# Keep complete loci where deleting only separators leaves identical streams.
# Anchor each match to the exclusive end offset of aiin in that common stream.
def clean(s):
    return s.replace('<%>','').replace('<$>','')
def flat(s):
    return s.replace('.','').replace(',','')
def score(s):
    out = {}
    pos = 0
    prev = ''
    for token in s.split('.'):
        pos += len(flat(token))
        if token in ('aiin','daiin') and prev and ',' not in prev:
            guess = 'aiin' if prev[-1] in 'rs' else 'daiin'
            out[pos] = (prev,token,int(guess==token))
        prev = token
    return out
aligned = []
eligible = 0
for loc,(znum,zraw) in zl.items():
    if loc not in it: continue
    inum,iraw = it[loc]
    z,i = clean(zraw),clean(iraw)
    if not re.fullmatch('[a-z.,]+',z+i) or flat(z)!=flat(i): continue
    eligible += 1
    zs,ins = score(z),score(i)
    for end in sorted(zs.keys() | ins.keys()):
        aligned.append((loc,znum,inum,end,*zs.get(end,('','','')),*ins.get(end,('','','')),zraw,iraw))
save('aligned.csv','locus ZL_line IT_line end ZL_left ZL_target ZL_hit IT_left IT_target IT_hit ZL_raw IT_raw',aligned)
print('eligible loci',eligible,'of',len(zl.keys() & it.keys()),'shared paragraph loci')
print('pairs and outcomes',Counter((r[5],r[8],r[6],r[9]) for r in aligned))

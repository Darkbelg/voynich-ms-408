"""Preserve original book records, plus gap and observation columns."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import corpus as c
book=c.pages()
words={int(r['word']):r for r in c.rows(c.VIS/'words.tsv')}
positions={int(r['ink']):r for r in c.rows(c.VIS/'locations.tsv') if r['scan'] in ('138','155')}
data=[]
observations=[(138019017,3,'G3a favoured'),(138019025,2,'G3b'),(138019036,1,'G3b'),(138019049,2,'G3b'),(155005001,3,'G3b possible'),(155005018,2,'G3a possible'),(155005040,1,'left uncertain')]
for n,start,end in [(138,138019015,138019055),(155,155005001,155005047)]:
    line=next(l for l in book[n] if any(m.ink==start for m in l))
    for j,m in enumerate(line):
        if not start<=m.ink<=end:continue
        nx=line[j+1] if j+1<len(line) else None
        first=''
        for code,cups,tip in observations:
            if code<=m.ink<code+cups+3:first=([tip]+['G296']*cups+['G64','G75'])[m.ink-code]
        if m.ink==155005037:first='possible cup, unresolved'
        data.append(dict(**positions[m.ink],first=first,book_break=words[m.word]['after'] if m.after else '',trial=m.trial,box_gap=nx.box[0]-m.box[2] if nx else '',next_ink=nx.ink if nx else ''))
c.save('other-b/positions.tsv',data)

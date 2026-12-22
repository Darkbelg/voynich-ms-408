"""Add book coordinates and division measures to the independent assessments."""
import sys,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import corpus as c
book=c.pages()
words={int(r['word']):r for r in c.rows(c.VIS/'words.tsv')}
positions={int(r['ink']):r for r in c.rows(c.VIS/'locations.tsv') if r['scan'] in ('83','202')}
cases=[
 (83,83010001,83010004,'G2 G87 G3b G75','clear',48),
 (83,83010005,83010007,'G64 G87 G54','clear',38),
 (83,83010008,83010011,'G3a G5 G296 G87','clear',48),
 (83,83010012,83010014,'G4 G87 G63','clear',63),
 (83,83010015,83010018,'G87 G3b G87 G54','clear',43),
 (83,83010019,83010021,'G4 G87 G54','clear',35),
 (83,83010022,83010024,'G2 G87 G54','stem',52),
 (83,83011001,83011003,'G5 G87 G54','possible',17),
 (83,83011004,83011005,'G64 G13.1','end',''),
 (202,202015001,202015005,'G87 G2 G296 G64 G13.1','clear',26),
 (202,202015006,202015009,'G2 G296 G64 G75','clear',30)]
data=[]
for scan,a,b,initial,division,gap in cases:
    l,i=next((l,i) for l in book[scan] for i,m in enumerate(l) if m.ink==a)
    ms=l[i:i+b-a+1]
    assert [m.ink for m in ms]==list(range(a,b+1))
    for j,(m,v) in enumerate(zip(ms,initial.split(),strict=True)):
        r=positions[m.ink]
        nx=l[i+j+1] if i+j+1<len(l) else None
        data.append(dict(**r,first=v,end_proposed=division if m.ink==b else '',first_end_gap=gap if m.ink==b else '',book_break=words[m.word]['after'] if m.after else '',trial=m.trial,box_gap=nx.box[0]-m.box[2] if nx else '',next_ink=nx.ink if nx else '',expanded=json.dumps(m.components)))
c.save('line-a/positions.tsv',data)

"""Generate offline examples from the same visual projection as the scores."""
from study import *
examples=[
('Star and no star', 'The previous line stops early in both passages. Look for a single long shaft with a high loop reaching to the right.',
 (200,7,'A red centre beside the new row. The line above stops at x1350. The next reaches x2428.'),
 (199,25,'No star at this level. The preceding row ends at x1194. The double bar over the new row is easy to follow.')),
('Two similar openings', 'Two rows on the same leaf start with the same three groups. Look farther along the line before assigning a meaning.',
 (137,30,'The first bar reaches over several smaller strokes. More G7 shapes appear within this same line.'),
 (137,35,'The first three groups recur. The following shapes differ. These two examples share a page and a writing style.')),
('Counterexamples', 'The simple rule fails in both directions. The visual index preserves crossings separately.',
 (135,65,'The preceding row extends just as far. This G7 would be a false alarm if every G7 meant a new entry.'),
 (138,10,'The row expands, yet it begins with G6. Its upper outline resembles G7 and a stroke crosses a lower bar.')),
('The two-shaft alternative', 'A single leaf in the early section shows both forms at similar changes in line width. G3 is common here.',
 (91,6,'Two shafts reach the writing line under a shared top. The current book gives this form G3.'),
 (91,11,'One shaft and a shorter arm. The book gives this G7. The plant leaves a clear field for the line above.')),
('A star between rows','The height of the small strokes assigns this pale star to line 28. Following the upper ink and the right edge suggests line 29.',
 (196,28,'The star centre sits closer to this row’s low strokes. The row ends early.'),
 (196,29,'The tall first form reaches toward the star. This alignment would move a G7 from the comparison rows into the starred set.')),
('A difficult last page','Neither opening has a corresponding margin star. A full-page reader favoured a new block at 31 and continuation at 37.',
 (205,31,'The gap above is unusually large. This possible break falls outside the 110-pixel limit of the local test.'),
 (205,37,'A second high opening after a full row. An impressive first outline alone does not settle the division.')),
('Inside a line', 'The highlighted sign is number 26 in each row. Neither row starts with G7. The estimated space above both positions is 33.5 pixels.',
 (137,42,'The previous row ends at x1918. The highlighted G7 lies well underneath that writing. A descending stroke from above meets the left of the bar. The exact join is unclear.',26),
 (137,45,'The previous row reaches x2290. The comparison position is also under writing, 49 pixels farther left on the page. Here the index shows a small loop.',26))]
pgs=pages(sorted({n for _,_,*pair in examples for n,*_ in pair}))
def card(n,i,note,focus=1):
    row=pgs[n][i]
    ref=FACES[n]
    m=row.m[0]
    # Keep both the short line and the possible restart visible.
    left=max(0,min(row.x,row.prev.x)-222)
    right=min(int(ref['width']),max(row.right,row.prev.right)+120)
    top=max(0,int(min(row.y-186,row.prev.y-110,min(a.box[1] for a in row.m+row.prev.m)-20)))
    bottom=min(int(ref['height']),int(max(row.y+121,max(a.box[3] for a in row.m)+40)))
    marks=[];parts=Counter()
    for pos,a in enumerate(row.m):
        parts[a.id]+=1
        marks.append([a.id,a.code,a.variant,a.sign,a.doubt,a.box,parts[a.id]])
    return dict(scan=n,folio=ref['yale_label'],row=i,focus=focus,box=[left,top,right-left,bottom-top],
        src=ref['file'],yale=ref['yale_original_url'],marks=marks,y=row.y,note=note,
        prior=row.prev.right,x=row.x,end=row.right)
items=[dict(title=title,description=description,cards=[card(*a),card(*b)]) for title,description,a,b in examples]
stars=defaultdict(list)
hits={(r['scan'],r['row']):int(r['first_ink']) for r in read(OUT/'lines.tsv')}
for d in read(OUT/'stars.tsv'):
    n=int(d['scan'])
    stars[n].append([float(d['x']),float(d['y']),d['fill'],int(d['row']),hits.get((d['scan'],d['row']))])
stars=[dict(n=n,folio=FACES[n]['yale_label'],items=s,held=n in TEST,src=FACES[n]['file'],yale=FACES[n]['yale_original_url']) for n,s in stars.items()]
(ROOT/'examples.js').write_text('const pairs='+json.dumps(items,ensure_ascii=False)+';\nconst stars='+json.dumps(stars)+';\n')

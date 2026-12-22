from pathlib import Path
import csv,collections
p=Path(__file__).parent
def read(n):
 with (p/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def save(n,rows):
 with (p/n).open('w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
edits=sum((read(f'm{i}/edits.tsv') for i in range(1,7)),[])
edits.append(dict(zip(edits[0],['130','draw','M17 M18',4236,1222,4346,1584,90,'One pale arc with small low loops and raised strokes above two heads.','Fold. Previous frames overlap on the same ink. Head and star touch the lower edge when turned.'])))
save('edits.tsv',sorted(edits,key=lambda r:r['scan']))
reviews={r['scan']:r for i in (1,2) for r in read(f'm{i}/review.tsv')}
reviews['128']['outstanding']+=' Facing strip repeats 129 outer ring.'
reviews['127']['outstanding']+=' Blue and green spokes at left repeat 126.'
reviews['130']=dict(scan=130,checked='Full spread overlay, both halves in overlapping native blocks, hubs, tiers, fold, hole and seam. Joined overlapping M17 and M18.',outstanding='Shadow between two added arc fragments. M19 shows underlying writing. M23 may be a star tip. Small ruled rectangle near x6150 y1390 and faint arc near x7700 y1060 unresolved.')
reviews['131']=dict(scan=131,checked='Full spread overlay, both wheels in continuous TIFF blocks, turned views and seam.',outstanding='Crease obscures G2.22, G2.27 and parts of G2.24–25. Right rim faint near M8 M9 M13 M16 G33.8 and M20. Seam around x3530 too faint to separate overlapping arcs reliably.')
save('review.tsv',[reviews[str(n)] for n in range(127,133)])

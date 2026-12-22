from prepare import *
from nominate import nominate,cards
from pathlib import Path
with open('fresh.csv','w') as f,open('fresh-sources.md','w') as g:
    print('# Additional Yale sources · 2026-12-17\n\nBeinecke MS 408, Yale University Library. Indexed TIFFs, accessed locally today, original retrieval dates unknown. Same geometry as the blind rule. Coordinates in [fresh.csv](fresh.csv) are absolute. No enlargement.\n',file=g)
    w=csv.writer(f);w.writerow('scan id x y'.split())
    for s in [5,63,107,137,167,185]:
        r=index[s]; p=root/r['file']; n=nav[s]
        assert s in dev and hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
        im=Image.open(p)
        box=(200,100,im.width-200,1100)
        crop=im.crop(box)
        pts=nominate(crop)
        for j,(x,y) in enumerate(pts,1):w.writerow([s,j,x+200,y+100])
        print(s,len(pts))
        cards(crop,pts).save(f'cards/s{s}.png')
        print(f"- [Cards {s}](cards/s{s}.png) · [{s} f{n['panel']}]({p}) {box} · [Yale {r['image_id']}]({r['yale_original_url']}) · SHA-256 `{r['sha256']}`",file=g)

"""Derive inspection crops from ordinary Yale colour photographs."""
from PIL import Image
from pathlib import Path
import csv, hashlib
P=Path(__file__).resolve().parent
A=P.parents[2]
S={int(r['order']):r for r in csv.DictReader(open(A/'dictionary/10-review/corpus/sources.csv'))}
regions={136:[('short',(1610,1440,1840,1580)),('rival',(710,1380,980,1550)),('long',(1280,590,1605,806)),('row',(420,1150,2400,1730)),('above',(500,250,2420,1080))],135:[('front',(1620,2280,2060,2540)),('front-row',(350,2110,2650,2690))],35:[('training',(975,380,1370,630)),('training2',(1330,810,1740,1160)),('page',(150,200,2700,1550))],38:[('other',(1750,460,2115,786))],203:[('late',(1970,610,2400,960))]}
with (P/'photos.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n');w.writerow(['name','scan','folio','box','factor','file','institution','retrieved','sha256','yale_original_url'])
 for s,rr in regions.items():
    r=S[s];f=A.parent/r['file']
    assert f.exists(), f
    assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
    with Image.open(f) as im:
      for name,box in rr:
        crop=im.crop(box);k=3 if crop.width<500 else 1
        crop.resize((crop.width*k,crop.height*k),Image.Resampling.LANCZOS).save(P/(name+'.png'))
        w.writerow([name,s,r['yale_label'],' '.join(map(str,box)),k,*[r[h] for h in ('file','institution','retrieved','sha256','yale_original_url')]])

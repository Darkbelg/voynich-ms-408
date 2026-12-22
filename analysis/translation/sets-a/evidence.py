from pathlib import Path
import csv,hashlib
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
R=D.parents[2]
with (R/'index.csv').open() as f:
    rows=[row for row in csv.DictReader(f) if 121<=int(row['order'])<=126]
with (D/'sources.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['scan','folio','local','original','institution','retrieval','inspected','sha256','size'])
    for row in rows:
        path=R/row['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256']
        img=Image.open(path)
        scan=int(row['order'])
        w.writerow([scan,row['yale_label'],'../../../'+row['file'],row['yale_original_url'],'Yale University Library, Beinecke MS 408','pre-existing, date not in index','2026-12-22 UTC',row['sha256'],str(img.size)])
        img.resize(tuple(round(x/4) for x in img.size)).save(D/f'{scan}.jpg',quality=95)

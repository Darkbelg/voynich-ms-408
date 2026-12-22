from pathlib import Path
import csv, hashlib
from PIL import Image
here=Path(__file__).resolve().parent
root=here.parents[1]
scans={r["yale_label"]:r for r in csv.DictReader(open(root/'index.csv'))}
def panel(code,folio,x,y,w,h,selection):
    rec=scans[folio]
    src=root/rec["file"]
    with Image.open(src) as f:
        assert x+w<=f.width and y+h<=f.height
        f.crop((x,y,x+w,y+h)).save(here/'blind'/(code+'.png'))
    return (code,folio,x,y,w,h,selection,rec['file'],rec['sha256'],rec['yale_original_url'])
if __name__=='__main__':
    with (here/'cards.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(('id','folio','x','y','width','height','selection','source','sha256','yale'))
        for data in [('A','103r',125,360,950,740,'fixed'),('B','111r',156,650,575,435,'near'),('C','8v',460,310,1190,310,'wide'),('D','113r',122,2180,570,750,'stack'),('E','104v',125,360,950,740,'fixed')]:
            w.writerow(panel(*data))

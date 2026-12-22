"""Find combined-index records intersecting an original scan rectangle."""
import argparse, json
from combine import L, OUT, table
from locate import locate

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('scan',type=int)
    p.add_argument('box',type=int,nargs=4)
    args=p.parse_args()
    src=next((s for s in table(L/'scans.csv') if int(s['scan'])==args.scan),None)
    x,y,X,Y=args.box
    if not src or not (0<=x<X<=int(src['width']) and 0<=y<Y<=int(src['height'])):
        p.error('supply a scan number and valid original rectangle')
    for r in locate(OUT,args.scan,args.box):
        print(json.dumps(r))

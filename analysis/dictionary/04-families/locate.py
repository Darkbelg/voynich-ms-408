"""Find indexed proposals at an original half-open rectangle, including exclusions."""
import argparse, json
from build_index import HERE,B,rows
from joins import touches
from retrieve import unpack

def locate(base,scan,box):
    padding={line.split('\t')[0] for line in (base/'padding.tsv').read_text().splitlines()}
    with (base/'catalogue.tsv').open() as meta:
        next(meta)
        for line in meta:
            if line.split('\t',2)[1]!=str(scan):
                continue
            r=unpack(line.rstrip('\n'))
            if touches(box,r['box']):
                if r['id'] in padding:
                    r['block']='white-margin'
                yield r

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('scan',type=int)
    p.add_argument('box',type=int,nargs=4)
    args=p.parse_args()
    src=next((s for s in rows(B/'sources.jsonl') if s['scan']==args.scan),None)
    x,y,X,Y=args.box
    if not src or not (0<=x<X<=src['width'] and 0<=y<Y<=src['height']):
        p.error('supply a development scan and valid original rectangle')
    for r in locate(HERE/'development',args.scan,args.box):
        print(json.dumps(r))

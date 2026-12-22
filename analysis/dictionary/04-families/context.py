"""Original 1:1 contexts of the preselected anchors and retrieved neighbours."""
import json
from PIL import Image
from build_index import B, HERE, rows

D=HERE/'development'
sources={r['scan']:r for r in rows(B/'sources.jsonl')}
res={(r['query_id'],r['query_angle']):r for r in rows(D/'results.jsonl')}
with (D/'contexts.jsonl').open('x') as out:
    for scan,key in ((14,'b-s014-001-0-116@58+3'),(55,'b-s055-001-0-268@35+3')):
        q=res[key,0]
        parts=[q['query'],*q['hits'],res[key,180]['hits'][0]]
        sheet=Image.new('RGB',(480*2,300*4),'white')
        for n,r in enumerate(parts):
            src=sources[r['scan']]
            a,b,c,d=r['box']
            x=max(0,min((a+c)//2-240,src['width']-480))
            y=max(0,min((b+d)//2-150,src['height']-300))
            box=[x,y,x+480,y+300]
            with Image.open(HERE.parents[2]/src['source']) as original:
                sheet.paste(original.crop(box),(480*(n%2),300*(n//2)))
            print(json.dumps(dict(anchor=scan,slot=n,id=r['id'],scan=r['scan'],box=r['box'],
                                  context=box,source=src['source'],url=src['url'])),file=out)
        sheet.save(D/f'context{scan}.png')

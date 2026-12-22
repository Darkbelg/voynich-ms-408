"""Original 1:1 contexts. Positions in the JSON file use zero-based row-major order."""
from PIL import Image
from combine import HERE,OUT,L,ONE,table,rows,emit

def contexts():
    regions={r['id']:r for r in table(L/'regions.csv')}
    queries=list(rows(OUT/'additional-ranked.jsonl'))[:4]
    parts=[queries[2]['query'],queries[1]['hits'][0],*queries[2]['hits'][:3],queries[3]['hits'][0]]
    sheet=Image.new('RGB',(1040,1080),'white')
    with (OUT/'contexts.jsonl').open('x') as out:
        for n,r in enumerate(parts):
            src=regions[r['parent']]
            a,b,c,d=r['box']
            with Image.open(ONE/src['source']) as original:
                x=max(0,min((a+c)//2-260,original.width-520))
                y=max(0,min((b+d)//2-180,original.height-360))
                box=[x,y,x+520,y+360]
                sheet.paste(original.crop(box),(520*(n%2),360*(n//2)))
            emit(out,dict(slot=n,id=r['id'],scan=r['scan'],box=r['box'],context=box,
                          image_id=r['image_id'],source='../'+src['source'],
                          url='https://collections.library.yale.edu/download/tiff/'+r['image_id']))
    sheet.save(OUT/'context10.png')

if __name__=='__main__':
    contexts()

"""Generate small inspection sheets directly from the Yale TIFFs. Run from repository root."""
import csv, json, sys
from pathlib import Path
from collections import defaultdict, Counter
from PIL import Image,ImageDraw,ImageFont
Image.MAX_IMAGE_PIXELS = None
base=Path('analysis/dictionary/10-review/visual/symbols/current')
def table(p):
    with open(p, encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=',' if str(p).endswith('csv') else '\t')
sources={int(r['order']):r for r in table('index.csv')}
def inventory():
    m=json.loads(Path('analysis/parallel/lines/map.js').read_text().split('=',1)[1].strip().rstrip(';'))
    rows={w:(y,i) for s,v in m.items() for y,seq in v['rows'].items() for i,w in enumerate(seq)}
    data=defaultdict(list)
    for r in table(base/'locations.tsv'):
        if r['status'] in ['separate','folio']:continue
        scan=int(r['scan'])
        r['xy']=list(map(int,r['box'].split()))
        r['row'],r['run']=rows.get(int(r['word']),('',-1))
        data[scan].append(r)
    for s,ls in data.items():
        seg=Counter()
        line=Counter()
        for r in ls:
            seg[r['segment']]+=1
            r['pos']=seg[r['segment']]
            if r['row']:
                line[r['row']]+=1
                r['linepos']=line[r['row']]
            else:r['linepos']=0
    return data
ranges=[(3,30),(31,60),(61,90),(91,116),(117,126),(127,134),(135,148),(149,158),(159,175),(176,189),(190,206)]
def extra(r):
    a,b,c,d=r['xy']
    return r['code'] in ('G7','G6') or ((c-a>=110 or d-b>=112) and r['code']!='G13')
def sheets(directory):
    data=inventory()
    out=Path(directory)
    out.mkdir(exist_ok=True,parents=True)
    font=ImageFont.truetype("DejaVuSans.ttf",15)
    for k,(lo,hi) in enumerate(ranges,1):
        for kind in ['start','extra']:
            ls=[r for s in range(lo,hi+1) for r in data[s] if (r['pos']==1 or r['linepos']==1 if kind=='start' else extra(r))]
            name=f'{kind}{k:02}'
            print(name,len(ls),flush=True)
            pic=None
            scan=None
            with open(out/f'{name}.tsv','w') as f:
                print('sheet','cell','scan','folio','segment','ink','box','file',sep='\t',file=f)
                for j,r in enumerate(ls):
                    a,b,c,d=r['xy']
                    if scan!=int(r['scan']):
                        scan=int(r['scan'])
                        if pic:pic.close()
                        pic=Image.open(sources[scan]['file'])
                    sheet,i=divmod(j,48)
                    if i==0:
                        board=Image.new('RGB',(6*304,8*211),'#f4f3ea')
                        draw=ImageDraw.Draw(board)
                    x=i%6*304
                    y=i//6*211
                    w=max(300,c-a+115,round((d-b+65)*300/186))
                    h=round(w*186/300)
                    left=a-62
                    top=d-h+41
                    tile=pic.crop((left,top,left+w,top+h))
                    if tile.size!=(300,186):tile=tile.resize((300,186),Image.Resampling.LANCZOS)
                    board.paste(tile,(x+2,y+22))
                    draw.text((x+3,y+1),f"{scan}.{r['segment']}    #{r['ink']}",font=font,fill='#152d2d')
                    draw.line((x+2+round(62*300/w),y+20,x+2+round((62+c-a)*300/w),y+20),fill='#b34201',width=3)
                    draw.line((x,y+22+round((d-top)*186/h),x+2,y+22+round((d-top)*186/h)),fill='#b34201',width=4)
                    print(sheet+1,i+1,scan,r['folio'],r['segment'],r['ink'],r['box'],sources[scan]['file'],sep='\t',file=f)
                    if i==47 or j==len(ls)-1:
                        board.crop((0,0,board.width,(i//6+1)*211)).save(out/f'{name}-{sheet+1:02}.jpg',quality=95,subsampling=0)
                if pic:pic.close()
if __name__=='__main__':sheets(sys.argv[1])

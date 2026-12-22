from assembly import *
from PIL import ImageDraw
data=[];tiles=[]
for l in Path('gap-notes.txt').read_text().splitlines():
 r,n,line,order,*coords=l.split();x,y,X,Y=map(int,coords)
 matches=[d for d,p in records(r) if d['scan']==n and d['line']==line and d['order']==order]
 corrected=(r,n,line,order)==('05','79','2','2')
 assert len(matches)==1 and int(matches[0]['gap_px'])==(34 if corrected else X-x),(l,matches)
 d=matches[0]
 with Image.open(by_scan[n]['local']) as im:
  tile=Image.new('RGB',(350,130),'white');left=(x+X)//2-175
  tile.paste(im.crop((left,y-39,left+350,y+61)),(0,20))
  pen=ImageDraw.Draw(tile);pen.text((0,0),f'{r} / {n} / {line} / {order}   {x} to {X}   {X-x} px',fill='black',font_size=14)
  for a in [x-left,X-left]:
   for b in [46,59+Y-y]:pen.line((a,b,a,b+12),fill='red')
  tiles.append(tile)
 data.append(dict(reader=r,scan=n,line=line,after=order,x0=x,y0=y,x1=X,y1=Y,gap_px=X-x,side='following toward increasing x',method='PIL L per column minimum >=140' if r=='08' else 'visual estimate',raw_gap=d['gap_px'],note='corrected by reader from x641 to x627' if corrected else '',report=f'readers/{r}/report.md'))
board=Image.new('RGB',(1400,130*((len(tiles)+3)//4)),'white')
for j,tile in enumerate(tiles):board.paste(tile,(j%4*350,j//4*130))
board.save('reader-gaps.png')
write('reader-gaps.csv',data)

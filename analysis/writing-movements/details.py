"""Follow-up windows after the initial readings, including three neighbouring-study leads."""
from crossings import *
def main():
 # Yale centre and corresponding upright raw approximate centre. Ruler marks not on the ink.
 tiles=[('47r','Pale return',790,657,1776,2025),
        ('26r','Solid tip',473,419,865,1515),
        ('26r','Possible link (D4)',1536,923,2824,2444),
        ('26r','Stem crossing (D6)',1376,1235,2523,3021),
        ('47r','Leaf edge (E3)',1546,825,3240,2333),
        ('47r','Return (E6)',1669,858,3475,2396)]
 out=Image.new('RGB',(1490,1680),'white');d=ImageDraw.Draw(out)
 def label(x,y,t,k=18):d.text((x,y),t,'#20313a',font_size=k)
 label(20,14,'Ink, missing links and contours',28)
 for i,t in enumerate(['Location','Yale','450RB','625RD','365UV','940IR']):label(18+245*i,66,t)
 for j,(f,t,X,Y,x,y) in enumerate(tiles):
  sy=105+251*j
  label(18,sy+40,f+'   '+t,19);label(18,sy+81,'Yale  '+str((X,Y)),16)
  label(18,sy+112,'Upright  '+str((x,y)),16)
  out.paste(page(f).crop((X-62,Y-62,X+62,Y+62)).resize((235,235)),(257,sy))
 for b,col in zip(['001','006','007','012'],[2,3,4,5]):
  for f in ['26r','47r']:
   a=raw(f,b)
   for j,(fol,t,X,Y,x,y) in enumerate(tiles):
    if fol!=f:continue
    tile=gray(a[y-118:y+118,x-118:x+118]);out.paste(tile.resize((235,235)),(12+245*col,105+251*j))
 label(15,1612,'Approximate matching windows, 1st to 99th percentile per raw detail. The 940IR column can be very low signal.',18)
 label(15,1645,'The Lazarus Project and The Chester F. Carlson Center for Imaging Science at Rochester Institute of Technology   |   Beinecke Rare Book & Manuscript Library MS 408, ff. 26r, 47r',14)
 out.save('details.png')
def excerpts():
 rows=[]
 for f,b in __import__('passages').boxes.items():
  from passages import pages
  r=pages[f];rows.append({**{k:r[k] for k in ['yale_label','image_id','file','width','height','sha256','yale_original_url']},'window':str(b)})
 write('yale',rows)
 with open('editions.txt','w') as out:
  for key in ['ZL3b-n','IT2a-n']:
   p=root/'handoff'/'sources'/(key+'.txt');print('From',p.name,file=out)
   for f in ['26r','47r','80r','106r','81r']:
    lines=[line for line in p.read_text().splitlines() if line.startswith('<f'+f+'.') and 'P0>' in line]
    assert len(lines)>=3
    for line in lines[:3]:print(line,file=out)
if __name__=='__main__':main();excerpts()

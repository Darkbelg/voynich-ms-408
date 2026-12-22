from pathlib import Path
from PIL import Image,ImageDraw
from csv import DictReader
R=Path('../..')
idx={r['yale_label']:r for r in DictReader(open(R/'index.csv'))}
eligible=sorted([int(t['folio']) for t in DictReader(open('setup/frame.csv')) if t['reason']=='candidate'])
for j0 in range(0,len(eligible),8):
    sheet=Image.new('RGB',(1410,8*254),'white')
    for j,n in enumerate(eligible[j0:j0+8]):
        im=Image.open(R/idx[str(n)+'r']['file']).convert('RGB');w,h=im.size
        y={2:300,38:2040,49:1150,53:2000}.get(n,150)
        for l,t,r,b,ox,s in [(100,y,1500,y+560,0,0.42),(0,h-810,w,h,603,0.277)]:
            small=im.crop((l,t,r,b)).resize((round((r-l)*s),round((b-t)*s)))
            pen=ImageDraw.Draw(small)
            for x in range(100,3001,100):
                xx=round((x-l)*s);pen.line((xx,0,xx,small.height),fill='#537b89' if x%500==0 else '#ae9f97',width=1)
                if (x%200==0 if not l else True): pen.text((xx,0),str(x),fill='blue')
            for yy in range(100,3950,100):
                py=round((yy-t)*s);pen.line((0,py,small.width,py),fill='#447a7d',width=1)
                pen.text((0,py-10),str(yy),fill='black'); pen.text((small.width-28,py-10),str(yy),fill='black')
            sheet.paste(small,(ox,j*254+15))
        ImageDraw.Draw(sheet).text((0,j*254),str(n)+'r   '+str((w,h))+'   top starts '+str(y),fill='black')
    sheet.save('setup/grid'+str(j0)+'.jpg',quality=90)

from PIL import Image,ImageDraw
import csv
source='../../medieval-reference/cases/padua/originals/p0{}.jpg'
sheet=Image.new('RGB',(1400,12*266),'white')
d=ImageDraw.Draw(sheet)
for i,(name,pg,*bb) in enumerate(list(csv.reader(open('loci.tsv'),delimiter='\t'))[1:]):
    row=Image.open(source.format(pg)).crop(list(map(int,bb)))
    d.text((0,266*i+10),name+' p0'+pg,fill='black')
    sheet.paste(row.resize((row.width*3,row.height*3),Image.Resampling.LANCZOS),(100,266*i))
sheet.crop((0,0,1130,266*6)).save('first.jpg',quality=95)
sheet.crop((0,266*6,1130,266*12)).save('last.jpg',quality=95)
source7='../../north-italy/zodiac/originals/vat4087/{:04}.jpg'
sheet=Image.new('RGB',(1400,12*130),'white')
d=ImageDraw.Draw(sheet)
for i,(name,pg,*bb) in enumerate(list(csv.reader(open('loci7.tsv'),delimiter='\t'))[1:]):
    row=Image.open(source7.format(int(pg))).crop(list(map(int,bb)))
    d.text((0,130*i+10),name+' '+pg,fill='black')
    sheet.paste(row,(90,130*i))
sheet.save('second.jpg',quality=95)
Image.open(source7.format(150)).crop((410,536,775,2287)).save('table.jpg',quality=95)
for n,bb in [(435,(150,805,868,1190)), (437,(518,184,856,500))]:
    a=Image.open(source.format(n)).crop(bb)
    a.resize((a.width*2,a.height*2),Image.Resampling.LANCZOS).save(f'med{n}.jpg',quality=95)

from order import *
from PIL import Image,ImageDraw
idx={int(x['order']):x for x in read(OUT/'../../../index.csv',',')}
def pix(s):return Image.open(OUT/'../../..'/idx[s]['file'])
used=set()
def save(selected,name):
    sheet=Image.new('RGB',(1400,len(selected)*250),'white')
    d=ImageDraw.Draw(sheet)
    for row,h in enumerate(selected):
        for col,item in enumerate(h['destinations'].split()):
            s=int(item.split(':')[0])
            used.add(s)
            x,y,r,b=map(int,item.split('[')[-1].rstrip(']').split(','))
            l=(x+r)//2-350
            t=(y+b)//2-110
            sheet.paste(pix(s).crop((l,t,l+700,t+220)),(col*700,row*250+30))
            d.text((col*700+5,row*250+4),str(h['band'])+' '+item,fill='black')
            for i in [x,r]:
                u=i-l+col*700
                d.line((u,row*250+22,u,row*250+29),fill='red',width=2)
    sheet.save(OUT/(name+'.png'))
hits=read(OUT/'new-hits.tsv')
sel=[h for h in hits if h['method']=='base' and h['target']=='herbal']
save([dict(h,destinations=h['labels']) for h in sel],'captions')
save(sel,'forward')
save([h for h in hits if h['method']=='base' and h['target'] in ['near','stars'] or h['method']=='group' and h['target']=='herbal'],'other')
save([h for h in read(OUT/'reverse.tsv') if h['method'] in ('base','group')],'back')
for n,(s,box) in enumerate([(179,(350,215,2230,1610)),(180,(270,80,2880,990)),(181,(180,80,2860,1190)),(189,(120,780,2450,1490))]):
    im=pix(s).crop(box)
    im.thumbnail((1300,950))
    im.save(OUT/('context-%s.jpg'%s),quality=92)
table(OUT/'yale.tsv',[idx[s] for s in sorted(used)])
w=Image.new('RGB',(420,510))
for i,(scan,box) in enumerate([(181,(1290,430,1500,600)),(181,(1740,430,1950,600)),(189,(1580,980,1790,1150)),(189,(1840,1100,2050,1270)),(34,(1430,1310,1640,1480)),(35,(630,590,840,760))]):
    w.paste(pix(scan).crop(box),(i%2*210,(i//2)*170))
w.resize((1260,1530)).save(OUT/'detail.png')
shelf=OUT/'../../manuscript-shelf'
canon=[row for row in read(shelf/'sources.tsv') if row['local'] in [f'originals/canon408/{v:04d}.jpg' for v in [23,24,25,26,27,166]]]
table(OUT/'canon.tsv',canon)
sheet=Image.new('RGB',(1020,600))
im2=Image.open(shelf/'originals/canon408/0166.jpg')
for j,(y,x,z) in enumerate([(955,0,615),(953,0,1030),(1055,918,290),(982,916,690),(1075,915,1070)]):
    i=23+j
    im=Image.open(shelf/f'originals/canon408/{i:04d}.jpg')
    sheet.paste(im.crop((355,y-65,1000,y+55)),(0,120*j))
    sheet.paste(im2.crop((x,z-50,x+210,z+22)).resize((350,120)),(655,120*j))
    im.thumbnail((420,700))
    im.save(OUT/f'{i}.png')
sheet.save(OUT/'concordance.png')

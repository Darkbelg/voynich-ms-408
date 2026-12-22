from layout import *
def sheet(ns):
    imgs=[]
    for n in ns:
        im=Image.open(base/f'tiles/{n}/overview.jpg')
        d=ImageDraw.Draw(im)
        for group,c in zip(parse()[n],['#ff2400','#0095ff']):
            for a in group:
                if a['kind']=='page':continue
                x,y,r,s=a['coords']
                if a['kind']=='ring':
                    d.ellipse(((x-r)/4,(y-r)/4,(x+r)/4,(y+r)/4),outline=c,width=2)
                else:
                    d.rectangle((x/4,y/4,r/4,s/4),outline=c,width=2)
        d.text((40,60),str(n),fill='black',stroke_width=2,stroke_fill='white')
        imgs.append(im.resize((im.width*460//im.height,460)))
    w=max(sum(i.width for i in imgs[j:j+4]) for j in range(0,len(imgs),4))
    out=Image.new('RGB',(w,460*math.ceil(len(ns)/4)))
    for i,im in enumerate(imgs):out.paste(im,(sum(a.width for a in imgs[i//4*4:i]),i//4*460))
    out.save(base/f'check{ns[0]}.jpg',quality=93)
if __name__=='__main__':
    import sys
    sheet([int(s) for s in sys.argv[1:]])

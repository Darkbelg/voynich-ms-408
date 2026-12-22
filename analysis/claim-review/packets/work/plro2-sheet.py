from PIL import Image,ImageDraw
W='./analysis/claim-review/packets/work/plro2-'
def sheet(ids,out,cols):
    c=620
    s=Image.new('RGB',(cols*c,-(-len(ids)//cols)*(c+25)),'white');d=ImageDraw.Draw(s)
    for i,p in enumerate(ids):
        im=Image.open(W+p+'.jpg');im.thumbnail((c-6,c));x,y=i%cols*c,i//cols*(c+25);s.paste(im,(x,y+22));d.text((x+5,y+4),p,fill='red')
    s.save(W+out+'.jpg',quality=88)
sheet('florence-0148-01 auslasser-170r rome-075-r belluno-102-01 marciana-0909 pavia-0128-01 well626-078-01 well336-049 cotton-056-01'.split(),'sheetB',3)
sheet('cotton-085-02 cotton-120-02 florence-0130-01 m873-064-02 auslasser-240r nap-0282 m652-0288 m652-0312 m652-0313'.split(),'sheetC1',3)
sheet('rome-151-m well626-159-01 well336-014 well336-054 marciana-0563 pavia-0116-01'.split(),'sheetC2',3)

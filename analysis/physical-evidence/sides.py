from present import *
sides={'A':(3,4,2),'B':(17,18,16),'C':(33,34,32),'D':(51,52,50),'E':(93,94,92),'G':(128,126,129),'H':(129,130,128),'I':(167,168,166),'K':(182,180,183),'L':(206,205,207)}
def face(i):
    im=yale(i)
    if i==126: im=im.crop((3030,0,5340,im.height))
    if i==180: im=im.crop((2870,0,5230,im.height))
    if i==130:im=im.crop((0,0,2600,im.height))
    return im
def overview():
    out=[]
    for n in range(2):
        pic=Image.new('RGB',(960,2100),'white')
        for j,(l,orders) in enumerate(list(sides.items())[n*5:n*5+5]):
            for k,i in enumerate(orders):
                im=face(i)
                if k:im=ImageOps.mirror(im)
                pic.paste(ImageOps.contain(im,(316,395)),(320*k,j*420+19))
                ImageDraw.Draw(pic).text((320*k+1,j*420+1),f"{l}   {i}  {ys[i]['yale_label']}",'black')
                out.append(dict(id=l,role=['front','reverse','opening candidate'][k],**ys[i]))
        pic.save('sides'+str(n)+'.jpg',quality=92)
    write('counterparts.csv',out)
if __name__=='__main__':overview()

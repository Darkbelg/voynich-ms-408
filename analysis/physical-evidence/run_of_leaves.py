from common import *
def overview():
    out=[];pic=Image.new('RGB',(1400,1300),'white')
    for j,i in enumerate(range(85,101)):
        im=yale(i)
        flip=i%2==0
        if flip:im=ImageOps.mirror(im)
        im=im.crop((im.width-1910,0,im.width-410,950))
        x=(j%3)*460;y=(j//3)*216
        pic.paste(im.resize((330,209)),(x,y))
        ImageDraw.Draw(pic).text((x+338,y+90),ys[i]['yale_label'],'black')
        out.append(dict(mirror=flip,**ys[i]))
    pic.save('run-of-leaves.jpg',quality=96);write('leaf-sources.csv',out)
if __name__=='__main__':overview()

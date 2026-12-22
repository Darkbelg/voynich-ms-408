from corpus import *
from PIL import Image,ImageDraw
def view(s,box=None,w=880,name='check',margin=0):
    if type(s)==int:src=D.parent.parent/read(D.parent.parent/'index.csv',',')[s-1]['file']
    else:
        b,i=s
        src=A/'manuscript-shelf'/next(r['image'] for r in read(A/'manuscript-shelf/views.tsv') if r['id']==b and int(r['view'])==i)
    with Image.open(src) as im:
        if box:
            x,y,r,b=box;im=im.crop((max(x-margin,0),max(y-margin,0),min(im.width,r+margin),min(im.height,b+margin)))
        h=round(im.height*w/im.width)
        im.resize((w,h),Image.Resampling.LANCZOS).convert('RGB').save(D/'work'/(name+'.jpg'),quality=94)
if __name__=='__main__':
    view(177,(25,540,925,1352),900,'f120')
    view(('ljs46',68),(300,45,1285,1260),630,'tri')
    view(('ljs236',95),(30,115,1280,655),1120,'verb')

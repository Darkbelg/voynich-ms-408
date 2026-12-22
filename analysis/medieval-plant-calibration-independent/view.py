from PIL import Image,ImageDraw
import csv
rows={int(r['set']):r for r in csv.DictReader(open('catalogue.csv'))}
ids=[7,8,340,17,230,85,116,173,262,359,402,404,1,216,20,438,25,194,43,429,167,168,221,222]
def sheet(files,out):
 im=Image.new('RGB',(6*245,4*310),'#ddd')
 for n,(i,p) in enumerate(files):
    a=Image.open(p)
    x,y=n%6*245,n//6*310
    ImageDraw.Draw(im).text((x,y),str(i)+' '+str(a.size),fill='black')
    a.thumbnail((243,290))
    im.paste(a,(x,y+18))
 im.save(out)
if __name__=='__main__':sheet([(i,'originals/'+rows[i]['file']) for i in ids],'selection.png')

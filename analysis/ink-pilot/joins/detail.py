from view import *
def items():
    for n,line in enumerate(open('positions.txt'),1):
        id,*points=line.split()
        for i,s in enumerate(points):
            x,y=map(int,s.split(','))
            yield id,str(n)+('p' if i==len(points)-1 else 'abc'[i]),x,y
imgs={}
def crop(id,b):
    if id not in imgs:imgs[id]=Image.open('../'+rows[id]['context'])
    return imgs[id].crop(b)
def sheet(it,file,cols,w,h):
    out=Image.new('RGB',(cols*w,((len(it)+cols-1)//cols)*(h+18)),'white')
    d=ImageDraw.Draw(out)
    for i,(id,name,x,y) in enumerate(it):
        x0,y0=i%cols*w,i//cols*(h+18)
        out.paste(crop(id,(x-50,y-h//2,x+w-50,y+h//2)),(x0,y0+18))
        d.text((x0+2,y0+1),id+' '+name,fill='black')
        d.line((x0+50,y0+9,x0+50,y0+17),fill='red',width=2)
    out.save(file)
if __name__=='__main__':
    for i in range(3):sheet(list(items())[i*60:i*60+60],f'check{i}.png',6,194,116)
    sel='4a 5a 34b 35a 37a 38a 40b 45a 51b 58a 44a 21a'.split()
    img=Image.new('RGB',(3*475,4*325),'white')
    d=ImageDraw.Draw(img)
    for k,(id,n,x,y) in enumerate(q for q in items() if q[1] in sel):
        p=crop(id,(x-32,y-23,x+59,y+37))
        a,b=k%3*475,k//3*325
        img.paste(p.resize((455,300),Image.Resampling.NEAREST),(a,b+21))
        d.text((a,b),id+' '+n,fill='black')
        for u in range(-20,60,10):
            d.text((a+5*(32+u)-8,b+3),str(x+u),fill='black')
            d.line((a+5*(32+u),b+15,a+5*(32+u),b+20),fill='red')
    img.save('seams.png')

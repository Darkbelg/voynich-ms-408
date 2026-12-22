from source import *
windows={'a':(136,300,1200,2400,2000),'b':(175,200,950,2600,2160),'c':(176,360,0,2730,2250),'d':(177,240,1510,2540,2460),'e':(178,660,1500,2890,2460),'f':(161,170,170,2400,900),'g':(162,500,130,2800,950),'h':(183,300,720,2300,1110),'i':(161,200,920,640,3490)}
windows['k']=(183,300,1600,2400,2380)
for k,(n,*box) in (windows.items() if __name__=='__main__' else []):
    a=source(n).crop(box)
    a=a.resize((a.width//2,a.height//2))
    d=ImageDraw.Draw(a)
    for x in range(-box[0]%100,a.width*2,100):d.text((x//2,0),str(x+box[0]),fill='blue')
    for y in range(-box[1]%100,a.height*2,100):d.text((0,y//2),str(y+box[1]),fill='blue')
    a.save('private/'+k+'.jpg',quality=95)

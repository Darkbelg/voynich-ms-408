from sources import *
# Lane bounds picked from whole views to show side marks beside row starts.
left=[180,400,185,305,150,310,180,395,124,405,126,390,110,220,120,330,105,260,120]
if __name__=='__main__':
    for i,(s,x) in enumerate(zip(ok,left)):
        if i%5==0:sheet=Image.new('RGB',(1850,1720),'white')
        a=Image.open(original(s))
        crop=a.crop((x,0,x+620,3400)).resize((310,1700))
        u=i%5*370
        sheet.paste(crop,(u+50,20))
        d=ImageDraw.Draw(sheet)
        d.text((u+80,0),f'{s}   x={x}',fill='black',font_size=18)
        for y in range(0,3400,100):
            d.text((u+1,13+y//2),str(y),fill='black',font_size=14)
            d.line((u+37,20+y//2,u+49,20+y//2),fill='blue')
            d.line((u+360,20+y//2,u+369,20+y//2),fill='blue')
        if i%5==4 or s==205:sheet.save('lead/lanes-%s.jpg'%(i//5),quality=96)

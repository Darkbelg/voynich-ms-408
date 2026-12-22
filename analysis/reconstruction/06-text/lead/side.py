from lanes import *
with open('lead/side.csv','w') as f:
 w=csv.writer(f);w.writerow(['scan','n','x_approx','y_approx','centre','lane','context'])
 for i,line in enumerate(open('lead/side.txt')):
    s,*coords=line.split();s=int(s)
    assert s==ok[i]
    a=Image.open(original(s))
    if i%5==0:sheet=Image.new('RGB',(1000,1960),'white')
    for j,c in enumerate(coords):
        u,v=map(int,c[:-1].split(','))
        x=left[i]+2*(u-370*(i%5)-50);y=2*(v-20)
        w.writerow([s,j+1,x,y,c[-1],f'lanes-{i//5}.jpg',f'context-{i//4}.jpg'])
        piece=a.crop((x-86,y-70,x+124,y+130)).resize((105,100))
        sheet.paste(piece,(200*(i%5)+70,35+j*100))
        d=ImageDraw.Draw(sheet)
        d.text((200*(i%5)+5,5),str(s),fill='black',font_size=20)
        d.text((200*(i%5)+5,60+j*100),str(j+1)+c[-1],fill='black',font_size=16)
    if i%5==4 or s==205:sheet.save('lead/marks-%s.jpg'%(i//5),quality=94)

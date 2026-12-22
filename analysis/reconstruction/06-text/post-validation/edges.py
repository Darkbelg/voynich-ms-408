from lead import *
ranges={187:[(95,210,177,1280),(119,1280,199,2440),(154,2440,193,3260),(2500,180,2550,3260)],188:[(165,180,266,2690),(2500,180,2560,3200)],189:[(86,160,169,1700),(122,1700,167,3370),(2500,180,2521,3400)],190:[(210,160,350,3120),(2500,150,2556,3320)]}
if __name__=='__main__':
 intervals=[]
 for s,bs in ranges.items():
  for x,y,X,Y in bs:
   for j in range(y,Y,1120):
    intervals.append((s,x,j,X,min(Y,j+1120)))
 write('edge-index.csv','strip scan x0 y0 x1 y1',[[i+1,*v] for i,v in enumerate(intervals)])
 for k in range(0,len(intervals),10):
  sh=Image.new('RGB',(1490,1170),'white')
  d=ImageDraw.Draw(sh)
  for i,(s,x,y,X,Y) in enumerate(intervals[k:k+10]):
   sh.paste(crop(s,x,y,X,Y),(149*i,41))
   d.text((149*i,0),f'{k+i+1}. {s}\n{x},{y}',font_size=14,fill='black')
  sh.save(f'guards-{k}.png')
 print(len(intervals))

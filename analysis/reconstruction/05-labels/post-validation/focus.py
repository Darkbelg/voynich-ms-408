from prepare import *
boxes={
173:[(1000,250,1260,500),(400,670,700,860),(920,960,1260,1240),(1210,975,1680,1255),(2200,1240,2310,1375),(1070,810,1350,1060),(470,870,650,1010),(1430,920,1600,1090)],
174:[(1450,300,1900,650),(1860,230,2220,600),(2180,330,2490,640),(510,650,845,899),(1020,760,1400,1250),(2410,3380,2695,3610),(520,1650,785,1830),(635,425,910,635),(600,1090,930,1330),(2810,2080,2858,2200)]}
for s in sorted(scans):
 with Image.open(root/src[s]['file']) as im:
  for i,box in enumerate(boxes[s],1):
   a=im.crop(box)
   a.resize((a.width*2,a.height*2),Image.Resampling.NEAREST).save('lead/%d-%02d.png'%(s,i))
write('lead/focus.tsv','scan x0 y0 x1 y1 zoom file',[[s,*b,2,'lead/%d-%02d.png'%(s,i)] for s in boxes for i,b in enumerate(boxes[s],1)])
# Extra inspections made after both accounts were filed
with Image.open(root/src[174]['file']) as im:
 for i,b in enumerate([(770,320,1110,634),(1130,350,1370,630),(702,596,1050,908)]):
  a=im.crop(b)
  a.resize((a.width*2,a.height*2),Image.Resampling.NEAREST).save('lead/check%d.png'%i)

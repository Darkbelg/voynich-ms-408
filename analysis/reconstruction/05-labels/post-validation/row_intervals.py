from prepare import *
# Visual anchors in native bands, after reading both accounts. Values are seed columns only.
targets={
173:[
(1,386,415,564,765),(2,448,480,441,644),(3,526,557,496,707),(4,594,622,384,512),
(5,647,678,444,676),(6,715,741,594,731),(7,792,822,434,705),(8,856,890,474,715),
(9,945,971,496,617),(10,1021,1049,578,881),(11,1093,1124,475,659),
(12,1182,1208,502,665),(13,1260,1286,484,620)],
174:[
(1,413,442,935,1320),(2,484,510,733,1237),(3,587,614,830,1099),
(4,668,692,762,1217),(5,739,767,765,1174),(6,820,845,790,1038),(7,902,930,798,1058),
(8,972,1000,744,938),(9,1047,1074,712,934),(10,1113,1145,767,906),
(11,1183,1210,686,770),(12,1250,1278,749,997),(13,1320,1348,668,805)]}
data=[]
blocks=[]
for s,levels in targets.items():
 with Image.open(root/src[s]['file']) as im:
  for row,t,b,*seeds in levels:
   for seed in seeds:
    l=seed-95;r=seed+95
    p=im.crop((l,t,r,b)).convert('L').load()
    vals=[min(max(p[x,y],p[x,y+1]) for y in range(b-t-1)) for x in range(r-l)]
    for cutoff in (132,145,158):
     active=[x+l for x,v in enumerate(vals) if v<cutoff]
     a=max((x for x in active if x<seed),default=None)
     z=min((x for x in active if x>=seed),default=None)
     data.append([s,row,t,b,seed,cutoff,a,z,z-a-1 if z and a else ''])
     cols=set()
     for x in range(r-l-1):
      if any(max(p[x,y],p[x,y+1],p[x+1,y],p[x+1,y+1])<cutoff for y in range(b-t-1)):cols.update([l+x,l+x+1])
     a=max((x for x in cols if x<seed),default=None)
     z=min((x for x in cols if x>=seed),default=None)
     blocks.append([s,row,t,b,seed,cutoff,a,z,z-a-1 if z and a else ''])
write('lead/row-intervals.tsv','scan tier y0 y1 seed threshold left_active_x right_active_x clear_columns',data)
write('lead/row-blocks.tsv','scan tier y0 y1 seed threshold left_active_x right_active_x clear_columns',blocks)
for i in range(0,len(data),3):
 a,m,b=blocks[i:i+3];print(*m[:2],m[4],m[6],m[7],':',a[8],m[8],b[8])

from prepare import *
# Each seed x is inside a visually selected interval. All crop endpoints are exclusive.
probes={
 173:[('03a',1120,1051,1155,1093,1145),('03b',1168,1051,1225,1093,1188),
      ('03c',1120,1130,1180,1166,1155),('03d',1178,1130,1225,1166,1190),
      ('04a',1315,1080,1410,1108,1360),('04b',1605,1168,1666,1197,1634),
      ('07a',529,947,579,974,557),('07b',562,947,600,974,579)],
 174:[('01a',1670,552,1736,575,1707),('01b',1780,552,1830,575,1796),
      ('09a',662,1180,721,1206,685),('09b',713,1180,750,1206,732),('09c',739,1185,805,1216,769),
      ('05a',1110,977,1199,1013,1146)]}
out=[]
for s,probelist in probes.items():
 with Image.open(root/src[s]['file']) as im:
  for key,l,t,r,b,seed in probelist:
   p=im.crop((l,t,r,b)).convert('L').load()
   for cutoff in (132,145,158):
    active=[x for x in range(l,r) if any(max(p[x-l,y],p[x-l,y+1])<cutoff for y in range(b-t-1))]
    a=max((x for x in active if x<seed),default=None)
    z=min((x for x in active if x>=seed),default=None)
    out.append([s,key,l,t,r,b,seed,cutoff,a,z,z-a-1 if z and a else ''])
write('lead/intervals.tsv','scan probe x0 y0 x1 y1 seed threshold left_active_x right_active_x clear_columns',out)

from lines import *
def turns():
 groups=defaultdict(list)
 el=set(selected())
 for k,b in boxes.items():
  if k in el and 'zone'in b and zones[b['zone']]['kind']=='ring':groups[b['zone'],b['guide']].append(b)
 cases=[];j=0
 for (z,g),bs in sorted(groups.items()):
  a,b=bs[-1],bs[0];n=int(zones[z]['scan'])
  q=int(zones[z]['width'])-2*int(zones[z]['overlap'])
  gap=q+b['uv'][0]-a['uv'][2]
  take=gap<=120
  cases.append(dict(panel=j+101 if take else '',scan=n,zone=z,guide=g,last=a['id'],first=b['id'],period=q,gap=gap,link=f"../index.html#map/{n}/{a['id']}"))
  if not take:continue
  j+=1
  x=a['uv'][2]-a['uv'][0]+gap//2
  y=(a['uv'][3]-a['uv'][1])//2
  yield C,j+100,n,a,x,y,(x-52,y-43,x+52,y+43),b['id']
 write('circuit.csv',cases)
 for j,(n,k) in enumerate([(94,'G28.1'),(122,'M8'),(122,'M16')],151):
  a=boxes[n,k];w,h=size(a)
  if n==94:w,h=151,62
  yield C,j,n,a,w//2,h//2,(0,0,w,h),'G28.2'if n==94 else ''
if __name__=='__main__':build(list(turns()),'circuit.csv')

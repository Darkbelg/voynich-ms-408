"""Two projections in original pixels. Positions identify ink on the scan, not words."""
import math,csv
from pathlib import Path
points=[(1086,1210),(1920,1295)]
upper=[(1017,1395,1150,1470),(1824,1505,1949,1572)]
heads=[(550,1500),(752,1500),(960,1517),(1167,1557),(1388,1595),(1490,1616),(1625,1648),(1781,1648),(1940,1673),(2122,1703)]
slope=(points[1][1]-points[0][1])/(points[1][0]-points[0][0])
with Path(__file__).with_name('projections.csv').open('w') as stream:
 w=csv.writer(stream)
 w.writerow(['position','fan_x','fan_y','axis_tilt_deg','x_at_midheight','left_bound','right_bound','closest_head_track','gap_px','second_track','second_gap_px'])
 for i,(x,y) in enumerate(points):
  x1,y1,x2,y2=upper[i]
  for k in (0,slope):
   xp=x-((y1+y2)/2-y)*k
   d=sorted((abs(X-x+(Y-y)*k)/math.hypot(1,k),j+1) for j,(X,Y) in enumerate(heads))
   w.writerow([3+5*i,x,y,round(math.degrees(math.atan(k)),2),round(xp,1),x1,x2,d[0][1],round(d[0][0],1),d[1][1],round(d[1][0],1)])

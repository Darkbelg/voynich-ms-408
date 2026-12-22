"""Measurements by eye on right122.jpg. No text data."""
import math
from map125 import save
# Ordered radial writing, inner and outer ends. Each list gives the centres of
# stars between this line and the next line, without assigning ownership.
rays=[
(780,647,746,322,[(862,279),(838,450)]),
(899,646,1028,198,[(1115,303),(1050,429)]),
(1011,694,1198,413,[(1337,458),(1223,533)]),
(1170,781,1478,540,[(1510,731),(1396,741),(1308,801)]),
(1141,942,1591,962,[(1552,1070),(1432,1072)]),
(1144,1080,1558,1211,[(1436,1308)]),
(1103,1180,1407,1471,[(1298,1556),(1224,1468)]),
(1006,1258,1225,1625,[(1094,1663),(1041,1550)]),
(902,1319,959,1754,[(805,1642),(817,1481)]),
(758,1312,644,1763,[(561,1662),(586,1531)]),
(655,1251,441,1564,[(335,1537),(404,1466),(460,1409)]),
(566,1193,250,1499,[(187,1348),(260,1342),(357,1276),(447,1188)]),
(529,1094,246,1215,[(138,1147),(234,1145)]),
(505,1014,288,1054,[(163,921),(292,932)]),
(518,885,133,768,[(199,628),(283,698),(424,745)]),
(582,751,279,507,[(374,411),(448,526),(536,601)]),
(671,698,554,390,[(647,262),(648,402)])]
boxes=[
(905,126,1196,202),(1230,233,1444,406),(1461,435,1611,700),
(1590,1325,1435,1552),(1417,1589,1177,1758),(1144,1775,866,1848),
(817,1840,539,1774),(470,1758,239,1583),(218,1563,69,1303),
(164,490,306,318),(339,285,529,182),(598,162,855,119)]
def position(u,v):
    x=round(2500+u/0.7)
    y=round(140+v/0.7)
    return x,y,round(math.degrees(math.atan2(x-3690,1500-y))%360,1)
if __name__=='__main__':
    positions=[]
    radial=[]
    for j,(u,v,p,q,stars) in enumerate(rays):
        after=(j+1)%17+1
        radial.append([122,'f67v',j+1,*position(u,v),*position(p,q),len(rays[j-1][-1]),len(stars),after])
        for a,b in stars:
            positions.append([122,'f67v',len(positions)+1,*position(a,b),j+1,after])
    assert len(positions)==39
    save('stars122','scan folio star x y clockwise_deg ray_before ray_after',positions)
    save('rays122','scan folio ray near_center_x near_center_y near_center_deg near_edge_x near_edge_y near_edge_deg stars_anticlockwise stars_clockwise next_ray',radial)
    cartouches=[]
    for i,(u,v,p,q) in enumerate(boxes,1):
        a,b=position(u,v),position(p,q)
        start,end=a[-1],b[-1]
        inside=[str(r[2]) for r in positions if (r[5]-start)%360<(end-start)%360]
        close=[str(r[2]) for r in positions if min(abs((r[5]-x+180)%360-180) for x in (start,end))<=3]
        cartouches.append([122,'f67v',i,*a,*b,len(inside),','.join(inside),','.join(close)])
    save('boxes122','scan folio box start_x start_y start_deg end_x end_y end_deg projected_count projected_ids ids_within_3deg_either_side',cartouches)

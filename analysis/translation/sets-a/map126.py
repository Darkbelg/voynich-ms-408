"""Positions of small arches, read by eye from the strips in ring.py."""
from map125 import save
import math
# x positions in each quadrant in order clockwise, starting with the first
# above and just to the right of centre, including the arches over the tips.
marks=[[59,130,200,276,343,408,483,553,637,724,809,891,973,1048,1134,1223],
       [137,211,281,359,443,526,611,693,785,865,950,1033,1123,1217],
       [130,210,291,377,458,545,630,724,812,898,977,1065,1151,1231],
       [142,226,318,408,490,575,650,716,787,860,940,1010,1080,1158]]
tips=[(0,200,106),(0,891,117),(1,693,113),(2,291,93),(2,1065,91),(3,490,106)]
# tip positions in inner126.jpg
pixels=[(822,184),(1191,508),(1069,1142),(517,1264),(173,881),(256,423)]
# each radial stroke tips toward a single arch or toward the seam alongside it
def point(x,y):
    return round(x),round(y),round(math.degrees(math.atan2(x-4067,1723-y))%360,1)
if __name__=='__main__':
    positions=[]
    for q,part in enumerate(marks):
        for u in part:
            t=math.radians(q*90-5+u/13)
            i=len(positions)+1
            r=377-[106,112,92,102][q]
            xy=point(4067+r*math.sin(t),1723-r*math.cos(t))
            positions.append([126,i,*xy,'dotted' if i%2 else 'plain',q,u])
    assert len(positions)==58
    save('arches126','scan arch x y clockwise_deg fill strip projected_x',positions)
    pts=[point(3740+x/2.2,1390+y/2.2) for x,y in pixels]
    nearest=[]
    for q,u,_ in tips:
        nearest.append(next(i for i,row in enumerate(positions) if row[-2:]==[q,u]))
    wedges=[]
    for i,k in enumerate(nearest):
        j=(i+1)%6
        m=nearest[j]
        edges=positions[k+1:m] if m>k else positions[k+1:]+positions[:m]
        wedges.append([126,i+1,*pts[i],pts[j][2],k+1,m+1,len(edges),sum(x[5]=='dotted' for x in edges),
                       ','.join(str(x[1]) for x in edges),{2:33,4:49}.get(i,'')])
    assert sum(r[8] for r in wedges)==52
    save('wedges126','scan wedge tip_x tip_y tip_deg next_deg first_tip_arch next_tip_arch arches_between dotted_between arches_in_order possible_extra_at_seam',wedges)

"""Positions from right124.jpg, following the dotted side of each blue ray."""
from map125 import save
import math
# outer scalloped tip, midpoint of inscription or cluster, large-star count,
# and separate centres of the small stars on the clockwise side of blue
rows=[
(790,331,881,268,7,[(829,470),(830,516),(831,560)]),
(957,375,1055,337,0,[(946,475),(932,529),(916,573),(904,620)]),
(1078,452,1217,468,7,[(1057,528),(1035,557),(1010,587),(980,610)]),
(1180,566,1307,618,0,[(1137,616),(1112,635),(1078,647),(1041,659),(1007,671)]),
(1219,720,1305,825,8,[(1161,755),(1122,735),(1122,764),(1086,755),(1052,746),(1017,741)]),
(1215,891,1264,1006,0,[(1141,899),(1117,876),(1088,888),(1065,864),(1039,843),(1007,818)]),
(1144,1035,1136,1191,9,[(1073,1005),(1039,991),(1040,963),(1011,943),(995,915),(978,879)]),
(1007,1122,927,1234,0,[(955,1064),(944,1019),(916,1035),(916,996),(933,971),(906,953),(917,924)]),
(829,1154,725,1235,9,[(799,1096),(791,1060),(767,1029),(810,1013),(781,990),(810,965),(824,928)]),
(647,1116,511,1137,0,[(654,1050),(670,1009),(648,989),(691,978),(708,941),(730,906)]),
(495,1016,377,975,8,[(546,946),(573,920),(603,895),(645,874),(688,850)]),
(435,840,323,787,0,[(488,814),(525,801),(564,794),(602,791),(641,780)]),
(411,722,327,635,7,[(486,705),(520,702),(553,712),(591,717),(635,729)]),
(456,589,425,479,0,[(534,584),(576,599),(609,617),(647,634)]),
(533,474,542,360,8,[(610,503),(646,528),(671,564),(691,605)]),
(647,368,698,294,0,[(713,467),(723,498),(735,535),(746,581)])]
def xy(u,v):
    x=round(5670+u/0.7)
    y=round(620+v/0.7)
    return x,y,round(math.degrees(math.atan2(x-6854,1698-y))%360,1)
if __name__=='__main__':
    positions=[]
    wedges=[]
    for i,(u,v,x,y,big,stars) in enumerate(rows,1):
        a,b=rows[i%16][:2]
        wedges.append([124,'f68v',i,*xy(u,v),*xy(a,b),*xy(x,y),'stars' if big else 'writing',big,len(stars)-(i==10),len(stars)])
        for j,(p,q) in enumerate(stars,1):
            positions.append([124,'f68v',i,j,*xy(p,q),'partly covered, uncertain' if (i,j)==(10,6) else 'visible'])
    save('small124','scan folio compartment star x y clockwise_deg observation',positions)
    save('wedges124','scan folio compartment from_tip_x from_tip_y from_deg to_tip_x to_tip_y to_deg outer_field_x outer_field_y outer_field_deg outer large_count small_min small_max',wedges)

"""Measurements by eye on the colour annulus in ring.py. No text data."""
from pathlib import Path
import math,csv
D=Path(__file__).resolve().parent
def xyz(u,v,q):
    a=90*q-5+u/18
    t=math.radians(a)
    r=1150-v
    return (round(1230+r*math.sin(t)),round(1750-r*math.cos(t)),round(a%360,1))
def save(name,cols,rows):
    with (D/(name+'.tsv')).open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(cols.split())
        out.writerows(rows)
if __name__=='__main__':
    # x,y of approximate oval centre on the four projected strips. Use the outline
    # once even when the ink inside it is contiguous with a radial line.
    ends=[
    [(78,313),(215,310),(346,332),(499,349),(680,363),(839,350),(950,321),(1061,307),(1205,272),(1374,280),(1502,290),(1634,279)],
    [(164,272),(307,286),(454,296),(598,298),(742,284),(883,269),(1047,278),(1210,267),(1356,253),(1464,247),(1588,264)],
    [(124,277),(266,294),(395,291),(527,302),(657,303),(792,322),(961,327),(1118,328),(1264,336),(1385,358),(1526,357),(1661,357)],
    [(218,359),(389,360),(548,363),(694,327),(840,304),(956,282),(1089,277),(1247,291),(1398,297),(1552,288)]]
    # At the outer drawing line, and at its approach to the oval. Endpoints
    # approximate the course of each wavy separator, not letter coordinates.
    bounds=[
    (3,1588,91,1599,263,'approaches the clockwise edge of 45, slightly inside'),
    (0,384,112,409,321,'between 3 and 4, interrupted near writing'),
    (0,763,113,776,322,'between 5 and 6, faint'),
    (0,1074,75,1114,270,'between 8 and 9'),
    (0,1441,62,1437,255,'between 10 and 11'),
    (0,1696,63,1716,257,'between 12 and 13'),
    (1,453,59,441,255,'through end 15, allocate to either neighbour'),
    (1,941,62,963,267,'between 18 and 19, faint at text'),
    (1,1312,61,1281,249,'between 20 and 21'),
    (1,1650,65,1671,272,'between 23 and 24, faint'),
    (2,459,76,462,278,'between 26 and 27'),
    (2,866,109,878,323,'between 29 and 30, faint at text'),
    (2,1320,88,1326,347,'between 32 and 33'),
    (3,104,151,134,355,'between 35 and 36'),
    (3,653,111,673,300,'cuts into writing, through end 39, allocate to either neighbour'),
    (3,1124,104,1162,285,'between 42 and 43')]
    fixed=[(1,3),(4,5),(6,8),(9,10),(11,12),(13,14),(16,18),(19,20),(21,23),(24,26),(27,29),(30,32),(33,35),(36,38),(40,42),(43,45)]
    pos=[]
    for q,part in enumerate(ends):
        for u,v in part:
            n=len(pos)+1
            arc=next((str(a) for a,(first,last) in enumerate(fixed,1) if first<=n<=last),{15:'6 or 7',39:'14 or 15'}.get(n))
            assert arc
            pos.append([125,'f69r',n,*xyz(u,v,q),arc,q,u,v])
    assert len(pos)==45
    save('ends125','scan folio end x y clockwise_deg arc strip projected_x projected_y',pos)
    raw=[]
    for i,(q,u,v,s,t,note) in enumerate(bounds,1):
        raw.append([125,'f69r',i,*xyz(u,v,q),*xyz(s,t,q),note])
    save('dividers125','scan folio divider near_text_x near_text_y near_text_deg near_end_x near_end_y near_end_deg observation',raw)
    arcs=[]
    for i,(first,last) in enumerate(fixed):
        low=last-first+1
        end=raw[(i+1)%16]
        start=raw[i]
        optional={5:15,6:15,13:39,14:39}.get(i,'')
        arcs.append([125,'f69r',i+1,start[2],end[2],start[5],end[5],start[8],end[8],first,last,optional,low,low+bool(optional)])
    save('arcs125','scan folio arc divider_start divider_end text_start_deg text_end_deg rim_start_deg rim_end_deg first_secure last_secure shared_end min_count max_count',arcs)

from math import degrees, atan2, hypot
from re import findall
from pathlib import Path
src = Path(__file__).parent / 'readings/fields.md'
positions = src.read_text().split('\nLower left\n')[1].split('\n\n')[0]
stars = [(int(x),int(y)) for x,y in findall(r'(\d+),(\d+)',positions)]
assert len(stars)==24
for cx,cy in [(1965,5560),(1962,5554)]:
    for scale in [1,1.7,1.75,1.8]:
        angles=[degrees(atan2((x-cx)/scale,cy-y))%360 for x,y in stars]
        def counts(offset):
            return [sum(int(((a+offset)%360)/45)==n for a in angles) for n in range(8)]
        # Sector assignments can change only where a boundary passes a star.
        phases=sorted({(-a)%45 for a in angles})
        midpoints=[(a+b)/2 for a,b in zip(phases, phases[1:]+[phases[0]+45])]
        print((cx,cy),scale,counts(22.5),counts(0),any(counts(phase)==[3]*8 for phase in midpoints))
points=[(1192,6413),(1173,6467),(1227,6474),(1436,6234),(1965,5560),(4380,3590),(7405,395),(1125,595),(7250,6840),(1970,5810)]
for x,y in points:
    print(x,y,round(hypot(x-1210,y-6448),1),round(degrees(atan2(6448-y,x-1210)),1))
print('elbow angle',degrees(atan2(54,19))+degrees(atan2(7,54)))

# Extend the two short segments from the off-centre ring.
for x,y,target_x,target_y in [(1192,6413,1125,595),(1227,6474,7235,6810)]:
    dx,dy=x-1173,y-6467
    a,b=target_x-1173,target_y-6467
    print('Arm length, bearing, sun bearing, distance from sun to line',
          round(hypot(dx,dy),1),round(degrees(atan2(-dy,dx)),1),
          round(degrees(atan2(-b,a)),1),round(abs(dx*b-dy*a)/hypot(dx,dy)))

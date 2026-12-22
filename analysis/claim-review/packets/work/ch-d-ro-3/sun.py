# time the sun spends in each 30-degree sign about 1420, mean elements (Meeus low precision)
from math import *
def lon(jd):
    T=(jd-2451545)/36525
    L=280.46646+36000.76983*T+.0003032*T*T; M=radians(357.52911+35999.05029*T-.0001537*T*T)
    C=(1.914602-.004817*T)*sin(M)+(.019993-.000101*T)*sin(2*M)+.000289*sin(3*M)
    return (L+C)%360
def ing(k,j0):
    j=j0
    while True:
        a=(lon(j)-k*30+180)%360-180; b=(lon(j+1)-k*30+180)%360-180
        if a<=0<b and b-a<5: break
        j+=1
    lo,hi=j,j+1
    for _ in range(50):
        m=(lo+hi)/2
        if ((lon(m)-k*30+180)%360-180)<0: lo=m
        else: hi=m
    return lo
S='Ari Tau Gem Can Leo Vir Lib Sco Sag Cap Aqu Pis'.split()
for y in (1420,1421,1430):
    j=(y-2000)*365.25+2451545+40; e=[];
    for k in range(13): j=ing(k%12,j); e.append(j); j+=5
    print(y,[(s,round(b-a,2),int(b+.5)-int(a+.5)) for s,a,b in zip(S,e,e[1:])])

from elsewhere import *
from photos import window
for f,c in [('ram-pair',(128,2304,2580,144)),('archer-pair',(134,2375,1510,75)),('archer-broad',(134,2194,1544,75)),('ram-broad',(128,2235,2499,144))]:
    w,h=(740,482) if 'broad' in f else (570,246)
    window(d/(f+'.png'),*c,w,h)
for n in (128,134):
    import subprocess
    subprocess.run(['vips','thumbnail',str(next((d.parents[2]/'images').glob(str(n)+'_*.tif'))),str(d/(str(n)+'.jpg')),'760'],check=True)

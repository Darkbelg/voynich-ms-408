from probes import *
crop(187,1510,1610,2420,1840).save('187-step.png')
a=np.asarray(Image.open(src[187]['local']).convert('L'))
def run(t):return next(((l,r) for l,r in openings(a,1725,1510,t) if l<=1695<r),None)
def width(t):
 p=run(t)
 return p[1]-p[0] if p else ''
write('lastprobe.csv','scan row probe_x y0 y1 x0 x1 test_x width135 width151 width167',[[187,18,1510,1716,1735,*run(151),1695,*map(width,[135,151,167])]])

"""Estimate opposite midpoints of circular rules on f57v using average dark strokes near each cardinal direction."""
from PIL import Image
import numpy as np
im=np.array(Image.open('../../images/114_57v_1006187.tif').convert('L'),dtype=float)
# Near each direction, follow nearly concentric arcs and average darkness relative to nearby parchment.
def radial(x,y,theta,w):
 a=np.linspace(theta-w,theta+w,300)[:,None]*np.pi/180
 r=np.arange(420,1220)
 p=im[np.rint(y+r*np.sin(a)).astype(int),np.rint(x+r*np.cos(a)).astype(int)]
 diff=(np.roll(p,5,axis=1)+np.roll(p,-5,axis=1))/2-p
 v=np.clip(diff,-25,55).mean(axis=0)
 peaks=[]
 for j in np.argsort(-v):
  if j>6 and j<len(r)-6 and all(abs(r[j]-k)>35 for k in peaks):peaks.append(int(r[j]))
  if len(peaks)==8:break
 return sorted(peaks)
for w in (8,16):
 print('Half-angle',w,'degrees. Peaks in px from (1741,1443).')
 for angle in range(0,360,90):print(angle,radial(1741,1443,angle,w))

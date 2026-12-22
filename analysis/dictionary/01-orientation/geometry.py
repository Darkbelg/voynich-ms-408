"""View/source edge coordinates. Pixel centres are half integers. Scalar or NumPy."""
import numpy as np

def to_source(row, u, v):
    w, h = int(row['width']), int(row['height'])
    turn = float(row['ccw'] or 0)
    if row['kind'] == 'ring':
        if turn % 360 == 180:
            u, v = w-u, h-v
        overlap = int(row['overlap'])
        q = 2*np.pi*(u-overlap)/(w-2*overlap)
        d = float(row['radius']) + h/2-v
        return float(row['cx']) + d*np.sin(q), float(row['cy']) - d*np.cos(q)
    t = np.deg2rad(turn)
    a, b = u-w/2, v-h/2
    return ((int(row['x0'])+int(row['x1']))/2+a*np.cos(t)-b*np.sin(t),
            (int(row['y0'])+int(row['y1']))/2+a*np.sin(t)+b*np.cos(t))

def to_view(row, x, y):
    w, h = int(row['width']), int(row['height'])
    turn = float(row['ccw'] or 0)
    if row['kind'] == 'ring':
        x, y = x-float(row['cx']), y-float(row['cy'])
        overlap = int(row['overlap'])
        u = overlap + (np.arctan2(x,-y)/(2*np.pi)%1)*(w-2*overlap)
        v = float(row['radius']) + h/2-np.hypot(x,y)
        return (w-u,h-v) if turn % 360 == 180 else (u,v)
    x = x - (int(row['x0'])+int(row['x1']))/2
    y = y - (int(row['y0'])+int(row['y1']))/2
    t = np.deg2rad(turn)
    return w/2+x*np.cos(t)+y*np.sin(t), h/2-x*np.sin(t)+y*np.cos(t)

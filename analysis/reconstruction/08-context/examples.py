"""Development only. Illustrations after prediction, never inputs."""
from cards import card
from choose import *
source={int(r['scan']):r for r in rows('sources.csv')}
allowed={int(r['scan']) for r in rows('../10-checks/split.csv') if r['split']=='development'}
v=readnum('map.csv')
for s,box,ids in [(191,(840,1490,1400,1713),[10,104]),(185,(840,1470,1120,1646),[13]),(185,(840,430,1120,628),[15]),(185,(1400,2948,1680,3138),[130])]:
    assert s in allowed
    im=Image.open(source[s]['file'])
    z=im.crop(box).convert('RGB')
    p=ImageDraw.Draw(z)
    for i in ids:
        t=v[i]
        assert s==t['scan']
        for e in [-10,10]:
            x=t['x']+e-box[0]
            y=t['y']-box[1]
            p.line((x,y-34,x,y-25),'blue',2)
            p.line((x,y+20,x,y+29),'blue',2)
    z.save('example-'+str(ids[0])+'.png')

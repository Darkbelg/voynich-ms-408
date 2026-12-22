"""Generate context only after selector calls and sheet hashes are fixed."""
from prepare import *
from PIL import ImageDraw,ImageFont
import subprocess
osdir=home/'shape'
subprocess.run(['shasum','-a','256','-c','selector.sha256'],cwd=osdir,check=True)
def table(name):
    with open(osdir/name,newline='') as f:
        return list(csv.DictReader(f))
noms=table('nominations.csv')
calls=table('selector/calls.csv')
ids=[f"{int(r['sheet']):02}-{int(r['card']):03}" for r in calls]
assert ids==[n['id'] for n in noms]
assert all(r['call'] in ('Y','U','N') and r['reason'].strip() for r in calls)
dest=osdir/'judge'
dest.mkdir()
font=ImageFont.load_default(size=13)
last=None
with open(dest/'addresses.csv','x') as out:
    w=csv.writer(out)
    w.writerow(['id','scan','x','y'])
    for n,r in zip(noms,calls):
        if r['call']=='N':continue
        s,x,y=map(int,[n['scan'],n['x'],n['y']])
        if s!=last:
            if last is not None: im.close()
            im=original(s)
            last=s
        w.writerow([n['id'],s,x,y])
        assert x>=220 and y>=140 and x+220<=im.width and y+140<=im.height
        patch=im.crop((x-220,y-140,x+220,y+140)).convert('RGB')
        z=Image.new('RGB',(960,616),'white')
        z.paste(patch.resize((880,560),Image.Resampling.NEAREST),(40,28))
        d=ImageDraw.Draw(z)
        for offset in range(-220,220,5):
            a=480+offset*2
            color='red' if offset==0 else 'black'
            for b,sign in [(28,-1),(587,1)]:
                d.line((a,b+sign,a,b+sign*(9 if offset%20==0 else 4)),fill=color)
                if offset%20==0:d.text((a,b+sign*17),str(offset),fill=color,anchor='mm',font=font)
        for offset in range(-140,140,5):
            b=308+offset*2
            color='red' if offset==0 else 'black'
            for a,sign in [(40,-1),(919,1)]:
                d.line((a+sign,b,a+sign*(8 if offset%20==0 else 4),b),fill=color)
                if offset%20==0:d.text((a+sign*23,b),str(offset),fill=color,anchor='mm',font=font)
        z.save(dest/(n['id']+'.png'))
if last is not None:im.close()

"""Generate ordered contact sheets of the bases for comparison with the full pages."""
from pathlib import Path
import subprocess as sp,csv,tempfile
here=Path(__file__).parent.resolve()
F={r['id']:r for r in csv.DictReader(open(here/'boxes.tsv'),delimiter='\t')}
S={r['order']:r for r in csv.DictReader(open(here/'source.tsv'),delimiter='\t')}
groups=[(131,139),(140,148),(149,157),(158,166),(167,172),(173,181),(182,190),(191,199),(200,203),(204,207),(208,211),(212,213),(214,223),(224,233),(234,237),(238,241)]
with tempfile.TemporaryDirectory(dir=here) as d:
    for a,b in groups:
        files=[]
        n=3 if b-a>4 else 2
        w,h=(500,415) if n==3 else (800,650)
        for k in range(a,b+1):
            if f'F{k}' not in F:continue
            f=F[f'F{k}']; s=S[f['scan']]
            x,y,r,u=map(int,f['box'].split())
            x=max(0,x-45); r=min(int(s['width']),r+45)
            u=min(int(s['height']),u+32)
            y=max(y-18,u-int((r-x)*h/w))
            file=f'{d}/{k}.v'
            ready=f'{d}/t{k}.v'
            sp.run(['vips','crop',str(here/s['file']),file,str(x),str(y),str(r-x),str(u-y)],check=True)
            sp.run(['vipsthumbnail',file,'--size',f'{w}x{h}','-o',ready],check=True)
            files.append(ready)
        sp.run(['vips','arrayjoin',' '.join(files),str(here/f'base-{a}.jpg')+'[Q=95]','--across',str(n),'--shim','6','--halign','centre','--valign','high'],check=True)

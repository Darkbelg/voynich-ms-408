"""Append previews of newly finalized raw files. Does not touch blind records."""
from follow import *
import re
def update():
    dest=Path('later');dest.mkdir(exist_ok=True)
    file=dest/'index.csv'
    rows=read(file) if file.exists() else []
    current={(r['folio'],r['capture']):r['sha256'] for r in rows}
    for reg in selected():
        f=reg['folio'];l=reg['id']
        ref=None
        for r in manifest:
            if r['folio']!=f or r['group']!='raw' or not ready(r):continue
            c=r['capture'];key=(f,c)
            name=dest/f'{l}-{c}.jpg'
            if key in current:
                assert current[key]==r['sha256'] and name.exists()
                continue
            if ref is None:ref=warp(raw(band(f,1)),matrix(reg))
            a=warp(raw(r),matrix(reg));x,y,q=metric(ref,a)
            with path(r).open('rb') as stream:
                first=stream.read(4096);stream.seek(-13000,2)
                lines=re.findall(rb'[ -~]{6,}',first+stream.read())
                info=next((v.decode() for v in lines if v.startswith(('('+r['code']+',').encode())),'')
            Image.fromarray(stretch(a)).resize((W,H)).save(name,quality=95)
            rows.append(dict(id=l,folio=f,file=r['file'],capture=c,code=r['code'],sha256=r['sha256'],dx=x,dy=y,NCC=q,exposure=info))
        rows.sort(key=lambda t:(t['id'],t['capture']))
        if rows:write(file,rows)
        print(l,len([t for t in rows if t['id']==l]),flush=True)
if __name__=='__main__':update()

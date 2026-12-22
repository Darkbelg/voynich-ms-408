"""Anonymous review sheets from the ordinary colour image archive, identifiers per root-to-page."""
from pathlib import Path
import base64,csv,subprocess,os,tempfile,concurrent.futures
os.chdir(Path(__file__).resolve().parent)
def run(*s):
    subprocess.run(list(map(str,s)),check=True)
codes={f'X{i:03}' for i in range(1,239)}|{f'Y{i:03}' for i in range(1,135)}
rows=[r for r in csv.DictReader(open('../../root-to-page/inventory.csv')) if r['code'] in codes]
assert len(rows)==372 and {r['code'] for r in rows}==codes
Path('panels').mkdir(exist_ok=True)
Path('earlier').mkdir(exist_ok=True)
def thumb(r):
    id=r['id'];f=Path('../tiles/'+id+'.jpg')
    if not f.exists():
        f=Path('earlier/'+id+'.jpg')
        l,t,u,b=(int(r[x]) for x in ('left','top','right','bottom'))
        run('vips','crop','../'+r['file'],str(f)+'[Q=95]',l,t,u-l,b-t)
    y=id.startswith('H')
    out=folder+'/'+id+'.jpg'
    run('vips','thumbnail',f,out+'[Q=90]',270 if y else 226,'--height',340 if y else 202,'--size','down')
    return base64.b64encode(Path(out).read_bytes()).decode()
with tempfile.TemporaryDirectory() as folder,concurrent.futures.ThreadPoolExecutor(5) as pool:
    for s,k,w,h,c in [('X',24,232,230,6),('Y',20,275,367,5)]:
        batch=sorted((r for r in rows if r['code'][0]==s),key=lambda r:r['code'])
        for a in range(0,len(batch),k):
            path=f'panels/{s}{a//k+1:02}.jpg'
            part=batch[a:a+k]
            svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w*c}" height="{h*4}"><rect width="100%" height="100%" fill="#eeeae1"/>'
            for j,(r,data) in enumerate(zip(part,pool.map(thumb,part))):
                x,y=j%c*w,j//c*h
                svg+=f'<text font-family="DejaVu Sans" font-size="16" x="{x+6}" y="{y+17}">{r["code"]}</text><image x="{x+1}" y="{y+21}" width="{w-3}" height="{h-24}" xlink:href="data:image/jpeg;base64,{data}"/>'
            Path(folder+'/sheet.svg').write_text(svg+'</svg>')
            run('vips','copy',folder+'/sheet.svg',path+'[Q=92]')
            print(path,flush=True)


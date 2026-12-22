"""Reproduce the documentary cutouts from the archived TIFFs with macOS sips."""
from compare import *
import subprocess,concurrent.futures
originals={r['order']:r for r in read('../../index.csv')}
frags={r['id']:r for r in read('fragment.csv')}
herbs={r['id']:r for r in read('herbal.csv')}
def readers(group):
    rows=[r for letter in 'abcde' for r in read(f'{group}_{letter}.tsv','\t')]
    assert len(rows)==len(frags) and {r['id'] for r in rows}==set(frags)
    return {r['id']:r for r in rows}
ink=readers('ink');visual=readers('visual')
def numbers(box):return list(map(int,box.split(',')))
def bounds(x):return [int(x[k]) for k in ('left','top','right','bottom')]
def part(k):
    v=visual[k];b=bounds(herbs[v['target']])
    return [round(b[i%2]+a*(b[2+i%2]-b[i%2])/100) for i,a in enumerate(numbers(v['box']))]
def jobs():
    for k,f in frags.items():
        h=herbs[visual[k]['target']]
        for what,source,box in [('plant',f,bounds(f)),('detail',h,part(k)),('ink',f,numbers(ink[k]['box']) if ink[k]['box']!='-' else None)]:
            if box is None:continue
            scan=originals[source['scan']];x,y,r,b=box
            assert 0<=x<r<=int(scan['width']) and 0<=y<b<=int(scan['height']),(k,box)
            yield (f'views/{k}-{what}.jpg','../../'+scan['file'],x,y,r,b,what)
def crop(job):
    dest,src,x,y,r,b,what=job
    if Path(dest).is_file():return
    args=['sips','-c',str(b-y),str(r-x),'--cropOffset',str(y),str(x),'-s','format','jpeg','-s','formatOptions','92',src,'--out',dest]
    subprocess.run(args,check=True,stdout=subprocess.DEVNULL)
    if max(b-y,r-x)>800:subprocess.run(['sips','-Z','800','-s','formatOptions','90',dest],check=True,stdout=subprocess.DEVNULL)
if __name__=='__main__':
    Path('views').mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(4) as ex:list(ex.map(crop,jobs()))
    print('All indexed views extracted')

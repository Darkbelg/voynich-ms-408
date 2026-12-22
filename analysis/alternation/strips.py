"""Blind low-ink panels. Sample before judging how well each guide fits."""
from corpus import *
from random import Random
import tempfile
def choose():
    rows=list(read(OUT/'local.tsv'))
    rng=Random(7083)
    sample=[]
    for group in ('G3','G7'):
        for cups in ('2','3'):
            for link in ('0','1'):
                todo=[d for d in rows if d['sample'] not in ('fit','example') and d['code']==group and
                      d['cups']==cups and d['linked']==link and d['shared']=='0' and d['after'] in ['G64','G75']]
                rng.shuffle(todo)
                subset=[];seen=set()
                for r in todo:
                    refs=set(re.findall(r'\d+',r['folio']))
                    if refs&seen:continue
                    subset.append(r);seen.update(refs)
                subset.extend(d for d in todo if d not in subset)
                sample.extend(subset[:10])
    sample.extend(d for d in rows if d['ink'] in ('195036018','195037018','195038014','195036011','195036048'))
    rng.shuffle(sample)
    return sample
def main():
    directory=ROOT/'plates'
    pages,_=load()
    key=[]
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        paths=[]
        for i,d in enumerate(choose()):
            n=int(d['scan']);row=pages[n,int(d['row'])]
            j=int(d['place'])-1
            q=len(d['ids'].split())
            cups=row.m[j+1:j+q]
            y=round(median(z.y for z in cups))
            x=cups[0].l
            # Hide the upper construction. Start close to the estimated first low contour.
            left=x-4;top=y-24
            file=Path(td)/f'{i}.png'
            width=min(180,int(FACES[n]['width'])-left)
            run(['vips','crop',ROOT.parents[1]/FACES[n]['file'],file,str(left),str(top),str(width),'48'])
            paths.append(str(file))
            key.append(dict(panel=i//20+1,tile=i%20+1,left=left,top=top,tile_width=width,height=48,**d))
        for i in range(0,len(paths),20):
            strip=Path(td)/'out.png'
            run(['vips','arrayjoin',' '.join(paths[i:i+20]),strip,'--across','4','--shim','10','--background','245'])
            run(['vips','resize',strip,directory/f'lower{i//20+1}.png','2.1','--kernel','linear'])
    save(ROOT/'design/strip-key.tsv',key)
    print(len(key),Counter((d['panel'],d['sample']) for d in key))
if __name__=='__main__':main()

"""Supply the full six-sign matches and other local G3 for the stroke comparison."""
from packet import *
from study import *
from challenge import book_all
def arc_packet(book):
    arc=tuple('G87 G3 G296 G64 G57 G54'.split())
    items=[]
    for n,runs in book.items():
        selected=[int(w.items[1][2]) for w in runs.values() if w.seq==arc]
        if not selected:continue
        raw=page_rows(n)
        other=next(r[0] for r in raw if r[2]=='Group 3' and r[0] not in selected)
        for i in selected+[other]:
            items.append((n,next(r for r in raw if r[0]==i)))
    packet(items,'archtops')
    angles={r[0]:r[4] for n,r in items}
    for r in read(DES/'archtops.tsv'):
        f=Path('/tmp/ms408-archtops')/('%02d.png'%int(r['sample']))
        angle=(-angles[int(r['ink'])])%360
        if angle:
            subprocess.run(['vips','similarity',str(f),str(f.with_suffix('.v')),'--angle',str(angle)],check=True)
            sizes=[int(subprocess.check_output(['vipsheader','-f',key,str(f.with_suffix('.v'))])) for key in ('width','height')]
            subprocess.run(['vips','crop',str(f.with_suffix('.v')),str(f.with_name('oriented'+f.name)),
                            str(sizes[0]//2-118),str(sizes[1]//2-118),'236','236'],check=True)
        else:
            subprocess.run(['vips','crop',str(f),str(f.with_name('oriented'+f.name)),'72','0','236','236'],check=True)
    print(len(items))
if __name__=='__main__':arc_packet(book_all())

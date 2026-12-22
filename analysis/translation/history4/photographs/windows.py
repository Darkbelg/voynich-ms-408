"""Reproduce the ordinary colour image windows. Run from repository root."""
import csv
import hashlib
import io
from pathlib import Path
import subprocess
import sys
HERE = Path(__file__).resolve().parent
def read(path,delimiter):
    with open(path,encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter=delimiter))
scans={r['order']:r for r in read('index.csv',',')}
items={r['id']:r for r in read('analysis/herbal-index/voynich.tsv','\t')}
targets='F062 F126 F004 F231 F232 F233 F102 F104 F129 F127 F108 F219'.split()
extra={'F004_wide':(900,20,2250,1080), 'F062_wide':(520,25,2180,1300), 'F126_wide':(120,1260,1550,2570), 'F231_wide':(745,1160,2860,2560), 'F219_wide':(915,30,2600,1030)}
extra.update({
    'F062_centre':(1350,600,1610,790),
    'F062_left':(1016,353,1280,537),
    'F126_below':(639,1995,846,2140),
    'F126_above':(805,1639,1009,1780),
    'F231_below':(1477,2072,1783,2215),
    'F232_below':(2015,2095,2283,2249),
    'F232_contact':(2040,1520,2650,2040),
})
seen=set()
with io.StringIO() as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['id','folio','scan','x0','y0','x1','y1','file','url','sha256','window'])
    for name in targets+list(extra):
        r=items[name.split('_')[0]]
        s=scans[r['scan']]
        assert r['image']==s['file'] and r['url']==s['yale_original_url']
        if r['scan'] not in seen:
            assert hashlib.sha256(Path(s['file']).read_bytes()).hexdigest()==s['sha256']
            seen.add(r['scan'])
        x,y,a,b=extra.get(name,tuple(map(int,r['box'].split(','))))
        target=HERE/(name+'.png')
        if '--check' not in sys.argv:
            subprocess.run(['vips','crop',s['file'],str(target),str(x),str(y),str(a-x),str(b-y)],check=True)
        assert target.exists()
        if name in extra:
            wide=name.endswith('_wide')
            zoom=HERE/(name.replace('_wide','_overview')+'.png' if wide else name+'_zoom.png')
            if '--check' not in sys.argv:
                subprocess.run(['vips','resize',str(target),str(zoom),'0.6' if wide else '3'],check=True)
            assert zoom.exists()
        w.writerow([name,r['folio'],r['scan'],x,y,a,b,s['file'],s['yale_original_url'],s['sha256'],target.name])
    if '--check' in sys.argv:
        assert (HERE/'windows.tsv').read_text() == f.getvalue()
    else:
        (HERE/'windows.tsv').write_text(f.getvalue())

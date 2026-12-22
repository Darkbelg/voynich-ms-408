"""Generate centered reader windows from the offline archive, with a reversible location key."""
from pathlib import Path
import csv, hashlib
from PIL import Image

here = Path(__file__).resolve().parent
root = here.parents[2]
def records(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

if __name__ == '__main__':
    scans = {s['yale_label']: s for s in records(root/'index.csv')}
    panels = {p['id']: p for p in records(here.parent/'cards.csv')}
    for code, folio in [('F','105r'), ('G','112v')]:
        panels[code] = dict(folio=folio,x=0,y=0,width=scans[folio]['width'],height=1200)
    for folder in ('context','wide','detail'):
        (here/folder).mkdir(exist_ok=True)
    locs, sources = [], []
    for code, p in panels.items():
        s = scans[p['folio']]
        src = root/s['file']
        assert sha(src) == s['sha256']
        with Image.open(src) as orig:
            x,y,w,h = (int(p[k]) for k in ('x','y','width','height'))
            pane = orig.crop((x,y,x+w,y+h))
            if code in 'ABCDE':
                path = here.parent/'blind'/f'{code}.png'
                assert s['file']==p['source'] and s['sha256']==p['sha256'] and s['yale_original_url']==p['yale']
            else:
                path = here/'context'/f'{code}.png'
                if not path.exists():
                    pane.save(path)
            with Image.open(path) as given:
                assert given.size == pane.size and given.mode == pane.mode and given.tobytes() == pane.tobytes()
            sources.append([code,p['folio'],s['image_id'],'Yale University Library, Beinecke MS 408', '2026-12-17',s['yale_original_url'],'../../../'+s['file'],s['sha256'],('../blind/' if code in 'ABCDE' else 'context/')+path.name,x,y,w,h,sha(path)])
            for t in records(here/'sites.csv'):
                if t['panel'] != code: continue
                i = t['id']
                a,b = int(t['x_in_panel']),int(t['y_in_panel'])
                assert 0<=a<w and 0<=b<h
                cx,cy = x+a,y+b
                row = [i,code,p['folio'],cx,cy]
                for kind,rx,ry in [('detail',55,48),('wide',244,156)]:
                    box = (cx-rx,cy-ry,cx+rx,cy+ry)
                    assert 0<=box[0]<box[2]<=orig.width and 0<=box[1]<box[3]<=orig.height
                    patch = orig.crop(box)
                    if kind=='detail':
                        patch = patch.resize((patch.width*3,patch.height*3),Image.Resampling.NEAREST)
                    dest = here/kind/f'{i}.png'
                    patch.save(dest)
                    row.extend([*box,sha(dest)])
                locs.append(row)
    for name,header,rows in [
        ('locations','id panel folio x y detail_left detail_top detail_right detail_bottom detail_sha256 wide_left wide_top wide_right wide_bottom wide_sha256', sorted(locs)),
        ('sources','panel folio yale_id institution local_archive_date url file sha256 panel_file left top width height panel_sha256',sources)
    ]:
        with (here/(name+'.csv')).open('w',newline='') as out:
            writer=csv.writer(out)
            writer.writerow(header.split())
            writer.writerows(rows)
    print('Verified',len(sources),'TIFF hashes and panel pixel matches, generated',len(locs),'pairs')

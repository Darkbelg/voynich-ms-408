"""Look for the Pisces and Cancer pair with and without a gap throughout the book."""
from elsewhere import *
import sys
sys.path.insert(0,str(d.parent/'bull-test'))
from windows import v,window
target='▲■●●▲★✚'
rows=[]
def samples():
    # Keep ordinary lines intact. On the wheels use all circular bands
    # rather than imposing a special case for comparisons over segment edges.
    ids={word['run'] for band in bands.values() for word in band}
    bykey={word['run']:word for page in inv.values() for word in page}
    for page in inv.values():
        for i,r in enumerate(page):
            if r['run'] in ids:continue
            local=[r]
            for w in page[i+1:i+len(target)]:
                if w['run'] in ids or w['segment']!=r['segment'] or int(w['run'])!=int(local[-1]['run'])+1:break
                local.append(w)
            yield local
    for band in bands.values():
        for i in range(len(band)):
            local=[]
            for w in (band*2)[i:i+min(len(band),len(target))]:
                if w['run'] not in bykey:break
                local.append(bykey[w['run']])
            if local:yield local
for rs in samples():
    r=rs[0]
    n=int(r['scan'])
    for j in range(len(rs)):
            if not ok(rs[j],False):break
            span=rs[:j+1]
            k=''.join(w['signs'] for w in span)
            if target not in k:continue
            if target in ''.join(w['signs'] for w in span[1:]):break
            boxes=[list(map(int,w['box'].split())) for w in span]
            cx=(min(b[0] for b in boxes)+max(b[2] for b in boxes))//2
            cy=(min(b[1] for b in boxes)+max(b[3] for b in boxes))//2
            angle=round(sum(float(w['angle']) for w in span)/len(span))
            row=dict(scan=n,runs=' '.join(s['run'] for s in span),forms=' '.join(s['signs'] for s in span),divisions=' '.join(w['after'] for w in span[:-1]),exact=int(k==target),x=cx,y=cy,angle=angle,ink=r['inks'].split()[0])
            rows.append(row)
            if k==target and not (d/('pair'+r['run']+'.png')).exists():
                window(d/('pair'+r['run']+'.png'),n,cx,cy,angle,400,182)
            break
rows.sort(key=lambda r:r['runs'].zfill(9))
save('seven.tsv',rows)
records={r['order']:r for r in read('../sources.tsv')}
exact=[dict(r,folio=records[str(r['scan'])]['yale_label']) for r in rows if r['exact']]
import json
(d/'seven.js').write_text('const seven='+json.dumps(exact,ensure_ascii=False,indent=1)+'\n')
print(len(rows),len(exact))

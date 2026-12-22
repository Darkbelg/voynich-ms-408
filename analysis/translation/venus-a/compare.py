"""Match the locked first readings to the supplied rows in locations.tsv only."""
import csv, hashlib, math
from pathlib import Path
from collections import defaultdict

here=Path(__file__).resolve().parent
root=here.parents[2]
def rows(path):
    with open(path,encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=',' if path.suffix=='.csv' else '\t')
def save(name,data):
    with open(here/name,'w',encoding='utf8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
for s in (here/'initial.sha256').read_text().splitlines():
    digest,name=s.split()
    assert hashlib.sha256((here/name).read_bytes()).hexdigest()==digest
scans={int(r['order']):r for r in rows(root/'index.csv') if int(r['order']) in (121,130)}
provenance=[]
for r in rows(root/'analysis/dictionary/10-review/corpus/sources.csv'):
    s=int(r['order'])
    if s not in scans: continue
    p=scans[s]
    assert p['sha256']==r['sha256']==hashlib.sha256((root/p['file']).read_bytes()).hexdigest()
    provenance.append(dict(scan=s,image=p['image_id'],local='../../../'+p['file'],yale=p['yale_original_url'],
             institution=r['institution'],retrieved=r['retrieved'],version=r['status'],sha256=p['sha256']))
assert len(provenance)==2
save('sources.tsv',provenance)
windows={w['target']:w for w in rows(here/'windows.tsv')}
ink_rows=dict(zip('ABCDEFGHIJKLMN',[126,84,92,96,100,104,117,224,218,219,220,221,222,223]))
positions={(int(windows[k]['scan']),r):k for k,r in ink_rows.items()}
book=defaultdict(list)
for r in rows(root/'analysis/dictionary/10-review/visual/symbols/current/locations.tsv'):
    t=positions.get((int(r['scan']),int(r['segment'])))
    if t: book[t].append(r)
first=defaultdict(list)
for i,r in enumerate(rows(here/'initial.tsv'),2):
    first[r['target']].append((i,r))
# One pair gives the number of initial components and the number of book locations per region.
align={
 'A':[(1,1)]*3+[(2,1)]+[(1,1)]*3,
 'C':[(1,1)]*2+[(3,1)]+[(1,1)]*2,
 'E':[(1,1)]*9+[(2,1)],
 'F':[(1,1)]*3+[(4,1)],
 'G':[(1,1)]*2+[(3,1)],
 'J':[(1,1)]*2+[(4,1)]+[(1,1)]*2,
 'K':[(1,1)]*7+[(1,2)]}
comments={
 121126002:'Small pale rim, no clear short right leg. G57 possible.',
 121126003:'Pale thickening and a faint lower-left trace. G54 only tentative.',
 121126004:'Bridge and raised arc visible, uncertain whether arc reaches a third foot. Book takes all as one G5.',
 121084004:'Upright eye, spur and thin broken diagonal back left. Favour G54.',
 121096005:'Eye and long left diagonal under separate oval. Favour G54.',
 121100004:'Open high turn on angled foot. No clear separate low diagonal. Favour G63.',
 121100008:'Long diagonal from a crossed eye, in contrast with adjacent two lobes. Favour G54.',
 130219003:'Two independent slants. High hook on side of projecting foot favours G63 over G9.',
 130220008:'Only one dark angled downstroke after pocket. Free G8 plus hooked foot not established.',
 130222001:'Tiny right spur may indicate a leg. G87 remains credible.'}
out=[]
for target,w in windows.items():
    i=j=0
    for nf,nb in align.get(target,[(1,1)]*len(first[target])):
        fr=first[target][i:i+nf]
        br=book[target][j:j+nb]
        assert len(fr)==nf and len(br)==nb
        i+=nf
        j+=nb
        for b in br:
            ink=int(b['ink'])
            s=int(b['scan'])
            original=scans[s]
            out.append(dict(target=target,scan=s,folio=w['folio'],segment=b['segment'],ink=ink,aliases=b['aliases'],
                part=b['part'],book_run=b['word'],book_box=b['box'],book=b['code'],variant=b['variant'],
                slants=b['slants'],return_variant=b['return_variant'],contact=b['contact'],
                tentative=b['tentative'],status=b['status'],note=b['note'],
                first_lines=' '.join(str(index) for index,_ in fr),
                first_orders=' '.join(f['order'] for _,f in fr),
                first_components=' '.join(f['read'] for _,f in fr),
                book_region=' '.join(r['ink'] for r in br),
                disagreement=comments.get(ink,''),
                local='../../../'+original['file'],yale=original['yale_original_url'],
                reader=f'../../reading-book/index.html#{s}/{ink}/{b["part"] or 0}'))
    assert i==len(first[target]) and j==len(book[target])
assert len({(r['ink'],r['part']) for r in out})==len(out)
save('mapping.tsv',out)
print(len(out),'locations and',sum(map(len,first.values())),'initial components in',len(windows),'inscriptions.')

# Native, unmarked colour crops from the two ordinary TIFFs. The browser rotates them.
from base64 import b64encode
from subprocess import check_output
def image(s,x,y,u,v,overview=False):
    w,h=u-x,v-y
    cmd=['ffmpeg','-v','error','-i',str(root/scans[s]['file']),'-vf',f'crop={w}:{h}:{x}:{y}']
    cmd+=['-frames:v','1','-c:v']+(['mjpeg','-q:v','2'] if overview else ['png'])
    data=check_output(cmd+['-f','image2pipe','-'])
    if not overview:
        assert int.from_bytes(data[16:20],'big')==w
        assert int.from_bytes(data[20:24],'big')==h
    return 'data:image/'+('jpeg' if overview else 'png')+';base64,'+b64encode(data).decode()
html=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Fourteen short inscriptions</title>
<style>body{font:1rem/1.5 system-ui;background:#fffdf6;color:#30251e;margin:auto;padding:1rem;max-width:70rem}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,29rem),1fr));gap:1rem}a{color:#6b3927}figure{margin:0}figure div{width:100%;display:grid;place-items:center;overflow:hidden;grid-template-columns:100%;grid-template-rows:100%}img{grid-area:1/1}figcaption{padding:.75rem 0}article{border-top:1px solid #dfcfb9}summary{cursor:pointer}details{margin:1rem 0}summary:focus,a:focus{outline:2px solid #735726}details img{max-width:100%;height:auto}</style>
<h1>Fourteen short inscriptions</h1><p>Unmarked details from ordinary Yale photographs. The browser turns the details into reading position. Angles are clockwise on the page. Pixel ranges refer to the unrotated original and include padding. Expand each overview for the surrounding rings.</p>''']
for s,(left,top,right,bottom) in [(121,(2650,530,4650,2430)),(130,(6300,810,7700,2080))]:
    src=scans[s]
    html.append(f'<h2>Scan {s}</h2><p><a href="../../../{src["file"]}">Local TIFF</a> · <a href="{src["yale_original_url"]}">Yale photograph</a></p><details><summary>Surrounding rings · x{left}–{right}, y{top}–{bottom}</summary><img src="{image(s,left,top,right,bottom,True)}" alt="Ring on scan {s}"></details><main>')
    for target,r in windows.items():
        if int(r['scan'])!=s:continue
        a=int(r['rotate_cw_deg'])
        x,y,u,v=[int(r[k])+d for k,d in zip(['tiff_x0','tiff_y0','tiff_x1','tiff_y1'],[-25,-25,25,25])]
        w,h=u-x,v-y
        c,t=abs(math.cos(math.radians(a))),abs(math.sin(math.radians(a)))
        W,H=c*w+t*h,t*w+c*h
        href=next(row['reader'] for row in out if row['target']==target)
        html.append(f'<article id="{target}"><figure><figcaption><a href="{href}"><b>{target}</b></a> · x{x}–{u}, y{y}–{v} · {a}°</figcaption><div style="aspect-ratio:{W/H:.5f}"><img alt="Inscription {target}" style="width:{w/W*100:.5f}%;transform:rotate({a}deg)" src="{image(s,x,y,u,v)}"></div></figure></article>')
    html.append('</main>')
html.append('</html>')
(here/'photos.html').write_text('\n'.join(html))

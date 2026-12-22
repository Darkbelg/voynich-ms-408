"""Audit current locations against inventory.cjs. Export angular audit from traced shared sides."""
from pathlib import Path
import math,csv,subprocess,json,hashlib,collections
D=Path(__file__).resolve().parent
A=D.parents[1]
CUR=A/'dictionary/10-review/visual/symbols/current'
def table(path):
    with path.open() as f:
        yield from csv.DictReader(f,delimiter='\t')
def write(name,head,rows):
    with (D/name).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)

def coords(angle,r=280):
    return round(4067+math.sin(math.radians(angle))*r),round(1723-math.cos(math.radians(angle))*r)

# Each hand-read x is the shared boundary at mid-height on the doubled quarter image.
# Mark columns are observations made separately at inspection. 1 = trace, 2/3 = count,
# ? means too faint or a possible confusion with the inner rim.
sides=[
[35,118,212,292,375,466,548,650,749,873,959,1066,1156,1252,1373],
[41,139,226,315,408,508,619,716,820,936,1054,1136,1247,1364],
[34,132,224,326,423,528,645,748,864,975,1072,1180,1288,1398],
[50,140,256,374,460,568,675,755,838,940,1027,1111,1205,1301,1386]]
traces=[
'0 2 0 2 0 2 0 2 0 2 0 2? 0 3 0',
'3 0 3 0 2 0 2 0 2 0 2 0 2? 0',
'2 0 3 0 3 0 2 0 2 0 2 0 2? 0',
'3 0 2 0 2 0 3 0 3 0 2 0 2? 0 2']
arches=[]
for quarter,marks in enumerate(sides):
    extend=marks+[1440+sides[(quarter+1)%4][0]]
    for x1,x2,tr in zip(extend[:-1],extend[1:],traces[quarter].split(),strict=True):
        a,b=quarter*90+x1/16,quarter*90+x2/16
        arches.append([len(arches)+1,quarter,x1,x2,round(a,2),round(b,2),*coords((a+b)/2),tr])
write('arches.tsv','arch quarter start_x end_x start_deg end_deg approx_x approx_y traces',arches)
print('quarters',list(map(len,sides)),'marked',sum(r[-1]!='0' for r in arches))

# Ray tip coordinates first estimated along the innermost arch edge.
tips=[(4112,1475),(4281,1620),(4224,1907),(3973,1966),(3818,1790),(3857,1587)]
rays=[]
for n,(x,y) in enumerate(tips,1):
    deg=math.degrees(math.atan2(x-4067,1723-y))%360
    radius=math.hypot(x-4067,1723-y)
    arch=next(r for r in arches if r[4]<=deg<r[5])
    rays.append([n,x,y,round(deg,2),round(radius),arch[0],round((deg-arch[4])/(arch[5]-arch[4]),2)])
write('tips.tsv','tip x y deg radius arch fraction',rays)
for ray in rays: print(ray)

def inventory(mode):
    cmd=['node',str(A/'parallel/inventory.cjs'),'--mode',mode,'126']
    stream=subprocess.check_output(cmd,text=True).splitlines()
    return [m for m in map(json.loads,stream) if m['word'] in {12600001+n*100 for n in range(125,131)}]
def audit():
    global book
    book=inventory('parts')
    assert all(r['panels']==[2] for r in book)
    assert [(m['id'],m['code']) for m in book]==[(m['id'],m['code']) for m in inventory('forms')]
    key={r['code']:r for r in table(CUR/'key.tsv')}
    words={int(r['word']):r for r in table(CUR/'words.tsv') if r['scan']=='126'}
    locations={int(r['ink']):r for r in table(CUR/'locations.tsv') if r['scan']=='126'}
    held={int(r['ink']) for r in table(CUR/'held.tsv') if r['scan']=='126'}
    out=[]
    for m in book:
        loc=locations[m['id']]; word=words[m['word']]
        assert (loc['code'] or None)==m['code']
        assert (loc['variant'] or None)==m['variant']
        assert loc['box']==' '.join(map(str,m['box']))
        assert not m['part'] and not m['aliases'] and not m['tentative'] and not m['feature']
        assert bool(m['code'] in key)==(m['id'] not in held)
        assert loc['ink'] in word['ink'].split()
        out.append([126,'f70r1',int(loc['segment'])-124,m['word'],m['id'],loc['code'],loc['variant'],loc['status'],loc['box'],word['box'],word['rotation'],loc['note']])
    write('ink.tsv','scan folio sector word ink group variant status ink_box word_box rotation note',out)
    print('book',collections.Counter(r[2] for r in out))
    source=next(r for r in table(A/'grounding/sources.tsv') if r['order']=='126')
    source['file']='../'+source['file']
    assert hashlib.sha256((D/source['file']).read_bytes()).hexdigest()==source['sha256']
    write('source.tsv',' '.join(source.keys()),[source.values()])
    assert hashlib.sha256((D/'first.md').read_bytes()).hexdigest()==(D/'first.sha256').read_text().split()[0]
if __name__=='__main__':audit()

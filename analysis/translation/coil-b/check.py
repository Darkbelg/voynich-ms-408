"""Reconcile f99r field notes with the book and record the offline source images."""
from pathlib import Path
import csv, hashlib, subprocess, json

here = Path(__file__).resolve().parent
root = here.parents[2]
current = root/'analysis/dictionary/10-review/visual/symbols/current'


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def read(path):
    with path.open() as f:
        yield from csv.DictReader(f,delimiter=',' if path.suffix=='.csv' else '\t')


def save(name,rows):
    with (here/name).open('w',newline='') as f:
        out=csv.DictWriter(f, fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


for line in (here/'first.sha256').read_text().splitlines():
    value,name=line.split()
    assert digest(here/name)==value
src=next(r for r in read(root/'analysis/dictionary/10-review/corpus/sources.csv') if r['order']=='175')
idx=next(r for r in read(root/'index.csv') if r['order']=='175')
assert all(src[k]==v for k,v in idx.items())
sources=[]
def add(key,local,url,author,date,version,part,checksum):
    assert digest(root/local.split('#')[0])==checksum
    sources.append(dict(id=key,local='../../../'+local,original=url,author=author,retrieved=date,
                        version=version,location=part,sha256=checksum))


add('175',src['file'],src['yale_original_url'],src['institution'],src['retrieved'],src['status'],
    'f99r, x600–2090 y1030–1500, central box x1046–1351 y1081–1471',src['sha256'])
plants={r['id']:r for r in read(root/'analysis/herbal-index/plants.tsv')}
hist={r['id']:r for r in read(root/'analysis/herbal-index/sources.tsv')}
used='''belluno-102-01 marciana-0909 marciana-0064 marciana-0851 m873-035-02 m873-112-01 m873-182-02 auslasser-097r
marciana-0141 m652-0112 clm28531-w3-099 egerton747-w3-101a auslasser-170r pavia-0128-01
well626-486-01 marciana-0969 m873-132-03 well626-419-02 vienna93-w3-047 rome-556-r jac-0109 cotton-053-01 belluno-115-01 belluno-199-01 marciana-0217
florence-0148-01 cotton-056-01 ma592-057r rome-075-r well336-049 well626-078-01 marciana-0342 m873-171-02 m652-0280'''.split()
for key in used:
    s,p=hist[key],plants[key]
    add(key,s['original'],s['url'],s['institution_or_author'],s['retrieved'],s['version_or_location'],
        p['title']+' '+p['date']+' '+p['location']+' '+p['label'],s['sha256'])
for s in read(root/'analysis/north-italy/herbals/sources.tsv'):
    if s['path'] in ['originals/marciana/'+i+'.jpg' for i in ['0063','0852','0910']]:
        add(Path(s['path']).stem,'analysis/north-italy/herbals/'+s['path'],s['url'],s['author_institution'],
            s['retrieved_utc'],s['version_or_scope'],'Lat. VI, 59, upper left heading',s['sha256'])
save('sources.tsv',sources)
for name,box in [('row',(465,880,2000,720)),('centre',(940,1030,660,450)),
                 ('echo',(1670,1020,290,240)),('other',(960,1670,730,490))]:
    subprocess.run(['vips','crop',str(root/src['file']),name+'.png',*map(str,box)],cwd=here,check=True)
choices={'A':'G87 G57 G63 G87','B':'G57 G54 G87 G54 G75','C':'G87 G57 G63 G57 G63',
         'D':'G2 G87 G3a G75','E':'G87 G3u G75','F':'G87 G3a G296 G87 G54 G75',
         'G':'G75 G3b G296 G87 G54 G64','H':'G2 G296 G87 G3b G2 G75'}
notes={175116001+j*1000+i:(k,g) for j,(k,seq) in enumerate(choices.items()) for i,g in enumerate(seq.split())}
for i in range(175004027,175004033):
    notes[i]=('above F','')
loc={int(r['ink']):r for r in read(current/'locations.tsv') if int(r['ink']) in notes}
assert len(loc)==45 and not any(int(r['ink']) in notes for r in read(current/'held.tsv'))
run_ids={v['word'] for v in loc.values()}
runs={r['word']:r for r in read(current/'words.tsv') if r['word'] in run_ids}
keys={r['code'] for r in read(current/'key.tsv')}
raw=subprocess.check_output(['node','analysis/parallel/inventory.cjs','--mode','forms','175'],cwd=root,text=True)
marks={m['id']:m for m in map(json.loads,raw.splitlines()) if m['id'] in notes}
rows=[]
for i,(k,g) in notes.items():
    r,m=loc[i],marks[i]
    run=runs[r['word']]
    assert r['code']==m['code'] and r['code'] in keys and i in map(int,run['ink'].split())
    compare=('later check' if not g else 'matches' if g==(m['variant'] or r['code']) else 'differs')
    assert (compare=='differs')==(i==175117001)
    rows.append(dict(cluster=k,ink=i,first=g,assignment=r['code'],tip=r['variant'],comparison=compare,
                     aliases=r['aliases'],part=r['part'],tentative=r['tentative'],status=r['status'],
                     box=r['box'],run=r['word'],run_box=run['box'],note=r['note'],
                     link=f'../../reading-book/index.html#175/{i}/0'))
assert [(r['assignment'],r['tip']) for r in rows if r['cluster']=='F']==[(r['assignment'],r['tip']) for r in rows if r['cluster']=='above F']
save('mapping.tsv',rows)
print('Verified',len(sources),'sources,',len(rows),'positions including 6 in the preceding line and',len(runs),'runs.')

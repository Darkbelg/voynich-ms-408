"""Cross-check all index rows, comparison links, input images and offline assets."""
import csv,hashlib,json,re
from pathlib import Path
from urllib.parse import unquote
from prepare import HERE,Image
def tsv(name):
    with open(name) as f:return list(csv.DictReader(f,delimiter='\t'))
def checkfile(p,sha):
    with open(p,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==sha,p
db=json.loads(Path('atlas.js').read_text()[12:].strip(' ;\n'))
entries=db['entries']
for r in tsv('sources.tsv'):
    checkfile(r['file'],r['sha256'])
    with Image.open('../parallel/plates/'+r['order'].zfill(3)+'.jpg') as im:
        assert im.size==(int(r['width']),int(r['height']))
        im.verify()
for r in tsv('references.tsv'):
    if r['file']!='-':checkfile(r['file'],r['sha256'])
for r in tsv('names/sources.tsv'):
    if r['file']!='-':checkfile(Path('names')/r['file'],r['sha256'])
plants=json.loads(Path('plant-names.js').read_text().removeprefix('const plantRecords=').rstrip(';\n'))
assert set(plants)=={k for k in entries if k.startswith('H')}
rows=tsv('plant-names.tsv')
assert len(rows)==len({(r['view'],r['rank']) for r in rows})==416
with open('../../Historical plant matches.csv',encoding='utf-8-sig') as source:
    baseline={line:r for line,r in enumerate(csv.DictReader(source),2) if r['Section']=='Herbal'}
for r in rows:
    k=r['view']
    record=baseline.pop(int(r['line']))
    assert entries[k]['folio']==record['Folio']==r['folio']
    assert entries[k]['pos']==record['Position']==r['position']
    assert record['Rank in historical reading']==r['rank']
    item=plants[k]['atlas'][int(r['rank'])-1]
    assert item['common']==record['Plant']==r['name'] and item['latin']==record['Taxon']==r['scientific']
    assert r['link']=='index.html#names/'+k
assert not baseline
earlier=Path('names/early.html').read_text()
garden=Path('names/garden.html').read_text()
assert earlier.count('<tr id=')==129 and garden.count('<tr id=')==567
attributions=tsv('names/studies.tsv')
assert len(attributions)==len({r['reference'] for r in attributions})==202
assert len({r['view'] for r in attributions})==115
for k,record in plants.items():
    assert 3<=len(record['atlas'])<=4 and f'id="L{record["earlyLine"]}"' in earlier
    if record['pageOnly'] or record['unmapped']:assert not record['studies']
    for candidate in record['studies']:
        for author,line in candidate['authors']:
            assert f'id="L{line}"' in garden
            assert any(r['view']==k and r['reference']=='names/garden.html#L'+str(line) for r in attributions)
    for key,line in record['unmapped']:assert f'id="L{line}"' in garden
assert all('Petersen' not in a[0] for c in plants['H113']['studies'] for a in c['authors'])
print('Verified all 134 plant views, 416 atlas names, 202 attributed proposals and both local registers.')
for k,e in entries.items():
    p=db['pages'][str(e['n'])]
    l,t,r,b=e['box']
    assert 0<=l<r<=p['w'] and 0<=t<b<=p['h'],k
    assert len(e['flora'])==4 and any(e['flora'][:3]) and e['note'],k
    with Image.open('tiles/'+k+'.jpg') as im:
        assert abs(im.width-im.height*(r-l)/(b-t))<3,k
        im.verify()
for directory in ['trial','sheets','overview','check105','picks/sheets','parts/sheets','parts/second']:
    for path in Path(directory).glob('*'):
        if path.suffix in ('.jpg','.png'):
            with Image.open(path) as im:im.verify()
assert len(entries)==306 and len(db['ink'])==172
assert len(db['points'])==24 and len(db['judgments'])==16
assert all(len(j)==2 for j in db['judgments'].values())
assert sum(r[0][1]==r[1][1]!='-' for r in db['judgments'].values())==11
for k,notes in db['points'].items():
    assert set(k.split('/'))<=entries.keys()
    assert {q[0] for q in notes}=={'different','shared'}
assert sum(map(len,db['points'].values()))==76
assert {r['id'] for r in tsv('botanical-index.tsv')}==entries.keys()
pairs=tsv('pairs.tsv')
assert len(pairs)==len({(r['small'],r['large']) for r in pairs})==172*134
assert sum(r['previous']=='short' for r in pairs)==16
key={r['small']:r for r in tsv('picks/key.tsv')}
choices=json.loads(Path('top-three.js').read_text().removeprefix('const picks=').rstrip(';\n'))
assert set(key)==set(choices)==set(db['ink'])
out=tsv('top-three.tsv')
assert len(out)==len({(r['small'],r['large']) for r in out})==516
for i,group in choices.items():
    assert len(group)==len(set(c['id'] for c in group))==3
    assert len({key[i][letter] for letter in 'ABCDEFG'})==7
    assert Path('picks/sheets/'+i+'.jpg').is_file()
for r in out:
    i,h=r['small'],r['large']
    c=choices[i][int(r['rank'])-1]
    assert c['id']==key[i][r['letter']]==h and h.startswith('H')
    assert c['text']==r['observation'] and c['part']==r['part'] and c['strength']==r['strength']
    assert r['link']=='index.html#'+i+'/'+h and r['sheet']=='picks/sheets/'+i+'.jpg'
    assert entries[h]['n']==int(r['scan']) and entries[h]['folio']==r['plant']
    l,t,u,v=entries[h]['box']
    assert c['box']==list(map(int,r['tile_percent'].split(',')))
    a,b,d,f=map(int,r['region_px'].split(','))
    assert l<=a<d<=u and t<=b<f<=v
    for pct,pos,low,high in zip(c['box'],(a,b,d,f),(l,t,l,t),(u,v,u,v)):
        assert abs(pos-low-pct*(high-low)/100)<.501
print('Verified all 516 archived comparisons against the seven-picture sheets.')
five=json.loads(Path('top-five.js').read_text().removeprefix('const comparisons=').rstrip(';\n'))
index=tsv('top-five.tsv')
assert len(index)==1495 and len(five)==172 and sum(map(len,five.values()))==299
codes={r['code']:(r['large'],r['part']) for r in tsv('parts/codes.tsv')}
keys={(r['small'],r['part']):r for r in tsv('parts/second-key.tsv')}
assert set(five)==set(db['ink'])
assert len(set((r['small'],r['part'],r['large']) for r in index))==1495
for i,parts in five.items():
    assert sum(a['main'] for a in parts.values())==1 and next(iter(parts.values()))['main']
    for p,a in parts.items():
        assert p in ('root','leaf','head') and len(a['items'])==len({c['id'] for c in a['items']})==5
        order=[(c['score'],c['points'][2],c['points'][1]) for c in a['items']]
        assert order==sorted(order)
for row in index:
    i,p,h=row['small'],row['part'],row['large']
    a=five[i][p]
    c=a['items'][5-int(row['rank'])]
    assert c['id']==h and codes[row['code']]==(h,p)
    assert keys[i,p][row['second_letter']]==row['code']
    assert row['second_sheet']=='parts/second/'+a['secondSheet']
    assert row['link']==f'index.html#{i}/{h}/features/{p}'
    assert row['observation']==c['text'] and row['strength']==c['strength']
    assert c['score']==float(row['score'])==sum(c['points'])
    assert c['points']==[sum(z)/2 for z in zip(*c['readings'])]
    for name,points in zip(('first','second'),c['readings']):
        assert sum(points)==int(row[name+'_score']) and ','.join(map(str,points))==row[name+'_points']
    for f in ('sheet','second_sheet'):assert Path(row[f]).is_file()
    for e,box,prefix in ((entries[i],a['box'],'small'),(entries[h],c['box'],'large')):
        assert e['n']==int(row[prefix+'_scan'])
        l,t,u,v=e['box']
        for pct,pos,low,high in zip(box,map(int,row[prefix+'_px'].split(',')),(l,t,l,t),(u,v,u,v)):
            assert abs(pos-low-pct*(high-low)/100)<.501
assert 'top-five.js' in Path('index.html').read_text() and 'top-three.js' not in Path('index.html').read_text()
print('Verified 299 same-part lists, both sets of 1,495 scores, ranking, links and both scan regions.')
w=tsv('writing.tsv')
assert len(w)==77 and {r['drawing'] for r in w if int(r['matches'] or 0)}=={'105','177'}
assert sum(int(r['strict_matches'] or 0) for r in w)==0
for path in ['README.md','index.html','f99r-96v/index.html','f99r-96v/README.md']:
    for ref in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"',Path(path).read_text()):
        link=unquote((ref[0] or ref[1]).split('#')[0])
        if link and not link.startswith('http'):assert (Path(path).parent/link).exists(),link
print('Verified all photographs and panel coordinates, 306 descriptions, 23,048 pairs, 76 landmarks, 16 trials and 77 writing checks.')

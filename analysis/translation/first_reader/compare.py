"""Reproduce the two local checks and the F212 control search from the live book."""
import csv
from collections import defaultdict, Counter
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BOOK = ROOT / 'analysis/parallel'
CURRENT = ROOT / 'analysis/dictionary/10-review/visual/symbols/current'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f, delimiter=',' if path.suffix == '.csv' else '\t')


def save(file, rows):
    with (HERE/file).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def space(vals):
    return ' '.join(map(str, vals))


def bounds(mm):
    return space(op(m['box'][i] for m in mm) for i,op in enumerate([min,min,max,max]))


def archive():
    records = {int(r['order']): r for r in read(ROOT/'analysis/initials/sources.tsv')}
    images = {int(r['order']): r for r in read(ROOT/'index.csv')}
    data = []
    for scan in sorted(herbs | {178,180}):
        i, r = images[scan], records[scan]
        assert i['sha256'] == r['sha256']
        file = ROOT / i['file']
        assert file.stat().st_size == int(i['bytes'])
        checked = scan in {28,32,35,36,42,47,86,178,180}
        if checked:
            assert hashlib.sha256(file.read_bytes()).hexdigest() == i['sha256']
        data.append(dict(scan=scan, local='../../../'+i['file'], original=i['yale_original_url'],
                         institution=r['institution'], version=i['image_id'], retrieval_record=r['retrieved'],
                         archived_as=r['status'], sha256=i['sha256'], inspected=int(checked)))
    b = next(row for row in read(ROOT/'analysis/bouchard-overlap/sources.csv')
             if row['local_path'].endswith('/2026-11-18-renvois-entre-plantes/RAPPORT.md'))
    file = '../../bouchard-overlap/'+b['local_path']
    assert hashlib.sha256((HERE/file).read_bytes()).hexdigest() == b['sha256']
    data.append(dict(scan='',local=file, original=b['original_url'], institution=b['publisher'],
                     version=b['commit'], retrieval_record=b['retrieval_date'], archived_as='GitHub',
                     sha256=b['sha256'], inspected=1))
    save('sources.tsv',data)


def markdata(m):
    row = locations[m['id'], m.get('part')]
    return {k: row[k] for k in ('ink','aliases','part','code','variant','slants','return_variant',
                                'contact','tentative','box','status','note')}


def local_inventory():
    spots, overview = [], []
    for (scan,panel,seg), mm in segments.items():
        if scan==178 and panel==2 and 10<=seg<=18:
            overview.append(dict(scan=scan, folio='f101r', segment=seg, box=bounds(mm),
                                 first_ink=mm[0]['id'],last_ink=mm[-1]['id'],
                                 runs=len({m['word'] for m in mm}), positions=len(mm),
                                 unresolved=space(m['id'] for m in mm if m['status']=='open')))
        for m in mm:
            if m['word'] in {18012101,18012201,18096201,18003702,18003703,18003803,18003804,
                              18011801,18011901,18012001,17801016,17801017,17801608,
                              17810101,17801121,71,72,97,3600706,3600707,3600708,3600804,
                              4200101,4200102,8601505,8601507,8601508,3200404,3200405,
                              4701602,4701603,2800408,3500102}:
                row=words[m['word']]
                spots.append(dict(scan=scan,folio=folio[scan,panel],panel=panel,segment=seg,
                                  word=m['word'],before_run=row['before'],after_run=row['after'],
                                  **markdata(m)))
            x,y,r,b=m['box']
            if scan==178 and r>3150 and x<7316 and y<2355 and b>45:
                assert panel==2 and 10<=seg<=18 and y>=1711
    save('passage.tsv',spots)
    save('lines.tsv',overview)
    for m in read(BOOK/'outside.csv'):
        if (m['scan']=='178' and int(m['right'])>3150 and int(m['left'])<7316
            and int(m['bottom'])>45 and int(m['top'])<2355):
            raise ValueError('Check additional location '+m['ink'])


def search(prose):
    # These are comparison hypotheses only. Neither ambiguous reading replaces the book.
    tests={
        'current full': (3,296,57,54,64,57,63,87,64),
        'first full': (3,87,54,64,57,63,9,64),
        'first with ring': (3,87,54,64,57,63,87,64),
        'no extra cup with projecting leg': (3,57,54,64,57,63,87,64),
        'extra cup with plain ring': (3,296,87,54,64,57,63,87,64),
        'current with scoop': (3,296,57,54,64,57,63,9,64),
        'no extra cup with projecting leg and scoop': (3,57,54,64,57,63,9,64),
        'extra cup with plain ring and scoop': (3,296,87,54,64,57,63,9,64),
        'current to crossing': (3,296,57,54),
        'first to crossing': (3,87,54),
        'current plus double loop': (3,296,57,54,64),
        'first plus double loop': (3,87,54,64),
        'current to hook': (3,296,57,54,64,57,63),
        'first to hook': (3,87,54,64,57,63),
        'no extra cup with projecting leg to hook': (3,57,54,64,57,63),
        'extra cup with plain ring to hook': (3,296,87,54,64,57,63),
        'current final five': (64,57,63,87,64),
        'first final five': (64,57,63,9,64),
        'double loop to hook': (64,57,63),
    }
    totals,examples=[],[]
    for name,q in tests.items():
        wanted=['G'+str(n) for n in q]
        counts=Counter()
        for (scan,panel,seg),mm in prose.items():
            seq=[m['code'] for m in mm]
            for i in range(len(seq)-len(q)+1):
                if seq[i:i+len(q)]!=wanted: continue
                end=i+len(q)
                hit=mm[i:end]
                runs=list(dict.fromkeys(m['word'] for m in hit))
                whole=(len(runs)==1 and (i==0 or mm[i-1]['word']!=runs[0])
                       and (end==len(mm) or mm[end]['word']!=runs[0]))
                counts.update(['segment'])
                if len(runs)==1: counts.update(['inside'])
                if whole: counts.update(['whole'])
                if whole and seg==1 and i==0: counts.update(['opening'])
                if name in ('double loop to hook','first to crossing'): continue
                examples.append(dict(test=name,scan=scan,folio=folio[scan,panel],segment=seg,
                    run_ids=space(runs),whole_run=int(whole),box=bounds(hit),ink=space(m['id'] for m in hit),
                    internal_gaps=space(words[w]['before'] for w in runs[1:]),
                    before_first_run=words[runs[0]]['before'],after_last_run=words[runs[-1]]['after'],
                    tentative=space(m['id'] for m in hit if m['tentative']),
                    variants=space(str(m['id'])+'='+m['variant'] for m in hit if m['variant']),
                    aliases=space(a for m in hit for a in m['aliases']),
                    parts=space(str(m['id'])+'='+str(m['part']) for m in hit if m.get('part') is not None)))
        totals.append(dict(test=name,groups=space(wanted),whole_run=counts['whole'],within_run=counts['inside'],
                           within_segment=counts['segment'],whole_opening_segment_1=counts['opening']))
    save('totals.tsv',totals)
    save('matches.tsv',examples)


if __name__ == '__main__':
    herbs=set()
    folio={(178,1):'f100v',(178,2):'f101r',(180,3):'f102r2'}
    for t in read(ROOT/'analysis/herbal-index/voynich.tsv'):
        if t['id'].startswith('H'):
            scan=int(t['scan'])
            herbs.add(scan)
            panel={'left panel':1,'middle panel':2,'right panel':3}.get(t['position'],0)
            folio[scan,panel]=t['folio']
    archive()
    relevant=herbs|{178,180}
    words={int(t['word']):t for t in read(CURRENT/'words.tsv') if int(t['scan']) in relevant}
    locations={(int(t['ink']),int(t['part']) if t['part'] else None): t for t in read(CURRENT/'locations.tsv')
               if int(t['scan']) in relevant}
    registered={t['code'] for t in read(CURRENT/'key.tsv')}
    held={int(t['ink']) for t in read(CURRENT/'held.tsv')}
    segments=defaultdict(list)
    p=subprocess.Popen(['node',str(BOOK/'inventory.cjs'),'--mode','forms',*map(str,sorted(relevant))],
                       stdout=subprocess.PIPE,text=True)
    for line in p.stdout:
        m=json.loads(line)
        s=m['scan']
        [panel]=m['panels']
        row=locations[m['id'],m.get('part')]
        assert row['box']==space(m['box']) and row['code']==(m['code'] or '')
        if m['code']: assert m['code'] in registered
        if s==180 and m['status']=='open': assert m['id'] in held
        segments[s,panel,int(row['segment'])].append(m)
    assert p.wait()==0
    local_inventory()
    prose={k:mm for k,mm in segments.items() if k[0] in herbs and k[:2] in folio and 1<=k[2]<=99}
    print(len({k[:2] for k in prose}), 'panels',len(prose),'segments',
          len({m['word'] for mm in prose.values() for m in mm}), 'runs')
    search(prose)

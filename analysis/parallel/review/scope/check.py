"""Replay the location screen and regenerate the illustrated comparisons."""
from collections import defaultdict
from pathlib import Path
import argparse
import hashlib
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from make_queue import BOOK, GUIDE, FIELDS, edition, page_rows, read

sys.path.insert(0, str(GUIDE))
from plates import sources, sheet

# These were first assessed in a later packet. Each can be followed to
# a separately indexed outline, sometimes on a different physical leaf.
DUPLICATES = {
    '81018013': 81020011,
    '147025011': 147026012,
    '149903001': 151014038, '149903002': 151014039,
    '149904001': 151015030, '149904002': 151015031,
    '155030045': 155031043, '155032009': 155033011,
    '191902001': (193031054, 193031055),
    '191902002': 193032051, '191902003': 193032052,
    '192032004': 190028003, '192032005': 190028004, '192032006': 190028005,
    '193041006': 193042008,
    '199012003': 199013001,
    '205013025': 205014022,
    '206951001': 204003005,
    '206952001': 204004005, '206952002': 204004006, '206952003': 204004007,
}

# Five protruding points, three stars on the sheet underneath.
STAR_TIPS = {
    '190952002': ((268,1339,300,1368), (-29,-4)),
    '190953001': ((290,2053,324,2081), (-26,-5)),
    '190953002': ((294,2104,326,2121), (-26,-5)),
    '190954001': ((295,2339,325,2368), (-25,-5)),
    '190954002': ((300,2377,325,2399), (-25,-5)),
}


def align(inside, leaf, box, radius=28):
    """Match one exposed strip independently, allowing only x and y shifts."""
    from PIL import ImageChops, ImageStat

    strip = inside.crop(box)
    a = ImageStat.Stat(strip)
    ax = a.mean[0]
    def correlation(dx, dy):
        patch = leaf.crop((box[0]+dx, box[1]+dy, box[2]+dx, box[3]+dy))
        b = ImageStat.Stat(patch)
        error = ImageStat.Stat(ImageChops.difference(strip, patch)).rms[0]
        # E[(A-B)^2] = E[A^2] + E[B^2] - 2 E[AB].
        twice_product = a.rms[0]**2 + b.rms[0]**2 - error**2
        return (twice_product - 2*ax*b.mean[0]) / (2*a.stddev[0]*b.stddev[0])

    shifts = range(-radius, radius+1)
    return max((correlation(dx, dy), dx, dy) for dx in shifts for dy in shifts)


def check_stars(plates):
    from PIL import Image
    with Image.open(BOOK.parents[1] / sources[190]['file']) as opening, \
            Image.open(BOOK.parents[1] / sources[188]['file']) as writing:
        inside, leaf = opening.convert('L'), writing.convert('L')
    panels = []
    for ink, (box, expected) in STAR_TIPS.items():
        score, dx, dy = align(inside, leaf, box, radius=38)
        assert (dx, dy) == expected and score > .82
        print(ink, 'to f105v', box, 'offset', (dx, dy), 'correlation', round(score, 3))
        if ink in ('190953002', '190954002'):
            continue
        x1, top, x2, bottom = box
        if ink == '190953001':
            bottom = STAR_TIPS['190953002'][0][-1]
        if ink == '190954001':
            bottom = STAR_TIPS['190954002'][0][-1]
        panels.extend([
            dict(scan=190, ink=ink, code='f106v', left=x1, top=top, right=x2, bottom=bottom),
            dict(scan=188, ink='Star', code='f105v', left=x1+dx, top=top+dy, right=x2+dx, bottom=bottom+dy),
        ])
    if plates:
        sheet(panels, HERE / 'f106v.png', across=2, width=545, height=289, zoom=1.55)


def check_holes():
    from PIL import Image
    cases = [
        (149, 151, (-9, -1), [(1894,1184,1939,1199), (1890,1225,1936,1239)]),
        (191, 193, (-7, 8), [(2100,2053,2138,2068), (2093,2084,2147,2106)]),
        (192, 190, (-2, -9), [(657,2024,684,2065), (684,2024,709,2065)]),
    ]
    for front, behind, expected, strips in cases:
        with Image.open(BOOK.parents[1] / sources[front]['file']) as opening, \
                Image.open(BOOK.parents[1] / sources[behind]['file']) as writing:
            inside, leaf = opening.convert('L'), writing.convert('L')
        for box in strips:
            score, dx, dy = align(inside, leaf, box)
            # The upper strip on f107r includes the shadow at the rim.
            minimum = .67 if front == 191 and box == strips[0] else .89
            assert (dx, dy) == expected and score > minimum
            print(front, 'to', behind, box, 'offset', (dx, dy), 'correlation', round(score, 3))

    # The upper row passes under loose fibres at the rim. Fit it
    # separately from the lower row to allow for local distortion.
    with Image.open(BOOK.parents[1] / sources[206]['file']) as opening, \
            Image.open(BOOK.parents[1] / sources[204]['file']) as writing:
        inside, leaf = opening.convert('L'), writing.convert('L')
    for box, expected in [((579,401,618,417), (4,-14)), ((581,444,630,467), (3,-13))]:
        score, dx, dy = align(inside, leaf, box)
        assert (dx, dy) == expected and score > .69
        print(206, 'to', 204, box, 'offset', (dx, dy), 'correlation', round(score, 3))


def last_opening():
    sheet([dict(scan=scan, ink=title, code=code, left=x1, top=top, right=x2, bottom=bottom)
           for scan, title, code, x1, top, x2, bottom in [
               (206, '206951–206952', 'f116v', 568,382,633,475),
               (204, '204003–204004', 'f115v', 571,369,636,462),
           ]], HERE / 'f116v.png', across=2, width=572, height=487, zoom=3.45)


def both_sides():
    panels = [
        (191, '191902001–003', 'f107r', 2075,2044,2160,2119),
        (193, '193031–193032', 'f108r', 2068,2052,2153,2127),
        (192, '192032004–006', 'f107v', 644,2008,720,2080),
        (190, '190028003–005', 'f106v', 642,1999,718,2071),
    ]
    sheet([dict(scan=scan, ink=title, code=code, left=x1, top=top, right=x2, bottom=bottom)
           for scan,title,code,x1,top,x2,bottom in panels],
          HERE / 'f107.png', across=2, width=592, height=422, zoom=2.53)


def border(x, y, polygon):
    """Shortest horizontal or vertical distance to the traced leaf edge."""
    pairs = list(zip(polygon, polygon[1:] + polygon[:1]))
    across = [abs(x - (a + (y-c)*(e-a)/(f-c))) for (a,c),(e,f) in pairs if (c>y) != (f>y)]
    along = [abs(y - (c + (x-a)*(f-c)/(e-a))) for (a,c),(e,f) in pairs if (a>x) != (e>x)]
    return min(across + along)


def check(plates):
    pages = {p['scan']:p for p in edition()['pages']}
    before = {r['ink']:r for r in read(HERE / 'before.tsv')}
    assert len(before) == 6731
    selected = list(read(HERE / 'locations.tsv'))
    assert len({r['ink'] for r in selected}) == len(selected)
    assert {(p['scan'], i):v for p in pages.values() for i,v in p.get('separate', {}).items()} == {
        (int(r['scan']), r['ink']):[r['category'],r['note']] for r in selected}
    months = defaultdict(list)
    opened = {r['ink']: r for r in read(HERE.parent / 'open.tsv')}
    assert {r['ink'] for r in selected if r['category'] in
            ('Repeated box', 'Through the hole')} == DUPLICATES.keys()
    assert {r['ink'] for r in selected if r['category'] == 'Star on f105v'} == STAR_TIPS.keys()
    assert {r['ink'] for r in selected if r['category'] == 'Fibres in opening'} == {'206951002'}
    for r in selected:
        if r['ink'] == '206952002':
            assert r['ink'] not in before and r['condition'] == 'Previously labelled'
            assert r['original'] == 'Group 87' and '204004006' in r['note']
            assert next(m for m in page_rows(204) if m[0] == 204004006)[2] == r['original']
            continue
        prior = before[r['ink']]
        if r['ink'] in DUPLICATES or r['ink'] in STAR_TIPS or r['ink'] == '206951002':
            owner = DUPLICATES.get(r['ink'], ())
            assert prior['condition'] == 'Unreviewed' and prior['reviewed'] == ''
            for other in (owner,) if isinstance(owner, int) else owner:
                assert str(other) in r['note'] and str(other) in opened[r['ink']]['note']
                mark = next(m for m in page_rows(other // 1000000) if m[0] == other)
                page = pages[other // 1000000]
                assert mark[3] != '?' or str(other) in page.get('localGroups', {})
                assert str(other) not in page.get('separate', {})
            prior = dict(prior, reviewed=opened[r['ink']]['batch'], condition=opened[r['ink']]['condition'])
        assert all(prior[k] == r[k] for k in r.keys() & prior.keys())
        if r['category'] == 'Month label':
            months[r['run']].append(r)
    assert len(months) == 12 and sum(map(len, months.values())) == 65
    assert {r['scan'] for r in selected if r['category']=='Month label'} == set(map(str,range(127,135)))
    # Mixed last line. Protect both groups resembling the body script.
    assert not {str(i) for i in range(206904001,206904009)} & pages[206]['separate'].keys()
    assert not any(i.startswith('9891') for i in pages[98]['separate'])
    candidates = []
    scans = {147, 149, 150, 151, 188, 190, 191, 192, 193}
    for scan, p in pages.items():
        by_id = {str(r[0]):r for r in page_rows(scan)}
        for r in (v for v in before.values() if int(v['scan']) == scan):
            scans.add(scan)
            mark = by_id[r['ink']]
            l,t,u,b = mark[5:9]
            assert list(map(str,[l,t,u,b])) == [r[k] for k in FIELDS[2:]]
            if scan in (2,206,208,211) or r['condition'] != 'Unreviewed':
                continue
            if int(r['segment'] or '0') > 900 or r['kind']=='outside register':
                continue
            if border((l+u)/2, (t+b)/2, p['polygon']) < 175:
                candidates.append(dict(file=p['source'], **{k:r[k] for k in FIELDS[1:]}))
    assert candidates == list(read(HERE / 'edges.tsv'))
    edge_ids = [r['ink'] for r in candidates]
    answers = []
    for name in ('edgesa','edgesb'):
        answer = list(read(HERE / (name+'.tsv')))
        assert [r['ink'] for r in answer] == edge_ids
        assert all(r['context'] and r['observation'] for r in answer)
        answers.append({r['ink'] for r in answer if r['context'] in ('writing','normal writing')})
    doubtful = [r for r in candidates if r['ink'] not in answers[0] & answers[1]]
    assert not set(edge_ids) & {r['ink'] for r in selected}
    for name in ('covera','coverb','annotations','otherwriting_a','otherwriting_b'):
        for r in read(HERE / (name+'.tsv')):
            scan = int(r['scan'])
            scans.add(scan)
            assert 0 <= int(r['left']) < int(r['right']) <= pages[scan]['width']
            assert 0 <= int(r['top']) < int(r['bottom']) <= pages[scan]['height']
            assert r['observation'].strip()
    for scan in sorted(scans):
        with (BOOK.parents[1] / sources[scan]['file']).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == sources[scan]['sha256']
    check_holes()
    check_stars(plates)
    if plates:
        last_opening()
        both_sides()
        sheet([dict(scan=scan, ink=title, code=code, left=x1, top=top, right=x2, bottom=bottom)
               for scan,title,code,x1,top,x2,bottom in [
                   (149,'149903–149904','f82r',1880,1174,1950,1248),
                   (150,'Reverse','f82v',847,1180,914,1256),
                   (151,'151014–151015','f83r',1871,1173,1941,1247),
               ]], HERE / 'hole.png', across=3, width=412, height=364, zoom=2.15)
        panels = []
        for run, rows in months.items():
            l,t,r,b = [func(int(row[k]) for row in rows) for k,func in zip(FIELDS[2:],(min,min,max,max))]
            scan = int(rows[0]['scan'])
            panels.append(dict(scan=scan,ink=run,code=f"Scan {scan}",left=l,top=t,right=r,bottom=b))
        sheet(panels, HERE / 'months.png', across=3, width=365, height=222, zoom=1.38)
        sheet([dict(r,scan=before[r['ink']]['scan'],code=before[r['ink']]['folio'][:9])
               for r in doubtful], HERE / 'edges.png', across=3, width=366,height=214,zoom=1.25)
        sheet([dict(r, scan=before[r['ink']]['scan'], code='Scan ' + before[r['ink']]['scan'])
               for r in doubtful], HERE / 'context.png', across=3, width=528, height=290, zoom=0.73)
    print(len(scans),'originals checked,',len(selected),'set aside,',len(months),'month labels,',
          len(candidates),'edge checks and',len(doubtful),'flagged by one or both readers')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plates', action='store_true')
    check(parser.parse_args().plates)

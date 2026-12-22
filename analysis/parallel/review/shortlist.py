"""List single gaps with an agreed candidate. This never updates the book."""
import argparse
import json
import re
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import file_digest
from subprocess import run

from compare import codes
from make_queue import BOOK, HERE, VISUAL, edition, page_rows, read, save


def shortlist():
    questions = list(read(HERE / 'queue.tsv'))
    unknown = {r['ink'] for r in questions}
    runs = {r['word']: set(r['ink'].split()) for r in read(VISUAL / 'symbols/words.tsv')}
    notes = {r['ink']: r['note'] for r in read(HERE / 'open.tsv')}
    pairs = {(p.parent.name, r['ink']): r for p in HERE.glob('*/compare.tsv')
             for r in read(p) if r['role'] == 'target'}
    # Keep one number per location even when one outline has multiple
    # index numbers or one location has several proposed parts.
    present = defaultdict(set)
    for page in edition()['pages']:
        skip = set(page.get('separate', {}))
        skip.update(map(str, page.get('folio', {}).get('ids', [])))
        skip.update(str(b) for k in ('shared', 'joined') for _, b in page.get(k, []))
        for ink, run, *_ in page_rows(page['scan']):
            if str(ink) not in skip:
                present[str(run)].add(str(ink))

    gaps = []
    counts = Counter()
    for q in questions:
        run, ink = q['run'], q['ink']
        if q['questions'] != '1' or ink not in runs.get(run, set()):
            continue
        assert present[run] & unknown == {ink}
        if not present[run] - unknown:
            continue
        counts[q['condition']] += 1
        if q['condition'] != 'Unclassified':
            continue
        pair = pairs.get((q['reviewed'], ink))
        if not pair or pair['outcome'] not in ('firm match', 'tentative match'):
            continue
        a, b = pair['reader1'], pair['reader2']
        if '?' in a + b:
            continue
        assert codes(a) == codes(b) and pair['run'] == run
        gaps.append(dict(first_pass=q['first_pass'], scan=q['scan'], folio=q['folio'],
                         run=run, ink=ink, reader1=a, reader2=b, reason_held=notes[ink],
                         before=q['before'], after=q['after'], batch=q['reviewed'],
                         **{k: q[k] for k in ('left', 'top', 'right', 'bottom', 'rotation')}))
    gaps.sort(key=lambda r: r['first_pass'], reverse=True)
    assert len({r['run'] for r in gaps}) == len(gaps)
    print(counts.total(), 'single gaps with context,', counts['Unclassified'], 'unclassified,',
          len(gaps), 'shared proposals,', sum(r['first_pass'] == '1' for r in gaps), 'first pass')
    return gaps


def context_reader(book):
    """Return the book's signs on the indexed line, in original scan coordinates."""
    segments = {(int(r['scan']), int(r['word'])): int(r['segment'])
                for r in read(VISUAL / 'symbols/words.tsv')}
    parts = json.loads((BOOK / 'parts.js').read_text().removeprefix('const group13=').removesuffix(';\n'))

    def line(page, run):
        scan = page['scan']
        rows = {r[0]: r for r in page_rows(scan)}
        aliases = {b for field in ('shared', 'joined') for _, b in page.get(field, [])}
        key = book['key'] | page.get('extraKey', {})
        marks = []

        def add(group, box, variant=None, tentative=False):
            l, t, r, b = box
            token = key.get(group, '?')
            code = variant or book['codes'].get(group, '')
            mark = dict(ink=k, run=str(word), symbol=token, code=code,
                        x=(l+r)/2, y=(t+b)/2, tentative=tentative)
            # Keep the pooled group and token for the existing repeat study.
            # The strip shows the same head or arm as the book at this location.
            if code in ('G3', 'G7'):
                form = page.get(code.lower(), {}).get(k)
                if form:
                    mark.update(formCode=form, formSymbol=book['variants'][form]['symbol'])
            marks.append(mark)

        for ink, word, group, _, _, l, t, r, b, _ in rows.values():
            k = str(ink)
            if ink in aliases or k in page.get('separate', {}):
                continue
            if segments.get((scan, word)) != segments[scan, int(run)]:
                continue
            if k in page.get('details', {}):
                variants = page.get('partVariants', {}).get(k, [])
                for i, (name, tentative, *box) in enumerate(page['details'][k]):
                    add(name, box, variants[i] if i < len(variants) else None, tentative)
                continue
            # Match the default separate-slant display in the visual book.
            boxes = parts.get(k) or page.get('local13', {}).get(k)
            if boxes:
                add('Group 57', boxes[0])
                for box in boxes[1:-1]:
                    add('Group 36005026', box, tentative=ink in page.get('tentative', []))
                tip = page.get('returnTips', {}).get(k, [None])[0]
                add('Group 30001014', boxes[-1], tip)
                continue
            for primary, other in page.get('joined', []):
                if primary == ink:
                    a, c, u, v = rows[other][5:9]
                    l, t, r, b = min(l, a), min(t, c), max(r, u), max(b, v)
            add(page.get('localGroups', {}).get(k, group), (l, t, r, b),
                page.get('inkVariants', {}).get(k), ink in page.get('tentative', []))
        return marks
    return line


def presentation(rows, export_photos=False):
    """Keep the original reader wording and point to the book's local photographs."""
    book = edition()
    pages = {p['scan']: p for p in book['pages']}
    context = context_reader(book)
    scans = {}
    crops = {}

    def location(r):
        n = int(r['scan'])
        page = pages[n]
        scans[n] = {k: page[k] for k in ('label', 'source', 'width', 'height', 'yale')}
        box = [int(r[k]) for k in ('left', 'top', 'right', 'bottom')]
        assert 0 <= box[0] < box[2] <= page['width'] and 0 <= box[1] < box[3] <= page['height']
        # A native-resolution, lossless window. Clamp at the photograph
        # boundary without shifting the centre of the indexed mark.
        l, t, u, v = box
        x = max(0, min((l+u)//2-220, page['width']-440))
        y = max(0, min((t+v)//2-150, page['height']-300))
        assert x <= l < u <= x+440 and y <= t < v <= y+300
        crop = (n, x, y)
        assert crops.setdefault(r['ink'], crop) == crop
        return dict(scan=n, ink=r['ink'], box=box, offset=[x,y])

    @lru_cache(maxsize=None)
    def records(batch, who, stage):
        # The pilot has separate a and b files for each reader.
        files = (HERE / batch).glob(f'*{who}-{stage}.tsv')
        data = [row for path in files for row in read(path)]
        result = {r['ink']: r for r in data}
        assert len(result) == len(data)
        return result

    guide = {r['code']: dict(symbol=r['symbol'], outline=r['outline'], check=r['check'], photos=[])
             for r in read(HERE / 'late-guide/definitions.tsv')}
    for r in read(HERE / 'late-guide/examples.tsv'):
        code = codes(r['code'])
        if code in ('G9a', 'G9b'):
            guide[code] = dict(guide['G9'], photos=[])
        photos = guide[code]['photos']
        if not any(item['ink'] == r['ink'] for item in photos):
            photos.append(dict(location(r), label=r['code']))
    cases = []
    for r in rows:
        if r['first_pass'] != '1':
            continue
        item = location(r)
        page = pages[item['scan']]
        batch, ink = r['batch'], r['ink']
        readers = []
        for who in ('1', '2'):
            raw = records(batch, who, 'raw')[ink]
            reading = records(batch, who, 'read')[ink]
            assert reading['reading'] == r['reader' + who]
            readers.append(dict(observation=raw['observation'], reading=reading['reading'], note=reading['note']))
        proposal = codes(r['reader1'])
        parts = proposal.split('+')
        assert all(g in guide for g in parts)
        # Other references are for comparison only. Prefer groups actually
        # named in the notes to the general contrasts from the guide.
        text = ' '.join([r['reason_held'], *(a['note'] for a in readers),
                         *(guide[g]['check'] for g in parts)])
        refs = list(dict.fromkeys(parts + [g for g in re.findall(r'\bG\d+[ab]?\b', text) if g in guide]))
        angle = page.get('stripAngles', {}).get(r['run'], int(r['rotation']))
        line = context(page, r['run'])
        assert [m['ink'] for m in line if m['run'] == r['run'] and m['symbol'] == '?'] == [ink]
        cases.append(dict(item, run=r['run'], angle=angle, batch=batch, proposal=proposal,
                          readers=readers, reason=r['reason_held'], refs=refs, line=line))
    ids = {x['ink'] for x in cases}
    assert len(cases) == len(ids)
    assert all(v['photos'] and all(p['ink'] not in ids for p in v['photos']) for v in guide.values())
    if export_photos:
        import csv
        with (VISUAL.parent / 'corpus/sources.csv').open() as f:
            sources = {int(r['order']): r for r in csv.DictReader(f)}
        dest = HERE / 'details'
        dest.mkdir(exist_ok=True)
        for n in scans:
            original = HERE.parents[2] / scans[n]['source']
            with original.open('rb') as f:
                assert file_digest(f, 'sha256').hexdigest() == sources[n]['sha256']
            for ink, (scan, x, y) in crops.items():
                if scan == n:
                    run(['vips', 'crop', original, dest / (ink+'.png'),
                         str(x), str(y), '440', '300'], check=True)
        print(len(crops), 'lossless windows from', len(scans), 'verified Yale photographs')
    return 'const reviewData=' + json.dumps(dict(cases=cases, guide=guide, scans=scans),
                                            ensure_ascii=False, separators=(',', ':')) + ';\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Refresh shortlist.tsv and candidates.js')
    parser.add_argument('--photos', action='store_true', help='Recreate the close-ups from the original TIFFs')
    args = parser.parse_args()
    path = HERE / 'shortlist.tsv'
    rows = shortlist()
    js = HERE / 'candidates.js'
    script = presentation(rows, args.photos)
    if args.write:
        save(path, rows)
        js.write_text(script)
    assert list(read(path)) == rows, 'Rebuild with review/shortlist.py --write'
    assert js.read_text() == script, 'Refresh candidates.js with review/shortlist.py --write'

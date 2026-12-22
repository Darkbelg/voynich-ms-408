"""Join the human plate inventory to the preserved manuscript-shelf facsimiles."""
import csv
import runpy
from collections import Counter, defaultdict
from functools import lru_cache

from PIL import Image

from archive import checksum, register
from sources import A, HERE, ROOT, read, write

SHELF = A / 'manuscript-shelf'
DIR = HERE / 'inputs' / 'shelf'
OUT = DIR.with_suffix('.tsv')
COVER = DIR / 'coverage.tsv'
LOCATIONS = DIR / 'locations.tsv'
FIELDS = 'view position box status label common taxon note'.split()


def source_path(name):
    return str((SHELF / name).relative_to(ROOT))


def code(book):
    if book['shelfmark'].startswith('Wellcome MS.'):
        return 'well' + book['shelfmark'].split('MS.')[1].lower().replace('.', '')
    return book['id'].replace('_', '-')


def inventory(book):
    path = DIR / 'plates' / (book + '.tsv')
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        assert reader.fieldnames == FIELDS, (book, reader.fieldnames)
        for n, row in enumerate(reader, 2):
            assert reader.line_num == n and None not in row, (path, n, row)
            assert all(v is not None and v == v.strip() for v in row.values()), (path, n, row)
            assert row['status'] in {'named', 'group', 'unnamed', 'uncertain'}, (path, n)
            assert row['status'] != 'named' or any(row[k] for k in ('label', 'common', 'taxon')), (path, n)
            yield n, row


@lru_cache(maxsize=None)
def size(image, sha):
    assert checksum(image) == sha, image
    with Image.open(ROOT / image) as im:
        return im.size


def material():
    books = read(SHELF / 'catalogue.tsv')
    ids = {b['id'] for b in books}
    assert len(books) == len(ids) == len({code(b) for b in books})
    for folder, suffix in (('plates', 'tsv'), ('reviews', 'md')):
        found = {p.stem for p in (DIR / folder).glob('*.' + suffix)}
        assert found == ids, (folder, 'unreviewed or unlisted', sorted(ids ^ found))
    batches = runpy.run_path(str(SHELF / 'collection.py'))
    latest = set(batches['archive_ids'] + batches['london'])
    assert latest <= ids
    views = defaultdict(dict)
    for v in read(SHELF / 'views.tsv'):
        view = int(v['view'])
        assert view not in views[v['id']]
        views[v['id']][view] = v
    assert views.keys() == ids
    reg = source_path('sources.tsv')
    sources = {r['local']: (line, r) for line, r in register(reg).items()}
    aliases = {(int(r['view']), int(r['item'])): r['id'] for r in read(DIR / 'sloane.tsv')}
    previous = {r['id'] for f in ('others', 'plates', 'wagner')
                for r in read(HERE / 'inputs' / (f + '.tsv')) if r['book'] == 'sloane4016'}
    assert len(aliases) == len(previous) and set(aliases.values()) == previous
    openings = {int(r['picture']): int(r['opening']) for r in read(DIR / 'well335-openings.tsv')}
    plates, coverage, locations = [], [], []
    for book in books:
        key, short = book['id'], code(book)
        total = int(book['views'])
        assert sorted(views[key]) == list(range(1, total+1))
        assert (DIR / 'reviews' / (key + '.md')).read_text().strip()
        assert (SHELF / 'books' / (key + '.html')).is_file()
        batch = 'Latest 29' if key in latest else 'Previous 13' if book['added'] == '2026-12-22' else 'First 15'
        counts = Counter()
        known = named = prev = 0
        crops = set()
        for line, row in inventory(key):
            view = int(row['view'])
            assert prev <= view <= total and view >= 1, (key, line, view)
            prev = view
            counts[view] += 1
            item = counts[view]
            v = views[key][view]
            loc = v['original'].split('#')[0]
            src_line, src = sources[loc]
            assert v['source_url'].split('#')[0] == src['original_url'], (key, view)
            image = source_path(v['image'])
            w, h = size(image, v['image_sha256'])
            box = row['box']
            if box:
                l, t, r, b = map(int, box.split(','))
                assert 0 <= l < r <= w and 0 <= t < b <= h, (key, line, box, w, h)
            assert (image, box) not in crops, (key, line, box)
            crops.add((image, box))
            named += int(any(row[k] for k in ('label', 'common', 'taxon')))
            old = aliases.pop((view, item), None) if key == 'sloane4016' else None
            pid = old or f'{short}-v{view:04d}-{item:02d}'
            opening = openings.pop(view) if key == 'jcufy2hj' else ''
            if opening:
                assert opening in (view, view+1) and ('view '+str(opening)) in row['note']
                text = views[key][opening]
                size(source_path(text['image']), text['image_sha256'])
            locations.append(dict(id=pid, shelf=key, view=view, item=item, opening=opening,
                                  record=f'analysis/herbal-index/inputs/shelf/plates/{key}.tsv#L{line}',
                                  image=image, box=box, label=row['label'], register=reg+'#L'+src_line))
            if old:
                known += 1
                continue
            title = src['institution'].split(',')[0]
            if key.startswith('ljs'):
                title = 'University of Pennsylvania'
            if key.startswith('cpp_'):
                title = 'College of Physicians of Philadelphia'
            if book['shelfmark'].startswith('Wellcome'):
                title = book['shelfmark']
            else:
                title += ', ' + book['shelfmark']
            label = v['label']
            position = row['position']
            where = []
            if label not in ('', '-') and not position.startswith(('p. '+label, 'f. '+label)):
                where.append(label)
            if position:
                where.append(position)
            if not label.startswith('PDF p. '):
                where.append('view ' + str(view))
            # The herbal in MS.409 and the last sketch in MS.574 are later
            # than the earliest hands in their respective volumes. See reviews.
            date = book['origin']
            if key == 'a6p5e6mk':
                date = 'Mid-15th century herbal in a composite volume'
            if key == 'mejce2xx' and view == 112:
                date = 'Northern Italy · late 15th-century addition'
            plates.append(dict(id=pid, book=short, title=title, date=date,
                               location=' · '.join(where), status=row['status'], label=row['label'],
                               common=row['common'], taxon=row['taxon'], image=image, box=box,
                               original=source_path(v['original']), url=v['source_url'],
                               register=reg + '#L' + src_line, note=row['note']))
        coverage.append(dict(shelf=key, book=short, batch=batch, shelfmark=book['shelfmark'],
                             title=book['title'], origin=book['origin'], views=total, illustrated=len(counts),
                             pictures=sum(counts.values()), with_names=named, existing=known,
                             added=sum(counts.values())-known))
    assert not aliases, aliases
    assert not openings, openings
    return plates, coverage, locations


def refresh(check=False):
    plates, coverage, locations = material()
    for path, rows in ((OUT, plates), (COVER, coverage), (LOCATIONS, locations)):
        if check:
            assert read(path) == [{k: str(v) for k, v in r.items()} for r in rows], path
        else:
            write(path, rows)
    print(f'{len(coverage)} shelfmarks, {sum(b["views"] for b in coverage)} views, '
          f'{len(locations)} plates including {len(locations)-len(plates)} existing, {len(plates)} new.', flush=True)


def matching_rows(refs, locations):
    """Include variant readings of the 19 reused crops in the name search only."""
    alternatives = {r['id']: r['label'] for r in locations if r['label']}
    return [dict(r, label=r['label']+'|'+alternatives[r['id']])
            if r['id'] in alternatives and alternatives[r['id']] != r['label']
            else r for r in refs]

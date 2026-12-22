"""Publish the offline reading book from the current visual book. No image inference."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
import subprocess
import shutil
from trials import LAYOUT, publish as publish_trials
from evidence.decisions import assign
from evidence.inspection.apply import apply as reconcile, render
from evidence.arms.history import compatibility
from evidence.pivot.publish import detached

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent/'parallel'
VIS = HERE.parent/'dictionary/10-review/visual'
CURRENT = VIS/'symbols/current'


def table(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def js(path, prefix):
    text = path.read_text().strip()
    assert text.startswith(prefix)
    return json.loads(text.removeprefix(prefix).rstrip(';'))


def margin_evidence(pages):
    """Show measured star positions independently of historic short-line selection."""
    lines={(p['scan'],n):runs for p in pages for n,k,runs in p['lines'] if k=='line'}
    stars={(int(t['scan']),int(t['row'])):t for t in table(HERE.parent/'blocks/tests/stars.tsv')}
    sensitivity={(int(t['scan']),int(t['row'])):t for t in table(HERE/'evidence/succession/alignment.tsv')}
    result={}
    for t in table(HERE.parent/'sentences/endings.tsv'):
        if t['star_next']!='1' or t['clear_match']!='1':continue
        s,n=int(t['scan']),int(t['next_row'])
        star=stars[s,n]
        assert int(star['alternate'])!=n and float(star['extra_distance'])>15
        last=lines[s,n-1][-1][5][-1]
        first=lines[s,n][0][5][0]
        for m,ink in [(last,t['ink'].split()[-1]),(first,t['next_ink'])]:
            assert int(ink)==m[0] or len(m)>6 and int(ink) in m[6],(s,n,ink,m)
        x,y=float(star['x']),float(star['y'])
        assert 0<x<pages[s-1]['width'] and 0<y<pages[s-1]['height']
        assert last[0] not in result
        test=sensitivity[s,n]
        assert all(test[key]==v for key,v in star.items())
        rivals={int(test[k]) for k in ('first','three')}-{n,0}
        assert len(rivals)<=1
        other=lines[s,rivals.pop()][0][5][0][0] if rivals else None
        result[last[0]]=[last[3],x,y,first[0],bool(int(t['short'])),other]
    return 'const marginStars='+json.dumps(result,separators=(',',':'))+';\n'


def trial_stops(pages):
    """Keep proposed ends separate from sign identity and physical line order."""
    rows = {(p['scan'], n): runs for p in pages for n, kind, runs in p['lines'] if kind == 'line'}

    def mark(scan, n, last_ink, reason):
        assert rows[scan, n][-1][5][-1][0] == last_ink, (scan, n, 'check end')
        stops = pages[scan-1].setdefault('stops', {})
        assert n not in stops
        stops[n] = reason

    # Use only the layout fields. Confirm both endpoints against this edition.
    for r in table(HERE.parent/'sentences/endings.tsv'):
        pilot = r['sample'] == 'pilot'
        if r['star_next'] != '1' or not (pilot or r['clear_match'] == r['short'] == '1'):
            continue
        scan, n = int(r['scan']), int(r['row'])
        assert int(r['next_row']) == n + 1
        assert rows[scan, n+1][0][5][0][0] == int(r['next_ink']), (scan, n, 'check start')
        mark(scan, n, int(r['ink'].split()[-1]), 'reviewed' if pilot else 'star')

    # Individually inspected on the ordinary photograph. No general page-end rule.
    mark(26, 5, 26005006, 'upper')
    mark(26, 10, 26018016, 'lower')
    return Counter(reason for p in pages for reason in p.get('stops', {}).values())


def export():
    book = js(BOOK/'book.js', 'const book=')
    straight = js(BOOK/'lines/map.js', 'const lineMap=')
    batches = json.loads((VIS/'batches.json').read_text())
    first = defaultdict(list)
    for name in json.loads((VIS/'index.json').read_text())['lines']:
        strip = json.loads((VIS/name).read_text())
        first[str(strip['scan'])].append(strip['line'])
    key = {r['code']: r['symbol'] for r in table(BOOK/'groups.tsv') if r['symbol']}
    # Search offsets count one JavaScript UTF-16 code unit per base sign.
    assert len(set(key.values())) == len(key) and '?' not in key.values()
    assert all(len(k.encode('utf-16-le')) == 2 for k in key.values())
    readings = defaultdict(list)
    by_scan = defaultdict(list)
    words = {int(w['word']): w for w in table(CURRENT/'words.tsv')}
    stats = Counter()
    # Full scans avoid duplicate or severed runs at panel boundaries.
    node = shutil.which('node') or Path.home()/'.local/bin/node'
    with subprocess.Popen([node, BOOK/'inventory.cjs', '--mode','parts'], stdout=subprocess.PIPE) as stream:
        for line in stream.stdout:
            m = json.loads(line)
            if m['status'] in ('folio','separate') or m['feature']:
                stats['excluded'] += 1
                continue
            assert m['status'] in ('form','open')
            assert key.get(m['code'],'?') == m['token']
            w = m['word']
            if w not in readings:
                by_scan[str(m['scan'])].append(w)
            assert m['scan']==int(words[w]['scan'])
            # Per-position fields. Optional trailing data supplies alternate ink IDs.
            item = [m['id'],m['code'] or '?',m['variant'] or '',m['part'] or 0,
                    int(m['tentative']),m['box']]
            if m['aliases']:
                item.append(m['aliases'])
            readings[w].append(item)
            stats[m['status']] += 1
        if stream.wait():
            raise RuntimeError('Visual book inventory unavailable')
    pages = []
    visited = set()
    for pg in book['pages']:
        scan = str(pg['scan'])
        batch = batches[scan]
        segments = sorted(first[scan]) + batch['segments']
        row_of = dict(zip(segments, batch['rows'], strict=True))
        assert len(row_of)==len(segments)
        horizontal = straight[scan]['rows']
        rings = {i for a,b,*_ in batch.get('rings',[]) for i in range(a,b+1)}
        on_segment = defaultdict(list)
        for word in by_scan[scan]:
            on_segment[int(words[word]['segment'])].append(word)
        assert on_segment.keys() <= row_of.keys()
        groups = defaultdict(list)
        for seg in segments:
            if seg in on_segment:
                row = row_of[seg]
                groups[row if row is not None else -seg].append(seg)
        lines = []
        for number in sorted(groups,key=lambda n:(n<0,abs(n))):
            pieces = groups[number]
            if str(number) in horizontal:
                kind = 'line'
                # The catalogue occasionally indexes the right fragment first.
                # Only reorder intact fragments. Keep all reviewed internal orders.
                pieces.sort(key=lambda s:min(int(words[w]['box'].split()[0]) for w in on_segment[s]))
                assert {w for s in pieces for w in on_segment[s]} == set(horizontal[str(number)]) & readings.keys()
            elif number < 0:
                kind = 'label'
            else:
                kind = 'ring' if rings.intersection(pieces) else 'turned'
            items = []
            for seg in pieces:
                for i,w in enumerate(on_segment[seg]):
                    assert w not in visited
                    visited.add(w)
                    r = words[w]
                    # Omit only the artificial end/start boundary. Recorded gaps
                    # on a continuous ring survive the division into strips.
                    join = bool(items and i==0 and r['before']=='start')
                    stats[kind+' joins'] += join
                    items.append([w,seg,r['before'],r['after'],int(join),readings[w]])
            stats[kind] += 1
            lines.append([abs(number),kind,items])
        pages.append(dict(scan=int(scan),label=pg['label'],width=pg['width'],
                          height=pg['height'],source=pg['source'],yale=pg['yale'],lines=lines))
    assert visited==readings.keys()
    # Compare ink order even when G13 expands to several positions. Features
    # such as diagram marks and high links stay in the photographic viewer.
    for w, entry in words.items():
        features = set(entry['features'].split())
        expected = [int(i) for i in entry['ink'].split() if i not in features]
        actual = [item[0] for item in readings.get(w, [])]
        assert list(dict.fromkeys(actual)) == list(dict.fromkeys(expected)), w
    assert stats['form']==sum(1 for r in table(CURRENT/'locations.tsv') if r['status']=='form') + sum(
        int(r['slants'])+1 for r in table(CURRENT/'locations.tsv') if r['code']=='G13')
    print('Earlier trial ends', dict(trial_stops(pages)))
    print(len(pages),'scans,',sum(bool(p['lines']) for p in pages),'with text,',len(visited),'runs',dict(stats))
    return dict(pages=pages, key=key, variants=book['variants'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    output = HERE/'readings.js'
    data = export()
    coverage = publish_trials(data['pages'])
    draft = []
    rows = assign(data['pages'], record=draft)
    reports = reconcile(data['pages'], rows, coverage)
    reports[HERE/'evidence/arms/decisions.tsv'] = render(draft)
    reports[HERE/'margins.js'] = margin_evidence(data['pages'])
    compatibility(data['pages'])
    detached(data['pages'])
    register = LAYOUT/'coverage.tsv'
    text = 'const manuscript='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n'
    if args.check:
        for path,report in reports.items():
            assert path.read_text()==report, f'Rebuild {path}'
        assert register.read_text()==coverage, 'Rebuild trial coverage'
        assert output.read_text()==text, 'Rebuild the reading book'
        pages = data['pages']
        from PIL import Image
        for pg in pages:
            with Image.open(BOOK/'plates'/f"{pg['scan']:03}.jpg") as plate:
                assert plate.size == (pg['width'],pg['height'])
            for _,_,runs in pg['lines']:
                for run in runs:
                    for mark in run[5]:
                        l,t,r,b = mark[5]
                        assert 0 <= l < r <= pg['width'] and 0 <= t < b <= pg['height']
        f11, f13 = pages[23], pages[25]
        def segments(page):
            return [list(dict.fromkeys(r[1] for r in runs)) for _,kind,runs in page['lines'] if kind=='line']
        assert segments(f11)==[[1,2],[3,4],[5,6],[7,8],[9,10],[11]]
        assert segments(f13)==[[1],[2],[3],[4],[5],[6,7,8],[9,10,11],[12,13,14],[15,16,17],[18]]
        assert segments(pages[112])[8:10]==[[12,11],[14,13]]
        label = next(r for _,_,runs in pages[160]['lines'] for r in runs if r[0]==16111501)
        assert [(m[0],m[2] or m[1]) for m in label[5][:3]] == [
            (161115002,'G87'),(161115001,'G7m'),(161115003,'G75')]
        print('Current inventory and segment checks passed.')
    else:
        for path,report in reports.items():
            path.write_text(report)
        register.write_text(coverage)
        temp = output.with_suffix('.tmp')
        temp.write_text(text)
        temp.replace(output)

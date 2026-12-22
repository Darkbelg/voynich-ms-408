"""Fail if any live table, photograph, or offline reading differs from the book."""
import base64
from collections import Counter
import json
import re
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image, ImageFont
from editor import Editor, HERE, ROOT
from symbol_gallery import build, prepare, embedded_forms, FONT
from symbols import OUT
from current_inventory import CURRENT, catalogue, export, load_marks, read_table


def check():
    marks = load_marks()
    editor = Editor(HERE/'decisions.json')
    # Rebuild in isolation to detect drift, including variants, sources and coordinates.
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)/'current'
        rows = export(editor, marks, folder)
        data = prepare(editor, rows, marks, folder)
        build(data, Path(tmp))
        for p in folder.iterdir():
            assert p.read_bytes()==(CURRENT/p.name).read_bytes(), f'Stale {p.name}'
        assert (Path(tmp)/'index.html').read_text()==(OUT/'index.html').read_text(), 'Stale gallery'

    html = (OUT/'index.html').read_text()
    assert embedded_forms() in html and 'id="style"' not in html
    assert all('pair' not in group for group in data['groups'])
    for _, file, url in data['sources'].values():
        assert (ROOT/file).is_file() and (OUT/'../../../../../'/file).samefile(ROOT/file)
        assert url.startswith('https://collections.library.yale.edu/')
    for ref in ('held.tsv','key.tsv','locations.tsv','words.tsv','counts.json'):
        assert (CURRENT/ref).is_file()
    tags = catalogue()
    remap = {card['symbol']:card['ascii'] for card in tags.values()}
    face = ImageFont.truetype(str(FONT / 'MS408Forms.ttf'), 80)
    assert face.getname()[0] == 'MS 408 Forms'
    missing = bytes(face.getmask('\uffff'))
    for symbol in remap.keys() | {'◬'}:
        assert bytes(face.getmask(symbol)) != missing, f'No glyph for {symbol}'
    expected = Counter()
    seen = set()
    for m in marks:
        if m['status']=='form':
            expected[m['word'],m['id'],tags[m['group']]['symbol']] += 1
        elif m['status']=='open':
            expected[m['word'],m['id'],'?'] += 1
        if m.get('formToken'):
            assert data['variants'][m['id']]==m['formToken']
        seen.add(m['id'])
        seen.update(m['aliases'])
    assert len(seen)==sum(p['size'] for p in json.loads(
        (ROOT/'analysis/parallel/book.js').read_text().removeprefix('const book=').rstrip(';\n'))['pages'])
    found = Counter()
    run_order = {}
    for m in marks:
        if m['status'] in ('form','open'):
            run_order.setdefault(m['word'], []).append(m['id'])
    freq = Counter(w['symbols'] for w in rows if w['status']=='comparable')
    for w in rows:
        assert list(map(int,w['ink'].split())) == run_order.get(w['word'], []), w['word']
        units = re.findall(r'(?:\[[^\]]+\]|.)~?', w['symbols'])
        assert ''.join(units)==w['symbols']
        assert w['ascii']==' '.join(''.join(remap.get(c,c) for c in u) for u in units)
        assert (w['sequence_count'] or 0) == (freq[w['symbols']] if w['status']=='comparable' else 0)
        if w['span']:
            assert 'high link' in w['status'] and not w['sequence_count']
        for n,u in zip(map(int,w['ink'].split()),units,strict=True):
            found[w['word'],n,u[1] if u[0]=='[' else u[0]] += 1
    assert found==expected
    open_rows = read_table(CURRENT/'held.tsv')
    held = {int(r['ink']) for r in open_rows}
    assert held=={m['id'] for m in marks if m['status']=='open'}
    queue = {int(r['ink']):r for r in read_table(ROOT/'analysis/parallel/review/queue.tsv')}
    assert held == queue.keys() and len(held) == len(open_rows)
    for r in open_rows:
        q = queue[int(r['ink'])]
        assert r['note'].split(' · ', 1)[0] == q['condition'] and r['note'], r
        assert (r['scan'],r['word'],r['box']) == (q['scan'],q['run'],
            ' '.join(q[k] for k in ('left','top','right','bottom'))), r
    counts = Counter(m['code'] for m in marks if m['status']=='form')
    assert set(counts) <= {g['code'] for g in data['groups']}
    for g in data['groups']:
        assert counts[g['code']]==g['count']
        for n in g['examples']:
            w = data['plates'][n]['word']
            assert found[w,n,g['symbol']] if g['count'] else n in held
    for n,p in data['plates'].items():
        w = data['words'][p['word']]
        assert str(n) in w[3].split()
        l,t,width,height = p['frame']
        x,y,a,b = p['source']
        assert l<=x<a<=l+width and t<=y<b<=t+height
        if n in data['spans']:
            span = data['spans'][n]
            for side in ('left','right'):
                x1,y1,x2,y2 = span[side]
                assert l<=x1<x2<=l+width and t<=y1<y2<=t+height
            for wid in span['words']:
                assert int(data['words'][wid][12])==n
        with Image.open(BytesIO(base64.b64decode(p['image']))) as im:
            im.load()
            assert im.size==(width,height)
    print('Verified',len(seen),'on-page IDs,',len(rows),'runs and',len(data['plates']),'embedded details.')


if __name__ == '__main__':
    check()

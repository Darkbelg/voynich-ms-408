"""Publish an offline specimen book from existing numbered locations.

Choose the existing group cover first and further examples in catalogue order
from other photographs when available. No image content influences selection.
"""
import base64
import json
from collections import defaultdict
from io import BytesIO
from PIL import Image
from editor import HERE, ROOT
from symbols import OUT, write_table
from current_inventory import CURRENT, catalogue, export, load_marks, reading_note

FONT = ROOT / 'analysis/font'


def embedded_forms():
    css = (FONT / 'forms.css').read_text()
    face = FONT / 'MS408Forms.ttf'
    if css.count(face.name) != 1:
        raise ValueError(f'Expected a single {face.name} URL in forms.css')
    return css.replace(face.name, 'data:font/ttf;base64,' + base64.b64encode(face.read_bytes()).decode('ascii'))


def prepare(editor, rows, marks, folder):
    atlas = editor.data['atlas']
    groups = defaultdict(list)
    locations, variants, open_notes = {}, {}, {}
    held = []
    scans = atlas['scans']
    by_word = {row['word']:row for row in rows}
    special = {int(k):name for k,name in atlas['features'].items()}
    aliases = {}
    split = set()
    for m in marks:
        n = m['id']
        aliases.update({other:n for other in m['aliases']})
        if m['part']:
            split.add(n)
        locations[n] = (by_word[m['word']], m['box'])
        if m['status']=='form':
            groups[m['group']].append(n)
            if m.get('formToken'):
                variants[n] = m['formToken']
        elif m['status']=='open':
            held.append(n)
            open_notes[n] = reading_note(m)
    for n, link in atlas['spans'].items():
        for end in link['feet']:
            if end is not None:
                assert locations[aliases.get(end,end)][0]['word'] in link['words']
    def scan(n):
        return locations[n][0]['scan']

    def select(ids, cover, limit):
        picked = [cover] if cover in ids else []
        seen = set(map(scan, picked))
        for n in ids:
            if len(picked) >= limit:
                break
            if scan(n) not in seen:
                picked.append(n)
                seen.add(scan(n))
        for n in ids:
            if len(picked) >= limit:
                break
            if n not in picked:
                picked.append(n)
        return picked

    families = []
    for name, card in catalogue().items():
        ids = groups[name]
        # Use full, individually numbered examples for photographs. Count every part.
        choices = [n for n in ids if n not in split]
        cover = atlas['covers'].get(name)
        if name == 'Group 114017005':
            cover = 114017005
        examples = select(choices, cover, 3)
        if not ids and cover in held:
            examples = [cover]  # Historical comparison only, e.g. G19.
        if not examples:
            raise ValueError(f'No photograph for {name}')
        families.append(dict(name=name, combo=card['combo'], symbol=card['symbol'],
                             code=card['code'], count=len(ids), scans=len(set(map(scan,ids))),
                             examples=examples))
    # Show the disputed variants alongside the existing covers, without
    # selecting examples by image content or changing a saved decision.
    more = {'Group 7':[131008,141032001,160001001,160007007,189022034],
            'Group 169008002':[119083001,114017006,114049007,114035001],
            'Marked':[176033008,156013002,156013005,60001903]}
    for f in families:
        for i in more.get(f['name'],[]):
            if i in groups[f['name']] and i not in f['examples']:
                f['examples'].append(i)
    held_examples = select([n for n in held if n not in special], None, 15)
    pending = defaultdict(list)
    for n in list(special) + held_examples + [i for f in families for i in f['examples']]:
        pending[scan(n)].append(n)
    plates = {}
    for s, ids in pending.items():
        with Image.open(ROOT/scans[s]['path']) as im:
            for n in ids:
                w, (x,y,a,b) = locations[n]
                l, t = max(0,x-159), max(0,y-109)
                r, d = min(im.width,a+159), min(im.height,b+109)
                buf = BytesIO()
                im.crop((l,t,r,d)).save(buf, 'WEBP', lossless=True, method=2)
                plates[n] = dict(word=w['word'],source=[x,y,a,b],frame=[l,t,r-l,d-t],
                                 image=base64.b64encode(buf.getvalue()).decode('ascii'),
                                 near=atlas.get('manualRefs',{}).get(str(n),[]), note=open_notes.get(n,''))
    write_table(folder / 'held.tsv', [dict(ink=n,word=locations[n][0]['word'],scan=scan(n),
                 folio=scans[scan(n)]['folio'],box=' '.join(map(str,locations[n][1])),
                 note=open_notes[n],
                 file=scans[scan(n)]['path'],yale=scans[scan(n)]['url']) for n in held])
    sources = {s: [scans[s]['folio'],scans[s]['path'],scans[s]['url']] for s in sorted({w['scan'] for w in rows},key=int)}
    words = {w['word']:[int(w['scan']), w['segment'], w['symbols'], w['ink'], w['box'], w['rotation'],
                        w['status'], w['before'], w['after'], w['original_count'], w['sequence_count'], w['features'], w['span'], w['details'], w['original_ink']] for w in rows}
    return dict(groups=families, aliases=aliases, variants=variants, plates=plates, features=special, spans=atlas['spans'],
                revisions=atlas['reviewedForms'], held=held_examples, sources=sources, words=words)


def build(data, folder=OUT):
    summary = json.loads((folder/'current/counts.json').read_text())
    sample = [int(x) for x in (OUT/'sample.txt').read_text().splitlines()]
    payload = json.dumps(dict(**data, counts=summary, sample=sample),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    template = (HERE / 'symbol-gallery.html').read_text()
    assert template.count('/*DATA*/') == template.count('/*FORMS*/') == 1
    html = template.replace('/*FORMS*/', embedded_forms()).replace('/*DATA*/', payload)
    pending = folder/'index.html.tmp'
    pending.write_text(html)
    pending.replace(folder/'index.html')


def publish():
    from editor import Editor
    editor = Editor(HERE/'decisions.json')
    marks = load_marks()
    rows = export(editor, marks)
    build(prepare(editor, rows, marks, CURRENT))


if __name__ == '__main__':
    # The book build always publishes the dictionary from the same revision.
    from current_inventory import BOOK
    import subprocess
    import sys
    subprocess.run([sys.executable, BOOK/'build.py'], check=True)

"""Rebuild the offline canister catalogue with the book's current whole forms."""
import occurrences
import overlaps
import plants
import plant_words
import base64, csv, hashlib, json, subprocess, tempfile
from collections import defaultdict
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = HERE.parents[1]
STUDY = A/'translation/vessels'
CURRENT = A/'dictionary/10-review/visual/symbols/current'


def rows(path):
    with path.open(encoding='utf-8') as f:
        yield from csv.DictReader(f, delimiter='\t')


def encode(path):
    return base64.b64encode(path.read_bytes()).decode()


notes = {r['id']: r for r in rows(HERE/'notes.tsv')}
objects = list(rows(STUDY/'vessels.tsv'))
assert list(notes) == [r['vessel'] for r in objects] == [f'V{i:02}' for i in range(1,46)]
sources = {r['order']:r for r in rows(A/'grounding/sources.tsv')}
selected = {r['run']:r for r in rows(STUDY/'inscriptions.tsv') if r['vessel'] in notes}
words = {w['word']:w for w in rows(CURRENT/'words.tsv') if w['word'] in selected}
held = {r['ink'] for r in rows(CURRENT/'held.tsv') if r['word'] in words}
symbols = {r['code']: r['symbol'] for r in rows(CURRENT/'key.tsv')}
scans = sorted(set(r['scan'] for r in objects))
marks = defaultdict(list)
data = subprocess.check_output(['node', A/'parallel/inventory.cjs','--mode','forms', *scans])
for m in map(json.loads, data.splitlines()):
    if str(m['word']) in selected:
        marks[str(m['word'])].append(m)
locations = defaultdict(list)
for r in rows(CURRENT/'locations.tsv'):
    if r['word'] in words:
        locations[r['word']].append(r)
assert marks.keys() == words.keys() == selected.keys()
for w, mm in marks.items():
    assert [str(m['id']) for m in mm] == words[w]['ink'].split()
    assert len(locations[w]) == len(mm)
    for m, r in zip(mm, locations[w]):
        assert (str(m['id']),m['code'] or '',m['variant'] or '') == (r['ink'],r['code'],r['variant'])
        assert m['code'] in symbols or str(m['id']) in held
for s in scans:
    path = A/'grounding'/sources[s]['file']
    assert hashlib.sha256(path.read_bytes()).hexdigest() == sources[s]['sha256']


v26_trials = {tuple(seq.split()): [] for seq in (
    'G87 G5 G8 G54 G57 G63', 'G87 G63 G57 G54 G57 G63')}
v24_tail = ('G64','G87','G64','G75')
# Catalogue proposals only. Keep the visual book intact for comparison.
edits = {
    '16211301': {-1: 'G54'},
    '17513301': {0: marks['17513301'][-1]['code']},
    '17610101': {-1: 'G75'},
    '17610201': dict(enumerate(v24_tail, 4)),
}
v24_hits = []
matches = occurrences.catalogue(selected, v26_trials, {('17610201',v24_tail): v24_hits})
plant_hits = plant_words.collect(matches, selected)


def box(w):
    return list(map(int, words[w]['box'].split()))


def photo(s, bounds, alt, cls):
    src = A/'grounding'/sources[s]['file']
    x,y,r,b = bounds
    with tempfile.TemporaryDirectory() as d:
        out = Path(d)/'detail.jpg'
        subprocess.run(['vips','crop',src,str(out)+'[Q=95,strip]',str(x),str(y),
                        str(r-x),str(b-y)],check=True)
        return f'<img class="{cls}" alt="{escape(alt)}" src="data:image/jpeg;base64,{encode(out)}">'


def context(s, bounds):
    x,y,r,b = bounds
    return photo(s,[max(0,x-145), max(0,y-185), min(int(sources[s]['width']),r+560),
                    min(int(sources[s]['height']),b+305)],'Wider view of the drawing and neighbouring ink','context')


def description(w):
    mm = marks[w]
    ids = ' '.join(str(m['id']) for m in mm)
    codes = ' '.join((m['variant'] or m['code'] or '?') +
                     (f"({m['slants']})" if m['code']=='G13' else '') for m in mm)
    return (f'<p><a href="../../reading-book/index.html#{mm[0]["scan"]}/{mm[0]["id"]}/{matches[w][0][0][3]}">Run {w}</a>'
            f' · {words[w]["box"]}<br>{codes}<br>Ink {ids}</p>')


def reading(s, group, title):
    x,y,r,b = [f(t) for f,t in zip((min,min,max,max),zip(*(box(w) for w in group)))]
    image = photo(s,[x-12,y-10,r+12,b+14],title,'line')
    text = ' '.join(''.join('?' if m['tentative'] else m.get('formToken') or m['token']
                             for m in marks[w]) for w in group)
    if set(text)=={'?'}:
        text = '<span class="unknown">All positions unresolved</span>'
    else:
        text = '<span class="forms">'+text.replace('?', '<i>?</i>')+'</span>'
    return f'<div class="label"><small>{title}</small>{image}{text}</div>'


def v24_comparisons():
    herbal = {int(p['scan']) for p in rows(A/'rescan/shared/panels.tsv')
              if p['section']=='H' and p['panel']=='0'}
    links = []
    for scan, folio, n, kind, w, ink, part, seq in v24_hits:
        ref = f'{occurrences.BOOK}{scan}/{ink}/{part}'
        label = 'Whole run' if len(seq)==4 else f'Last four of {len(seq)}'
        if scan in herbal:
            label += ' · plant page'
        links.append(f'<a href="{ref}" target="_blank" rel="noopener">{escape(folio)} · {kind} {n}'
                     f'<span>{label} · ink {ink}</span></a>')
    eight = [r for r in v24_hits if len(r[-1])==8]
    assert [r[4] for r in eight] == ['6700202']
    assert eight[0][-1][:4] == ('G87','G3','G296','G296')
    plants_found = sum(r[0] in herbal for r in v24_hits)
    return (f'<details class="wordplants" id="words-V24"><summary>Proposed ending · {len(links)} runs, '
            f'{plants_found} on plant pages</summary>'
            '<p>Only f34r also has eight positions. Its first two and last four groups agree. '
            'The middle has two open cups. No full match with the third group on V24 read as G57.</p>'
            '<div class="passage"><div class="plants">'+plants.tile('H065')+'</div><div>'
            '<a href="../../reading-book/index.html#67/67002006/0">f34r · first line</a>'
            + photo('67',[1348,268,1588,417],'f34r · eight groups','snippet')+'</div></div>'
            '<div class="places"><div class="links">'+''.join(links)+'</div></div></details>')


primary = {}


def article(v):
    id, s = v['vessel'],v['scan']
    title, note = notes[id]['title'],notes[id]['note']
    bounds = list(map(int,v['box'].split()))
    if id=='V42':
        bounds[3] = 1485  # include the middle foot
    runs = (v['enclosed_runs'] or v['nearby_runs']).split()
    assert all(selected[w]['vessel']==id and selected[w]['scan']==s for w in runs)
    status = ('inside' if v['enclosed_runs'] else 'assigned' if id=='V44' else
              'beside' if int(id[1:])<=18 or id=='V27' else 'none')
    titles = {'V44':['Canister name · beside upper blue band'], 'V19':['Top oval'], 'V41':['Top line','Middle line','Bottom line'],
              'V42':['Upper drum','Pedestal'], 'V43':['Lower drum'], 'V06':['Beneath the feet'],
              'V18':['Beneath the feet'], 'V13':['Upper line nearby','Lower line nearby'],
              'V27':['Below the base'], 'V11':['Beside the point']}
    main = {'V11':runs[1:], 'V27':runs[:1]}.get(id, [] if status=='none' else runs)
    primary.update({w: id for w in main})
    groups = [main] if id=='V18' else [[w] for w in main]
    labels = ''.join(reading(s,g,titles.get(id,['On the body' if status=='inside' else 'Nearby'])[i])
                     for i,g in enumerate(groups))
    if id == 'V24':
        assert main == ['17610201']
        mm = marks[main[0]]
        assert [m['code'] or '?' for m in mm] == ['G87','G3','G57']+['?']*5
        book_reading = labels
        prefix = ''.join(m.get('formToken') or m['token'] for m in mm[:3])
        tail = ''.join(symbols[c] for c in v24_tail)
        labels = ('<div class="label"><small>Working reading · proposed ending</small>'
                  + photo(s,[430,1197,670,1346],'V24 · writing in red paint','line')
                  + f'<span class="forms">{prefix}<i>?</i><mark>{tail}</mark></span></div>'
                  '<p>Both readers suggest G54 at position four. <a href="v24.md">Compare the ink</a></p>')
    if id == 'V22':
        assert main == ['17513301']
        mm = marks[main[0]]
        assert [m['code'] or '?' for m in mm] == ['?', 'G3', 'G296', 'G87', 'G54', 'G64', 'G75']
        book_reading = labels
        end = mm[-1]['token']
        middle = ''.join(m.get('formToken') or m['token'] for m in mm[1:-1])
        labels = ('<div class="label"><small>Working reading · G75 at both ends</small>'
                  + photo(s, [282,2645,502,2784], 'V22 · complete stripe and tails', 'line')
                  + f'<span class="forms"><mark>{end}</mark>{middle}<mark>{end}</mark></span></div>'
                  '<details><summary>Compare the first and last signs</summary>'
                  f'<img class="line" src="data:image/png;base64,{encode(HERE/"v22-ends.png")}" '
                  'alt="First sign at left and last sign at right, V22">'
                  '<p>Both have a low curl and a descending right edge. Paint obscures the first tail. '
                  '<a href="v22.md">Review notes</a></p></details>')
    if id == 'V26':
        assert main == ['17610401']
        assert [m['code'] or '?' for m in marks[main[0]]] == ['G87','?','G54','G87','?']
        book_reading = labels
        labels = ('<div class="label"><small>Six signs · proposed readings</small>'
                  + photo(s, [490,2610,675,2720], 'V26 · middle of the red field', 'line'))
        for label, (codes, places) in zip('AB', v26_trials.items(), strict=True):
            groups = [symbols[c] for c in codes]
            labels += (f'<small>Reading {label}</small><span class="forms" title="{" ".join(codes)}">{groups[0]}'
                       f'<mark>{"".join(groups[1:3])}</mark>{"".join(groups[3:])}</span>')
            for scan, ink, part in places:
                labels += f'<a href="{occurrences.BOOK}{scan}/{ink}/{part}">Scan {scan} · {ink}</a>'
        labels += ('</div><p>The highlighted pair lies across a break in the paint. '
                   '<a href="v26.md">Compare the two readings</a></p>')
    if id == 'V06':
        assert main == ['16211301'] and str(marks[main[0]][-1]['id']) == '162113008'
        if not marks[main[0]][-1]['code']:
            example = symbols[edits[main[0]][-1]]
            labels += (f'<p>Possible last sign · G54 <span class="forms">{example}</span></p>'
                       '<details><summary>Compare the last three signs on f88v</summary>'
                       f'<img class="line" src="data:image/png;base64,{encode(HERE/"v06-ending.png")}" '
                       'alt="V06 at left and the opening line on f88v at right">'
                       '<p>Left · V06. A faint stroke may run down to the left below the crossing. '
                       'Right · <a href="../../reading-book/index.html#162/162001004/0">line 1</a>. '
                       'The corresponding tail is clear. The earlier G64 proposal remains possible. '
                       '<a href="v06.md">Review notes</a></p></details>')
    if id == 'V23':
        assert main == ['17610101'] and str(marks[main[0]][-1]['id']) == '176101007'
        if not marks[main[0]][-1]['code']:
            last = symbols[edits[main[0]][-1]]
            prefix = ''.join(m.get('formToken') or m['token'] for m in marks[main[0]][:-1])
            labels += (f'<div class="label"><small>Proposed ending · G75 · unconfirmed</small>'
                       f'<span class="forms">{prefix}<mark>{last}</mark></span></div>'
                       '<details><summary>Compare the tails on V23 and V25</summary>'
                       f'<img class="line" src="data:image/png;base64,{encode(HERE/"v23-ending.png")}" '
                       'alt="Left, V23. Right, V25 on the same folio.">'
                       '<p>Left · V23. The clear long stroke descends from the sign with the high loop. '
                       'A separate tail on the last mark is uncertain. Right · <a href="#V25">V25</a>. '
                       'The last mark has a clearer right descent. <a href="v23.md">Review notes</a></p></details>')
    extra = ''.join(reading(s,[w],'Nearby · likely plant or prose') for w in runs if w not in main)
    def locations(w, label):
        return occurrences.display(w, selected[w], matches[w], label)
    headings = {**titles,'V18':['First run','Second run']}
    links = ''.join(locations(w,headings.get(id,['Elsewhere in MS 408'])[i]) for i,w in enumerate(main))
    extra += ''.join(locations(w,'Other nearby writing') for w in runs if w not in main)
    if id=='V44':
        assert main==['18210101']
        extra = ('<p>Separate marks in the lower blue band · 410 970 660 1160. '
                 'These could be writing or pigment. The plant stem beside the upper band '
                 'also makes F234 a possible referent for the name. '
                 '<a href="../../../HYPOTHESES.md#ranked-assumptions">See L9</a>.</p>'
                 +photo(s,[410,970,660,1160],'Lower blue band, scan 182','line'))
    detail = ''.join(description(w) for w in runs)
    src = sources[s]
    assert src['yale_original_url'] == v['yale']
    tag = dict(inside='Inside',beside='Outside · uncertain',none='No clear label',assigned='Assigned name')[status]
    complete = ' complete' if id in ('V19','V42','V43') else ''
    if plants.pairs.keys() & set(v["drawings"].split()):
        complete += " linked"
    plant_class, comparisons = plant_words.section(v, main, plant_hits, matches, photo)
    if id == 'V24':
        links = ('<details><summary>Visual book · search using only the first three groups</summary>'
                 + book_reading + comparisons.replace('id="words-V24"', 'id="original-words-V24"')
                 + links + '</details>')
        comparisons = v24_comparisons()
    if id == 'V22':
        working = [hit for hit in matches[main[0]][2]['whole'] if hit[-1].split()[0] == 'G75']
        assert [hit[4] for hit in working] == [101013022]
        links = ('<details><summary>Visual book · other possibilities with the first sign open</summary>'
                 + book_reading + links + '</details>')
    if id == 'V26':
        count = sum(map(len, v26_trials.values()))
        comparisons, links = (
            f'<p>Whole matches for the two six-sign proposals in the surviving text · {count}</p>'
            '<details><summary>Visual book · five indexed positions and their search results</summary>'
            + book_reading + comparisons + links + '</details>', '')
    return f"""<article id="{id}" class="{status}{complete}{plant_class}">
    <header><a href="#{id}">{id}</a> <span>{v['folio']}</span><b>{tag}</b></header>
    <h2>{title}</h2><section>{photo(s,bounds,id+' · '+title,'pot')}
    <div class="right">{labels}<p>{note}</p></div></section>{comparisons}{plants.panel(v)}{links}
    <details><summary>View in context &amp; check the ink</summary>
    {context(s,bounds)}{extra}
    <p>Scan {s} · {v['folio']} · drawing {' '.join(map(str,bounds))}<br>
    <a href="{v['local_file']}">Local TIFF</a> · <a href="{v['yale']}">Yale {src['image_id']}</a> ·
    <a href="../../grounding/sources.tsv">Source register</a></p>{detail}</details></article>"""


enclosed = [w for w,r in selected.items() if r['site']=='enclosed']
full = [w for w in enclosed if all(m['code'] and not m['tentative'] for m in marks[w])]
assert len(enclosed)==19 and full==['17510101','18110801','18111501','18111601']
print(len(enclosed),'enclosed lines,',len(full),'fully classified')
css = (A/'font/forms.css').read_text().replace('MS408Forms.ttf','data:font/ttf;base64,'+encode(A/'font/MS408Forms.ttf'))
body = '\n'.join(article(v) for v in objects)
page = (HERE/'template.html').read_text().replace('/*FONT*/',css).replace('<!--CARDS-->',body)
page = page.replace('<!--OVERLAPS-->', overlaps.render(
    primary, marks, matches, enclosed, symbols, edits, v26_trials))
(HERE/'index.html').write_text(page)

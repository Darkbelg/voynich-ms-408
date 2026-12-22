"""Publish the 41 lines of f114v with original gaps and all 1,653 index numbers."""
import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIEW = HERE.parent
VISUAL = VIEW.parent / 'dictionary/10-review/visual'


def load(name, prefix, suffix=';'):
    text = (VIEW / name).read_text().strip()
    assert text.startswith(prefix) and text.endswith(suffix)
    return json.loads(text[len(prefix):-len(suffix)])


book = load('book.js', 'const book=')
page = book['pages'][201]
assert (page['label'], page['width'], page['height']) == ('114v', 2671, 3697)
photo = VIEW.parents[1] / page['source']
assert hashlib.sha256(photo.read_bytes()).hexdigest() == 'd7b5c4b0ab636437f6ad4f9647e858dc2e0e4cbf7df7cdc14d353c79eecad18e'
records = {r[0]:r for r in load('data/202.js','receive(202,',');')}
guides = load('parts.js','const group13=')
feet = dict(page['joined'])
with (HERE / 'decisions.tsv').open() as f:
    decisions = {int(r['ink']):r for r in csv.DictReader(f, delimiter='\t')}
with (VISUAL / 'symbols/words.tsv').open() as f:
    source = [r for r in csv.DictReader(f, delimiter='\t') if r['scan']=='202' and int(r['segment']) <= 41]

lines, runs, gap = {}, [], 'end'
original = records.copy()
key = book['key'] | page['extraKey']
for row in source:
    word = int(row['word'])
    num = int(row['segment'])
    if num not in lines:
        assert gap == 'end'
        gap = 'start'
        lines[num] = []
    assert row['before'] == gap
    gap = row['after']
    earlier, reading, notes = [], [], []
    for ink in map(int, row['ink'].split()):
        _, run, group, token, *_ = records.pop(ink)
        assert run == word
        if group == 'Group 13':
            token = '✦' + '▼' * (len(guides[str(ink)])-2) + '▷'
        earlier.append(token)
        if ink in feet.values():
            continue
        if ink in decisions:
            decision = decisions.pop(ink)
            assert decision['previous'] == token
            local = page['localGroups'].get(str(ink))
            if str(ink) in page['details']:
                pieces = page['details'][str(ink)]
                label = ' + '.join(book['codes'][g] for g,*_ in pieces)
                token = ''.join('['+key[g]+']' if flag else key[g] for g,flag,*_ in pieces).replace('][','')
            elif str(ink) in page['local13']:
                label = 'G13'
                token = '✦' + '▼'*(len(page['local13'][str(ink)])-2) + '▷'
            else:
                label = book['codes'][local] if local else page['inkNotes'][str(ink)]
                token = key[local] if local else '?'
                if ink in page['tentative']:
                    token = '[' + token + ']'
            assert decision['reading'] == token and decision['foot'] == str(feet.get(ink, ''))
            notes.append(f"{ink} · {label} · {decision['note']}")
        reading.append(token)
    if word == 20200110:
        notes.append('The index counts three slants. Counting the first with the preceding bowl leaves two independent slants.')
    text = ''.join(reading)
    lines[num].append(text + ('·' if gap.startswith('possible') else ''))
    runs.append([num, word, text, row['before'], gap, row['box'], row['ink'],
                 ''.join(earlier), row['status'], ' '.join(notes)])
assert not decisions and not records and len(runs)==358 and len(lines)==41 and gap=='end'
assert runs[3][2]=='◆▲★✦□◈' and runs[4][2]=='△◆●?[✚]' and runs[5][2]=='[★]◆●★✚'
assert runs[7][2]=='▲■★✦★✚' and runs[8][2]=='◇▲■●★✦◈'
# The original guides at readings/202.txt line 8, narrowed at the long shaft.
crossings = {20200107: dict(ink=202001032, whole=[1646,189,1737,279],
                            tall=[1646,189,1737,278], bar=[1661,259,1729,279],
                            shaft=[1689,237,1701], label='◤ G6', part='△ G7')}
# Keep the original paired-stem guides, except the reviewed single stem on line 11.
source_text = (VISUAL/'readings/202.txt').read_text()
boxes = {tuple(r[5:9]):r[:2] for r in original.values()}
for spec in re.findall(r'\+4:([0-9,/]+)',source_text):
    whole,tall,bar = [list(map(int, rect.split(','))) for rect in spec.split('/')]
    ink, word = boxes[tuple(whole)]
    if ink != 202011025:
        assert word not in crossings
        crossings[word] = dict(ink=ink,whole=whole,tall=tall,bar=bar,label='◣ G4',part='■ G3')
crossings[20201403] = dict(ink=202014011,whole=[949,1058,1013,1125],tall=[965,1058,1007,1125],
                           bar=[949,1096,1013,1125],label='◣ G4',part='■ G3')
crossings[20202907] = dict(ink=202029033,whole=[1823,2092,1922,2171],tall=[1823,2092,1919,2171],
                           bar=original[202029034][5:9],shaft=[1874,2145,1887],label='◤ G6',part='△ G7')
assert len(crossings)==19
with (HERE / 'runs.tsv').open('w') as f:
    out = csv.writer(f, delimiter='\t', lineterminator='\n')
    out.writerow('line run reading before after box ink earlier earlier_status note'.split())
    out.writerows(runs)
with (HERE / 'lines.js').open('w') as f:
    f.write('const runs = [\n')
    for num, word, text, _, after, box, ids, raw, status, note in runs:
        fields = [num, word, text, after, list(map(int, box.split())), ids, raw, status, note]
        f.write(json.dumps(fields, ensure_ascii=False)+',\n')
    f.write(']\nconst crossings = '+json.dumps(crossings, ensure_ascii=False)+'\n')
(HERE / 'transcription.txt').write_text(''.join(f"{n:02d}  {' '.join(line)}\n" for n,line in lines.items()))
print(len(lines), 'lines,', len(runs),'runs,', len(original),'ink numbers')

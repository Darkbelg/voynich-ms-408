"""Index DALME's Roux entries in document order, with an explicit comparison sample."""
import argparse
import csv
import io
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Inclusive starting line numbers in ../transcriptions.txt. Descriptive, not headings.
SECTIONS = {
    5: 'materials and mixed goods', 166: 'plasters, conserves and syrups',
    200: 'named remedies and sweet goods', 268: 'ointments', 279: 'other goods and remedies',
    303: 'waters and other goods', 363: 'oils', 384: 'wax and other goods',
    392: 'containers and equipment', 510: 'stones and other materials',
    527: 'troches and other goods', 544: 'pills', 558: 'powders',
    589: 'books', 607: 'Metridat materials', 609: 'furnishings and vessels',
}
# Restrict form comparisons to explicit first words. Keep the original in description.
FORMS = {
    'plaster': 'emplastrum', 'conserve': 'conserva', 'syrup': 'cyropus cyrupus ycirop cyrop',
    'ointment': 'unguent unnguant', 'water': 'aqua', 'oil': 'oly', 'pill': 'pillule',
    'powder': 'pulvis pulveris', 'troche': 'trocicy trocici troci', 'seed': 'semen',
    'stone': 'lapis', 'root': 'radices radicis', 'flower': 'flor',
}
HEAD = {word: form for form, words in FORMS.items() for word in words.split()}
NOTES = {
    '1v.29': 'leaf count', '2r.27': 'unclear lapse', '3r.30': 'container with multiple seeds',
    '3v.1': 'added civadies II, struck weight fields', '3v.13': 'second leader and repeated quin',
    '4r.11': 'unusual llw in edition', '5r.5': 'torch count',
    '6r.14': 'no qualifier, no amount, no drawn leader', '7v.32': 'unclear salatier',
    '10r.9': 'materials without honey, physical form open',
}
START = re.compile(r'^((?:[xo+] )?(?:Plus|Plu|Plua|Premierament|Per)) (.*)$')


def entries():
    grouped = []
    for number, line in enumerate((HERE.parent / 'transcriptions.txt').read_text().splitlines(), 1):
        if not (5 <= number <= 613) or 594 <= number <= 598:
            continue
        location, raw = line.split('\t', 1)
        if '<mute>' in raw:
            continue
        text = raw.replace('<g ref="00BD" />', '½')
        text = re.sub(r'<supplied [^>]+>0</supplied>', '[0]', text)
        text = re.sub(r'<metamark [^>]+/>', '|', text)
        text = ' '.join(re.sub('<[^>]+>', '', text).split())
        start = START.match(text)
        if start:
            grouped.append([number, location, location, *start.groups()])
        else:
            assert number in {393,395,401,410,411,431,445,447,448,466,468,470,472,474,
                              476,478,482,484,492,495,497,506,507,590,592,593,600,602,604,
                              606,608,610}, line
            grouped[-1][2] = location
            grouped[-1][4] += ' ' + text
    for n, loc, end, opening, text in grouped:
        section = SECTIONS[max(i for i in SECTIONS if i <= n)]
        label, leader, field = map(str.strip, text.partition('|'))
        sample = (n <= 391 or 510 <= n <= 588) and leader and loc not in ('3v.1', '6r.14')
        form = HEAD.get(label.split()[0], '') if sample else ''
        yield dict(line=n, start=loc, end=end, section=section, opening=opening,
                   description=label, after_leader=field, note=NOTES.get(loc, ''),
                   sample=int(bool(sample)), head_group=form)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    rows = list(entries())
    sample = [r for r in rows if r['sample']]
    names = Counter(r['description'] for r in sample)
    matches = defaultdict(dict)
    for r in sample:
        form = r['head_group']
        if form in ('water', 'oil', 'conserve', 'syrup'):
            term = r['description'].split(' ', 1)[1]
            matches[term].setdefault(form, []).append(r['start'])
    for row in rows:
        row['label_count'] = names[row['description']] if row['sample'] else ''
    data = io.StringIO()
    table = csv.DictWriter(data, fieldnames=rows[0], delimiter='\t', lineterminator='\n')
    table.writeheader()
    table.writerows(rows)
    out = HERE / 'entries.tsv'
    if args.check:
        if out.read_text() != data.getvalue():
            raise SystemExit('entries.tsv is out of date')
    else:
        out.write_text(data.getvalue())
    print('Entries', len(rows), 'sample', len(sample), 'labels', len(names),
          'frequency distribution', Counter(names.values()))
    print('Sections', Counter(r['section'] for r in rows))
    print('Explicit heads', Counter(r['head_group'] for r in sample))
    print('Repeated descriptions', {k: v for k, v in names.items() if v > 1})
    for form in ('water', 'oil', 'conserve', 'syrup'):
        labels = [r['description'] for r in sample if r['head_group'] == form]
        print(form, len(labels), 'entries,', len(set(labels)), 'distinct descriptions')
    fields = Counter((r['description'], r['after_leader']) for r in sample)
    print('Repeated descriptions with matching quantity fields',
          {pair: n for pair, n in fields.items() if n > 1})
    print('Shared qualifiers', {k: v for k, v in matches.items() if len(v) > 1})
    print('Dram fields', Counter(r['section'] for r in sample if 'dragme' in r['after_leader']))


if __name__ == '__main__':
    main()

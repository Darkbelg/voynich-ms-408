"""Count exact forms in the two paragraphs of PAL M106 §54. Standard library only."""
import csv
import hashlib
import re
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'sky/aldebaran-medieval/calendar/originals/harley-text.html'
SIGNS = 'ariete tauro geminis cancro leone virgine libra scorpione sagittario capricorno aquario piscibus'.split()
KEEP = set(SIGNS) - {'capricorno', 'aquario'}
CYCLES = ['advice', 'body']


def extract():
    raw = SOURCE.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '7775306033697a57e1b8c9b3714a4c203ed343d16228a0b5f203afb135fd940b'
    lines = raw.decode().splitlines()
    assert 'id="I.54"' in lines[315] and 'id="I.55"' in lines[318]
    result = {}
    for cycle, html in zip(CYCLES, lines[316:318]):
        p = ElementTree.fromstring(html)
        # All notes and page anchors are direct children here. Preserve text after them.
        assert len(p.findall('.//*[@class="note"]')) == len(p.findall('./*[@class="note"]'))
        latin = p.text + ''.join(('' if child.get('class') in ('note', 'pagina')
                                  else ''.join(child.itertext())) + (child.tail or '') for child in p)
        entries = {}
        for sentence in re.split(r'(?<=\.)\s+', latin):
            words = re.findall('[a-z]+', sentence.lower())
            names = set(words).intersection(SIGNS)
            if names:
                assert len(names) == 1
                sign, = names
                assert sign not in entries and words[words.index(sign)-1] == 'in'
                entries[sign] = Counter()
            else:
                assert sentence.startswith('Si iugula') and sign == 'tauro'
            entries[sign].update(words)
            entries[sign].update(a + ' ' + b for a, b in zip(words, words[1:]))
        assert list(entries) == [s for s in SIGNS if cycle == 'body' or s not in ('geminis', 'libra')]
        result[cycle] = entries
    return result


def tabulate(entries, subset):
    terms = {}
    for sign, counter in entries.items():
        if sign in subset:
            for term, freq in counter.items():
                terms.setdefault(term, {})[sign] = freq
    return terms


def main():
    data = extract()
    with (HERE / 'calibration.tsv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(['scope', 'cycle', 'html_line', 'entries', 'n_words', 'expression',
                         'sign_count', 'occurrences', 'counts_by_sign'])
        for scope, subset in [('full', SIGNS), ('ten', KEEP)]:
            tables = {}
            for line, (cycle, entries) in enumerate(data.items(), 317):
                count = len(set(entries).intersection(subset))
                terms = tables[cycle] = tabulate(entries, subset)
                for n in (1, 2):
                    group = [k for k in terms if len(k.split()) == n]
                    print(scope, cycle, count, n, 'words per expression, types by sign count',
                          sorted(Counter(len(terms[k]) for k in group).items()))
                    for key in sorted(group, key=lambda x: (-len(terms[x]), x)):
                        hits = terms[key]
                        writer.writerow([scope, cycle, line, count, n, key, len(hits), sum(hits.values()),
                                         ' '.join(f'{s}={v}' for s, v in hits.items())])
            # Which expressions identify only one entry per cycle, and do the signs agree?
            a, b = tables.values()
            for term in sorted(a.keys() & b.keys()):
                if len(a[term]) == len(b[term]) == 1:
                    print('unique pair', term, *a[term], *b[term])


if __name__ == '__main__':
    main()

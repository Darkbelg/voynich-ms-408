"""Check historical units against CELT HTML. The old pilot stays reproducible."""
from collections import Counter
import csv
import hashlib
import html
from html.parser import HTMLParser
import re

from pilot import ROOT, TEXTS, paragraphs

SIGNS = '℥ʒ℈'
EXPECTED = {'materia-irish': (16, 11, 2), 'rosa-irish': (43, 38, 1)}


class Units(HTMLParser):
    """Keep the original source line and each sign, including repeated signs."""
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.events = []

    def handle_charref(self, name):
        self.handle_data(html.unescape('&#' + name + ';'))

    def handle_entityref(self, name):
        self.handle_data(html.unescape('&' + name + ';'))

    def handle_data(self, data):
        for offset, line in enumerate(data.split('\n')):
            self.events.extend((self.getpos()[0] + offset, c) for c in line if c in SIGNS)


def original(key):
    path, first, last = TEXTS[key]
    with (ROOT / 'sources.tsv').open() as f:
        record = next(r for r in csv.DictReader(f, delimiter='\t')
                      if (ROOT / r['path']).resolve() == path.resolve())
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == record['sha256']
    body = '\n'.join(raw.decode('latin-1').splitlines()[first-1:last])
    parser = Units()
    parser.feed(body)
    parser.close()
    return body, [(first+i-1, sign) for i, sign in parser.events]


def check(key, tokens):
    """Pass (original HTML line, token) pairs before any filtering or pooling."""
    expected = original(key)[1]
    observed = [(line, s) for line, word in tokens for s in word if s in SIGNS]
    if observed != expected:
        raise ValueError(f'{key}: expected {len(expected)} signs by line and order, '
                         f'got {len(observed)}. Check the first differing line.')


if __name__ == '__main__':
    for key, counts in EXPECTED.items():
        body, events = original(key)
        counter = Counter(s for _, s in events)
        assert tuple(counter[s] for s in SIGNS) == counts
        first = TEXTS[key][1]
        # Independent check on numeric HTML references in the archived bodies.
        check(key, ((i, html.unescape(s)) for i, line in enumerate(body.splitlines(), first)
                    for s in re.findall(r'&#x[\da-fA-F]+;', line)))
        old = Counter(c for _, words in paragraphs(*TEXTS[key]) for w in words
                      for c in w if c in SIGNS)
        assert old['℥'] == 0
        print(key, 'edition', dict(counter), 'legacy pilot', dict(old))
        if key == 'materia-irish':
            assert ''.join(s for line, s in events if line == 1163) == '℥℥ʒ℥'

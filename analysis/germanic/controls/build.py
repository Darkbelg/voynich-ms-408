"""Reproduce the controls offline with Python 3 and Poppler pdftotext."""
import csv
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
ORIG = ROOT / 'originals'


def bergamo():
    pdf = subprocess.check_output(['pdftotext', '-layout', '-f', '13', '-l', '36',
                                   str(ORIG / 'lemme.pdf'), '-']).decode()
    lines = []
    for i, page in enumerate(pdf.split('\f')[:-1]):
        main = page.replace('\ufeff', '').splitlines()[2:]
        if not i:
            main = main[next(j for j, s in enumerate(main) if '|66r|' in s):]
        for s in main:
            if s and not s.startswith('  '):  # flush-left footnotes
                break
            if s.strip():
                lines.append(s.strip())
    body = re.sub(r'\|\d+[rv]\|', '', '\n'.join(lines))
    assert [int(n) for n in re.findall(r'\|(\d+)\|', body)] == list(range(1,113))
    # Superscripts collapse onto text. Note 88 immediately precedes the figure 2.
    body = body.replace('onça.882.', 'onça.88 2.').replace('de.100.', 'de.HUNDRED.')
    body, count = re.subn(r'(?<![\d|])(?:4[89]|[5-9]\d|1[0-5]\d|16[0-8])(?![\d|])', '', body)
    assert count == 121
    body = body.replace('de.HUNDRED.', 'de.100.').replace('onça. 2.', 'onça.2.')
    body = body.replace('-\n', '')
    # Unhyphenated wraps after a parenthesized expansion, checked individually.
    for left, right in [('sego(n)','do'), ('i(n)','sieme'), ('q(ue)','l '), ('se(m)','pre'),
                        ('i(n)','vedriado'), ('arge(n)','to'), ('contene(n)','te'),
                        ('o(n)','gue(n)to'), ('terme(n)','tilla'), ('q(ue)','sto')]:
        body = body.replace(left + '\n' + right, left + right)
    return re.split(r'\|\d+\|', body)


def atliteg(name, count):
    text = (ORIG / (name + '.html')).read_text().splitlines()[266]
    body = text[text.index('<div class="ricetta">'):]
    body = re.sub(r'<span class="pagina"[^>]*>.*?</span>', '', body)
    paragraphs = re.findall(r'<p>(.*?)</p>', body)
    assert len(paragraphs) == count
    for p in paragraphs:
        plain = unescape(re.sub(r'<[^>]+>', '', p))
        yield re.sub(r'^[\s.]*(?:\d+\s+)+', '', plain)


def menagier():
    text = (ORIG / 'menagier.txt').read_text()
    start = text.index('Or convient maintenant monstrer des appareils')
    end = text.index('HIC FINIT[1358]', start)
    body = re.sub(r'\[\d+\]', '', text[start:end]).replace('_', '').replace('--', ' ')
    body = re.sub(r'\[Illustration: un\s+symbol\]\s*\([^)]*\?\)', '', body)
    body = body.replace('[un croix]', '')
    assert '[Illustration' not in body
    return body.split('\n\n')


def isidore():
    lines = (ORIG / 'isidore17.html').read_bytes().decode('latin1').split('\n')[14:227]
    for line in lines:
        # Non-ASCII sigla in this file are corrupt. Keep the letters between them.
        line = re.sub(r'[\x8a\xfd\xdd]', ' ', line)
        line = re.sub(r'^\w+\. [A-Z ]+\. ', '', line)
        for part in re.split(r'\[\d+\]', line):
            yield unescape(re.sub('<[^>]+>', '', part))


def emit(key, language, work, genre, layer, paragraphs):
    out = ROOT / 'data' / (key + '.txt')
    lines = []
    for p in paragraphs:
        words = [w.strip('.,:;!?«»“”–—') for w in p.split()]
        line = ' '.join(w for w in words if any(c.isalnum() for c in w))
        if line:
            lines.append(line)
    text = '\n'.join(lines)+'\n'
    assert len(text.split()) >= 5000
    print(key, len(lines), len(text.split()))
    out.write_text(text)
    return key, language, work, genre, layer, str(out.relative_to(ROOT))


if __name__ == '__main__':
    with (ROOT / 'sources.tsv').open() as f:
        for record in csv.DictReader(f, delimiter='\t'):
            if record['path']:
                assert sha256((ROOT / record['path']).read_bytes()).hexdigest() == record['sha256']
    rows = [
        emit('gcbergamo', 'Venetian', 'Bergamo MA 400 (15th c.)', 'medical', 'marked', bergamo()),
        emit('gccuoco', 'Venetian', 'Libro per cuoco (late 15th c.)', 'culinary', 'editorial', atliteg('cuoco',136)),
        emit('gccoquina', 'Latin', 'Liber de coquina O (1461–65)', 'culinary', 'editorial', atliteg('coquina',168)),
        emit('gcmenagier', 'Middle French', 'Ménagier de Paris II.5 (c. 1393)', 'culinary', 'editorial', menagier()),
        emit('gcisidore', 'Latin', 'Isidore XVII (early, 7th c.)', 'natural history', 'editorial', isidore()),
    ]
    with (ROOT / 'works.tsv').open('w') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['id','language','work','genre','layer','source'])
        writer.writerows(rows)

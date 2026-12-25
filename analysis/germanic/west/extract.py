"""Rebuild six controls offline. Python 3.9+ standard library."""
import csv
import hashlib
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

BASE = Path(__file__).resolve().parent
ORIG = BASE / 'originals'
REN = 'CorAXML_1.1.zip'
DUTCH = [
    ('herbarijs', '_her008lvan01', 'Herbarijs', 'herbal', 'p', 'Anonymous, ed. L. J. Vandewiele 1965'),
    ('yperman', 'yper003medi02', 'Johan Yperman, Medicina', 'medicine', 'p', 'Johan Yperman, ed. L. Elaut 1972'),
    ('bloeme', 'maer002dern02', 'Jacob van Maerlant, Der naturen bloeme', 'natural history verse', 'l', 'Jacob van Maerlant, ed. M. Gysseling 1981'),
]
GERMAN = [
    ('abdinghof', 'trans', 'ArznB_Abdingh..xml', 'M101 Abdinghofer Arzneibuch', 'herbal medicine'),
    ('engelhus', 'anno', 'Engelh._Chr._1435.xml', 'M89 Engelhus, Chronica nova', 'chronicle'),
    ('sudheim', 'anno', 'Lud._Sudh._Hs._Ms.xml', 'M59 Ludolf von Sudheim, Reisebericht', 'travel'),
]
CODES = {k: chr(0xE100+i) for i,k in enumerate('RALE')}
BRACE = re.compile(r'\{([RALE])_([^}]*)\}')


def write(name, rows):
    with (BASE / name).open('w', encoding='utf8', newline='') as f:
        csv.writer(f, delimiter='\t', lineterminator='\n').writerows(rows)


def sources():
    files = [(REN, 'ReN-Team, Universität Hamburg', 'ReN v1.1', 'https://www.fdr.uni-hamburg.de/record/9195/files/CorAXML_1.1.zip?download=1'),
             ('ren.json', 'ReN-Team, Universität Hamburg', 'ReN v1.1', 'https://www.fdr.uni-hamburg.de/api/records/9195')]
    for _, key, _, _, _, credit in DUTCH:
        for ext, url in [('xml', f'https://www.dbnl.org/nieuws/xml.php?id={key}'),
                         ('html', f'https://www.dbnl.org/tekst/{key}_01/colofon.php')]:
            files.append((key+'_01.'+ext, 'DBNL, '+credit, key+'_01', url))
    ledger = [['path','credit','version','url','retrieved_utc','sha256']]
    for name, credit, version, url in files:
        p = ORIG / name
        ledger.append([p.relative_to(BASE), credit, version, url, '2026-12-23', hashlib.sha256(p.read_bytes()).hexdigest()])
    return ledger


def words(s):
    return [w for w in s.split() if any(c.isalnum() or c=='&' for c in w)]


def marked(raw, utf):
    if '{' not in raw:
        return utf
    # Match the corpus UTF representation before replacing the supplied letters.
    cleaned = re.sub(r'^\*[A-Z]+_|^\\FU_', '', raw).strip('*\\')
    for s in [re.sub('ǂ[^ǂ]*ǂ', '', cleaned), cleaned]:
        s = s.translate(str.maketrans('', '', '#§ǂ[]'))
        if BRACE.sub(r'\2', s) == utf:
            return BRACE.sub(lambda m: CODES[m[1]], s)
    raise ValueError((raw,utf))


def cora(root, key):
    dipl = list(root.iter('dipl'))
    row = {}
    i = 0
    lines = list(root.iter('line'))
    for j,line in enumerate(lines):
        span = line.get('range').split('..')
        assert span[0] == dipl[i].get('id')
        while True:
            ident = dipl[i].get('id')
            row[ident] = j
            i += 1
            if ident == span[-1]:
                break
    assert i == len(dipl)
    out = {kind: [[] for _ in lines] for kind in ('expanded','marked','editorial')}
    lookup = [['line','id','trans','utf','marked_codepoints']]
    for t in root.iter('token'):
        ds = t.findall('dipl')
        ms = t.findall('mod')
        assert ''.join(x.get('trans') for x in ds) == ''.join(x.get('trans') for x in ms)
        indices = []
        for d in ds:
            j = row[d.get('id')]
            raw, utf = d.get('trans'), d.get('utf')
            indices.extend([j]*len(raw))
            alt = marked(raw, utf)
            if words(utf):
                assert len(words(utf))==1 and not any(c.isspace() for c in utf)
                out['expanded'][j].append(utf)
                out['marked'][j].append(alt)
            lookup.append([lines[j].get('id'),d.get('id'),raw,utf,' '.join('U+%04X'%ord(c) for c in alt if c in CODES.values())])
        start = 0
        for m in ms:
            out['editorial'][indices[start]].extend(words(m.get('utf')))
            start += len(m.get('trans'))
    write(key+'_dipl.tsv', lookup)
    return out


def main():
    checks = sources()
    ledger = BASE/'sources.tsv'
    if ledger.exists():
        with ledger.open(encoding='utf8') as f:
            assert list(csv.reader(f, delimiter='\t')) == [list(map(str,r)) for r in checks]
    else:
        write('sources.tsv',checks)
    write('markers.tsv', [['trans_prefix','codepoint']]+[[k,'U+%04X'%ord(v)] for k,v in CODES.items()])
    works = [['id','language','work','genre','layer','source']]
    def emit(key, language, title, genre, layer, rows):
        ident = 'west_'+key+'_'+layer
        path = 'data/'+ident+'.txt'
        lines = [' '.join(row) for row in rows]
        (BASE/path).write_text('\n'.join(lines)+'\n', encoding='utf8')
        works.append([ident,language,title,genre,layer,path])
        print(ident, len(lines), sum(len(x.split()) for x in lines))
    for key, code, title, genre, tag, _ in DUTCH:
        body = ET.parse(ORIG/(code+'_01.xml')).find('.//body')
        emit(key, 'Middle Dutch', title, genre, 'DBNL', (words(''.join(x.itertext())) for x in body.iter(tag)))
    with zipfile.ZipFile(ORIG/REN) as z:
        for key, group, file, title, genre in GERMAN:
            root = ET.fromstring(z.read(f'CorAXML_1.1/ReN_{group}_2021-01-06/{file}'))
            assert root.get('id') == title.split()[0]
            for label, rows in cora(root, key).items():
                emit(key, 'Middle Low German', title, genre, label, rows)
    write('works.tsv', works)


if __name__ == '__main__':
    main()

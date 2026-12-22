"""Rebuild historical tests for PLANTS 1–12. Run from repository root."""
import csv
import hashlib
import html
import re
import sys
from pathlib import Path
from io import StringIO

here = Path('analysis/translation/history1')
header = 'plant witness locator local url name passage gloss properties qualification prediction'.split()
out, references, texts = [], {}, {}


def rows(path):
    with open(path, encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def source(path, url, author, date, checksum, registry, version=''):
    assert Path(path).is_file()
    if path not in references:
        with open(path,'rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == checksum, path
        references[path] = (url.split('#')[0], author, version, date, checksum, registry)
    return path, url


def add(p, witness, loc, doc, name, passage, gloss, props, qual, test):
    assert all([witness, loc, name, passage, gloss, qual, test])
    assert len(set(props.split('|'))) == len(props.split('|'))
    for i in str(p).split(','):
        out.append([int(i), witness, loc, *doc, name, passage, gloss, props, qual, test])


books = {
    'D': ('BIUSante_pharma_032591', 'Le livre des simples médecines, Ste-Geneviève MS 3113, ed. Dorveaux 1913'),
    'C': ('loperasalernita00camugoog', 'Circa instans and Grant Herbier, excerpts ed. G. Camus 1886'),
    'A': ('alphitaamedicob00mowagoog', 'Alphita, ed. J. L. G. Mowat 1887'),
    'B': ('despedaniosdios00pedagoog', 'Dioscorides, De materia medica, German tr. J. Berendes 1902'),
    'F': ('Dehistoriastirp00Fuch', 'Leonhart Fuchs, De historia stirpium 1542, later comparison'),
    'L': ('hin-wel-all-00000417-001', 'R. Dodoens, A niewe herball, tr. H. Lyte 1578, later comparison'),
    'H': ('mittelalterliche00fisc', 'H. Fischer, Mittelalterliche Pflanzenkunde 1929, retrospective register'),
    'M': ('deviribusherbaru00mace', 'Macer Floridus, De viribus herbarum, ed. L. Choulant 1832'),
    'S': ('deviribusherbaru00mace', 'Spuria Macri, Alga palustris, ed. L. Choulant 1832'),
}
library = Path('analysis/claim-review/sources')
ocr = {}
for k, (base, work) in books.items():
    registry = library / ('SOURCES-commonness-a-02.tsv' if k in 'MS' else 'SOURCES-a-02.tsv')
    item = next(x for x in rows(registry) if x['local_path'].endswith('/' + base + '_djvu.txt'))
    doc = source(item['local_path'], item['url'], item['author_or_institution'],
                 item.get('retrieved') or item['date_retrieved'], item['sha256'], registry)
    texts[k] = (work, doc, Path(doc[0]).read_text().split('\n'))
    ocr[k] = registry


def recipe_source(collection, end):
    d = Path('analysis/recipe-parallels') / collection
    registry = d / 'sources.tsv'
    x = next(r for r in rows(registry) if (r.get('local_path') or r['path']).endswith(end))
    path = (d / (x.get('local_path') or x['path'])).resolve().relative_to(Path.cwd())
    return source(str(path), x.get('original_url') or x['url'], x.get('author_institution') or x['creator'],
                  x['retrieved'], x['sha256'], registry, x.get('version_or_id') or x['version_or_location'])


green = recipe_source('trotula', 'green.pdf')
texts['G'] = ('The Trotula, standardized Latin, ed. Monica H. Green 2001', green,
              Path('analysis/reproductive-tests/05-recipes/derived/green.txt').read_text().split('\n'))
texts['T'] = ('Antidotarium Nicholai, English tr. Monica H. Green 2001', green, texts['G'][2])
texts['W'] = ('German recipes quoted by D. Leidig, Frauenheilkunde, 2004',
              recipe_source('german','LeidigFrauenheilkunde.pdf'),
              Path('analysis/recipe-parallels/german/auxiliary/study.txt').read_text().split('\n'))
reg = Path('analysis/rescan/f3r/sources.tsv')
x = next(r for r in rows(reg) if r['path'].endswith('kon_5083.html'))
kdoc = source(str(reg.parent/x['path']), x['url'], x['creator'],x['retrieved'],x['sha256'],reg,x['version'])
texts['K'] = ('Konrad von Megenberg, Buch der Natur V.83, Bibliotheca Augustana', kdoc,
              [html.unescape(re.sub('<[^>]*>','',s)) for s in Path(kdoc[0]).read_text().split('\n')])

reg = Path('analysis/manuscript-shelf')
obs = {r['ref']:r for r in rows('analysis/shelf-study/evidence.tsv')}
views = {(r['id'],r['view']):r for r in rows(reg/'views.tsv')}
shelf = {r['local']:r for r in rows(reg/'sources.tsv')}
catalogue = {r['id']:r for r in rows(reg/'catalogue.tsv')}
lylye = {r['id']:r for r in rows('analysis/recipe-parallels/english/recipes.tsv')}
s1 = recipe_source('english','ingredients.pdf')


def compact(s):
    return ' '.join(s.split())


def verify(excerpt, original):
    for fragment in excerpt.split('…'):
        assert compact(fragment) in compact(original), (fragment, compact(original)[:130])


for line in (here/'passages.txt').read_text().splitlines():
    if not line or line.startswith('#'):
        continue
    p, key, location, name, passage, gloss, props, qual, test = line.split('~')
    if key in texts:
        work, doc, full = texts[key]
        rng, loc = location.split(' ',1)
        lo, hi = map(int,rng.split('-'))
        verify(passage,'\n'.join(full[lo-1:hi]))
        src = 'OCR' if key in ocr else 'extract'
        if key == 'B':
            passage = 'German translation · ' + passage
        if key == 'T':
            passage = 'English translation · ' + passage
        if key == 'H':
            passage = 'Register · ' + passage
        if key == 'K':
            src = 'HTML'
        loc += f' ({src} L{rng})'
    elif key == 'ms':
        x = obs[location]
        view = views[x['book'],x['view']]
        book = catalogue[x['book']]
        work = f"{book['title']}, {book['shelfmark']} ({book['origin']})"
        path = view['original'].split('#')[0]
        r = shelf[path]
        doc = source(str(reg/path),view['source_url'],r['institution'],r['retrieved_utc'],
                     r['sha256'],reg/'sources.tsv',r['version'])
        loc = f"{location}, {view['label']}, view pixels {x['box']}"
        verify(passage,x['original'])
        qual = f"Shelf reading by {x['observer']}. " + qual
    elif key == 'ly':
        x = lylye[location]
        work = 'Lylye of Medicynes, Oxford Ashmole 1505 via Connelly et al. 2020, Data Set S1'
        doc = s1
        loc = location + ', ' + x['location'].split('Data Set S1, ')[1]
        verify(passage,x['names'])
        passage = 'S1 · ' + passage
        qual = 'Normalized ingredient list. Chapter heading only. ' + qual
    else:
        raise ValueError(key)
    add(p,work,loc,doc,name,passage,gloss,props,qual,test)


def save(filename, fields, data):
    buffer = StringIO()
    writer = csv.writer(buffer, delimiter='\t', lineterminator='\n')
    writer.writerow(fields)
    writer.writerows(data)
    path = here/filename
    if '--check' in sys.argv:
        assert path.read_text()==buffer.getvalue(),path
    else:
        path.write_text(buffer.getvalue())


assert set(r[0] for r in out) == set(range(1,13))
save('evidence.tsv',header,sorted(out,key=lambda r:r[0]))
save('sources.tsv','local url author version retrieved sha256 registry'.split(),
     [[k,*v] for k,v in sorted(references.items())])
print(f'{len(out)} records covering 12 comparisons, {len(references)} source files verified')

# Use all 421 supplement IDs here, including ingredients outside the botanical list.
groups = {}
for r in rows('analysis/recipe-parallels/english/entries.tsv'):
    groups.setdefault(r['chapter_id'], []).append((r['ingredient'],r['pdf_page'],r['row_excluding_headings']))
assert len(groups)==421 and sum(map(len,groups.values())) == 3548
probes = [('floures of borage','floures of violet'),('sedes of whit papaver','sirup of papaver'),
          ('sedes of whit papaver','opium'),('sedes of whit papaver','4 cold sedes'),
          ('papaver','nenifar'),('whit papaver','iusquiamus')]
results=[]
for a,b in probes:
    na=nb=both=ab=ba=0
    locs=[]
    for group, items in groups.items():
        names=[z[0] for z in items]
        na += a in names
        nb += b in names
        if a in names and b in names:
            both+=1
            ab+=(a,b) in zip(names,names[1:])
            ba+=(b,a) in zip(names,names[1:])
            pos=' '.join(f'p{p}r{r}' for term,p,r in items if term in (a,b))
            locs.append(f'{group} ({pos})')
    results.append([a,b,len(groups),na,nb,both,ab,ba,' | '.join(locs)])
save('lylye.tsv','a b ids with_a with_b both adjacent_ab adjacent_ba joint_groups'.split(),results)

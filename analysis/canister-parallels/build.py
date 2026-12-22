"""Rebuild index.html and local Yale views. Needs Python 3 and the vips CLI.

Pair hashes use the folder and 1-based data row. Append new rows to keep
existing links stable. Optional featured.txt lists one hash per line in order.
"""
import csv
from collections import Counter
from hashlib import sha256
from html import escape
from pathlib import Path
from os.path import relpath
from subprocess import run
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[1]
ASSETS = ROOT / 'assets'
REGISTER = ROOT.parent / 'vessel-comparison' / 'canisters.tsv'
HEADER = 'canister kind title date institution reference url image original shared difference assessment'.split()
KINDS = dict(object='Surviving object', manuscript='Manuscript', painting='Painting', print='Print')
GRADES = ['close', 'partial', 'weak']


def local(path):
    path = path.resolve(strict=True)
    if not path.is_file() or PROJECT not in path.parents:
        raise ValueError(f'Expected a file within the project at {path}')
    return quote(relpath(path, ROOT))


def make_view(target, source, operation, *args, options):
    if not target.is_file() or target.stat().st_mtime < max(f.stat().st_mtime for f in (REGISTER, source)):
        run(['vips', operation, source, f'{target}[{options}]', *map(str, args)], check=True)
    return local(target)


def drawings():
    # Keep the co-ordinates of the numbered register, including surrounding marks.
    with (PROJECT / 'index.csv').open() as f:
        yale = {r['order']: r for r in csv.DictReader(f)}
    with REGISTER.open() as f:
        records = {r['canister']: r for r in csv.DictReader(f, delimiter='\t')}
    if list(map(int, records)) != list(range(1, 46)):
        raise ValueError('Check numbering against the register')
    for num, d in records.items():
        page = yale[d['scan']]
        source = (REGISTER.parent / d['local_file']).resolve()
        if source != PROJECT / page['file'] or d['yale'] != page['yale_original_url']:
            raise ValueError(f'Check scan {d["scan"]} against index.csv')
        x, y, right, bottom = (int(d[key]) for key in ('left', 'top', 'right', 'bottom'))
        width, height = int(page['width']), int(page['height'])
        if not (0 <= x < right <= width and 0 <= y < bottom <= height):
            raise ValueError(f'Invalid crop for drawing {num}')
        d['tiff'] = local(source)
        d['detail'] = make_view(ASSETS / f'canister-{num}.webp', source, 'crop',
                                x, y, right-x, bottom-y, options='lossless')
        d['page'] = make_view(ASSETS / f"scan-{d['scan']}.webp", source, 'thumbnail',
                              2400, options='Q=85')
        d['box'] = (f'left:{100*x/width:.3f}%;top:{100*y/height:.3f}%;'
                    f'width:{100*(right-x)/width:.3f}%;height:{100*(bottom-y)/height:.3f}%')
    return records


def comparisons(records):
    for path in sorted(ROOT.glob('*/matches.tsv')):
        folder = path.parent
        references = []
        for file, label in [('README.md', 'Research notes'), ('sources.tsv', 'Sources')]:
            if (folder / file).is_file():
                references.append(f'<a href="{local(folder / file)}">{label}</a>')
            else:
                print(f'Warning: missing {folder.name}/{file}')
        with path.open(encoding='utf-8-sig', newline='') as f:
            table = csv.DictReader(f, delimiter='\t')
            if table.fieldnames != HEADER:
                raise ValueError(f'Check header in {path}')
            for i, row in enumerate(table, 1):
                if (None in row or not all(v and v.strip() for v in row.values())
                        or row['canister'] not in records or row['assessment'] not in GRADES
                        or row['kind'] not in KINDS or urlsplit(row['url']).scheme != 'https'):
                    raise ValueError(f'Check row {i+1} of {path}')
                row['id'] = f'{folder.name}-{i}'
                for field in ('image', 'original'):
                    row[field] = local(folder / row[field])
                # Preserve the cited PDF page when the offline copy has the same name.
                source = urlsplit(row['url'])
                if (source.fragment.startswith('page=') and source.path.lower().endswith('.pdf')
                        and Path(source.path).name == Path(row['original']).name):
                    row['original'] += '#' + source.fragment
                yield {k: escape(v) for k, v in row.items()} | {'links': ''.join(references)}


def photo(src, alt, label, box=''):
    return f'''<a href="{src}" class="zoom" data-box="{box}" data-title="{alt}">{label}</a>'''


def thumbnail(d, count):
    name = f"Canister {d['canister']} · {d['panel']}"
    size = f'{count} pair' + ('s' if count != 1 else '')
    detail = photo(d['detail'], name, f"""<img loading="lazy" src="{d['detail']}" alt="{name}">""")
    page = photo(d['page'], name, 'Page', d['box'])
    browse = f"""<button type="button" data-pick="{d['canister']}" class="js">{size}</button>""" if count else ''
    return f'''<figure>{detail}<figcaption><b>№ {d["canister"]}</b> {d["panel"]}<br>
    {page} · <a href="{d["tiff"]}">TIFF</a> · <a href="{d["yale"]}">Yale ↗</a><br>{browse}</figcaption></figure>'''


def plate(src, alt):
    return photo(src, alt, f'<img src="{src}" loading="lazy" alt="{alt}">')


def jars_1501(matches):
    """Keep the two collection records and their separate comparisons together."""
    philadelphia = next((m for m in matches if m['id'] == 'ceramics-2' and '2011-186-2' in m['reference']), None)
    rotterdam = next((m for m in matches if 'boijmans.nl' in m['url'] and '13175' in m['url']), None)
    if not (philadelphia and rotterdam):
        return ''
    # Trim only the studio margins for this comparison. The main entry retains
    # the complete image that was distributed for independent review.
    closeup = make_view(ASSETS / 'rotterdam.webp', ROOT / rotterdam['original'], 'crop',
                        130, 210, 640, 958, options='lossless')
    figures = []
    for m in (philadelphia, rotterdam):
        m['special'] = '<a class="special" href="#jars-1501">Compare both 1501 jars →</a>'
        figures.append(f'''
        <figure>
          {plate(closeup if m is rotterdam else m['image'], m['title'])}
          <figcaption>
            <strong>{m['title']}</strong><span>{m['date']} · {m['institution']}</span>
            <span>{m['reference']}{' · x130–770 y210–1168' if m is rotterdam else ''}</span>
            <nav><a href="#{m['id']}">Compare with canister {m['canister']}</a>
              <a href="{m['original']}">Local source</a><a href="{m['url']}">Source ↗</a></nav>
          </figcaption>
        </figure>''')
    return f'''
    <section id="jars-1501">
      <a class="back" href="#top">Back to gallery ↑</a>
      <div class="overline">Philadelphia · Rotterdam</div>
      <h2>Two jars from 1501</h2>
      <p>Compare the rim, shoulders and position of the writing. The photographs are scaled separately.</p>
      <div class="images">{''.join(figures)}</div>
    </section>'''


def images(m, d):
    name = f"Canister {d['canister']} · {d['panel']}"
    return f'''  <div class="images">
    <figure>
      {plate(d['detail'], name)}
      <figcaption><strong>{name}</strong>
        <span>MS 408 · Yale, scan {d['scan']}</span>
        <span>x{d['left']}–{d['right']} &nbsp; y{d['top']}–{d['bottom']}</span>
        <nav>{photo(d['page'], name, 'Full page', d['box'])}
          <a href="{d['tiff']}">TIFF</a><a href="{d['yale']}">Yale ↗</a></nav>
      </figcaption>
    </figure>
    <figure>
      {plate(m['image'], m['title'])}
      <figcaption><strong>{m['institution']}</strong>
        <span>{m['reference']}</span>
        <nav><a href="{m['original']}">Local source</a><a href="{m['url']}">Source ↗</a></nav>
      </figcaption>
    </figure>
  </div>
'''


def reviews(records, matches):
    path = ROOT / 'review.tsv'
    if not path.is_file():
        return {}, ''
    def choice(m, num):
        if num == '0':
            return 'none'
        suffix = '' if num == m['canister'] else f'-v{num}'
        return f"""<a href="#{m['id']}{suffix}">№ {num}</a>"""
    method = 'First choices'
    if (ROOT / 'README.md').exists():
        method = '<a href="README.md#independent-check">First choices</a>'
    else:
        print('Warning: missing README.md for independent check')
    checks = {}
    alternatives = []
    by_id = {m['id']: m for m in matches}
    with path.open(encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            key = row['comparison']
            if key not in by_id or key in checks:
                raise ValueError(f'Check comparison {key} in review.tsv')
            m = by_id[key]
            a, b = row['first_A'], row['first_B']
            if row.get('proposed', m['canister']) != m['canister']:
                raise ValueError(f'Check proposed drawing for {key} in review.tsv')
            note = ''
            if row.get('image'):
                viewed = ROOT / row['image']
                src = local(viewed)
                if row.get('sha256') and sha256(viewed.read_bytes()).hexdigest() != row['sha256']:
                    raise ValueError(f'Review image changed for {key}')
                if src != m['image']:
                    note = '<br>Readers saw the ' + photo(src, m['title'], 'wider view') + '.'
                    m = m | {'image': src}
            checks[key] = (f'<div class="reviews">{method} · Reader A {choice(m, a)}'
                           f' · Reader B {choice(m, b)}{note}</div>')
            for num in dict.fromkeys((a, b)):
                if num in ('0', m['canister']):
                    continue
                who = 'Both readers' if a == b else 'Reader A' if num == a else 'Reader B'
                alternatives.append(f'''
                <section id="{key}-v{num}" class="alternative">
                  <a class="back" href="#{key}">Original comparison · Canister {m['canister']} ↑</a>
                  <div class="overline">{who} chose canister {num} · Unrated</div>
                  <h2>{m['title']}</h2><div class="date">{m['date']}</div>
                  {images(m, records[num])}
                  {checks[key]}
                </section>''')
    if missing := by_id.keys() - checks.keys():
        print(f'Warning: comparisons without reviews {sorted(missing)}')
    return checks, ''.join(alternatives)


def article(m, d, matches, review):
    links = [f"""<li><a href="#{r['id']}">{r['title']}</a></li>""" for r in matches
             if r['canister'] == d['canister'] and r is not m]
    related = (f'''<details><summary>More for canister {d["canister"]} ({len(links)})</summary>
                 <ul>{"".join(links)}</ul></details>''' if links else '')
    return f'''
<article id="{m['id']}" data-kind="{m['kind']}" data-canister="{m['canister']}" data-grade="{m['assessment']}">
  <header>
    <div class="overline">{KINDS[m['kind']]} <span class="grade {m['assessment']}">{m['assessment']} resemblance</span></div>
    <h2><a href="#{m['id']}">{m['title']}</a></h2>
    <div class="date">{m['date']}</div>
  </header>
  {images(m, d)}
  <div class="notes">
    <h3>Shared features</h3><p>{m['shared']}</p>
    <h3>Where they differ</h3><p>{m['difference']}</p>
    {review}
    <nav>{m['links']}<a href="#{m['id']}">Link to pair</a></nav>
    {m.get('special', '')}
    {related}
  </div>
</article>'''


def build():
    records = drawings()
    matches = list(comparisons(records))
    featured = ROOT / 'featured.txt'
    order = {}
    if featured.is_file():
        for i, line in enumerate(featured.read_text().splitlines()):
            if line.strip():
                order[line.strip().lstrip('#')] = i
        missing = order.keys() - {m['id'] for m in matches}
        if missing:
            raise ValueError(f'Check featured.txt for unknown IDs {missing}')
    matches.sort(key=lambda r: (order.get(r['id'], float('inf')), GRADES.index(r['assessment']), int(r['canister'])))
    counts = Counter(m['canister'] for m in matches)
    jars = jars_1501(matches)
    checks, alternatives = reviews(records, matches)
    articles = ''.join(article(m, records[m['canister']], matches, checks.get(m['id'], '')) for m in matches)
    strip = ''.join(thumbnail(d, counts[n]) for n, d in records.items())
    kinds = ''.join(f'<option value="{k}">{"Objects" if k == "object" else name}</option>' for k, name in KINDS.items()
                    if any(m['kind'] == k for m in matches))
    grades = ''.join(f'<option value="{k}">{k.title()}</option>' for k in GRADES
                     if any(m['assessment'] == k for m in matches))
    numbers = ''.join(f'<option value="{n}">№ {n} · {d["panel"]}</option>'
                      for n, d in records.items() if n in counts)
    findings = '<a href="README.md">Read the findings</a>' if (ROOT / 'README.md').exists() else ''
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Voynich canisters · MS 408</title>
<link rel="stylesheet" href="assets/gallery.css"><script defer src="assets/gallery.js"></script></head>
<body id="top">
<header class="intro">
  <div class="overline">Yale · Beinecke MS 408</div>
  <h1>The Voynich canisters</h1>
  <p>Compare the drawings with surviving objects and historical depictions. The ratings describe
  shape alone. A resemblance cannot establish use, contents or the meaning of an inscription. {findings}</p>
  <details{' open' if not matches else ''}><summary>Browse all 45 drawings</summary>
    <div class="strip">{strip}</div>
  </details>
</header>
{jars}
{alternatives}
<form id="filters" class="js" role="search">
  <select name="kind" aria-label="Source type"><option value="">All sources</option>
    <option value="depiction">Depictions</option>{kinds}</select>
  <select name="grade" aria-label="Resemblance"><option value="">All ratings</option>{grades}</select>
  <select name="canister" aria-label="Canister"><option value="">All drawings</option>{numbers}</select>
  <input type="search" name="query" placeholder="Search the gallery" aria-label="Search comparisons">
  <button type="reset">Reset</button>
</form>
<main>
<div class="status"><output aria-live="polite">{len(matches)} pairs</output>
<span>Images scaled separately · Open either image to enlarge</span></div>
{articles}
</main>
<footer><span>Yale University Library · Beinecke Rare Book and Manuscript Library</span>
<nav><a href="{local(REGISTER)}">Crop coordinates</a>
<a href="{local(REGISTER.with_name('sources.csv'))}">Source log</a>
<a href="../../index.csv">Yale image index</a> <a href="#top">Back to top ↑</a></nav></footer>
<dialog aria-labelledby="name">
  <header><strong id="name"></strong><a id="raw">Image file</a>
    <button id="scale">Actual size</button><button id="close" autofocus>Close</button></header>
  <div id="view"><div id="canvas"><img alt=""><i hidden></i></div></div>
</dialog>
</body></html>'''
    (ROOT / 'index.html').write_text(html, encoding='utf-8')
    print(f'{len(matches)} pairs for {len(counts)} drawings')
    for m in matches:
        print(f"#{m['id']}  {m['title']}")


if __name__ == '__main__':
    build()

"""Rebuild the illustrated comparison. Requires the parallel studies, libvips and Poppler."""
import csv
from html import escape as esc
from itertools import product
from pathlib import Path
from os.path import relpath
from subprocess import run
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parent
PRIOR = ROOT.parent / 'recipe-parallels'
SAVED = ROOT.parent / 'visualize-roots/last-pairs/originals/comparisons.tsv'
ARCHIVE = PRIOR / 'simples'
ASSETS = ROOT / 'assets'
ROME = 'https://tile.loc.gov/storage-services/service/gdc/gdcwdl/wd/l_/11/56/0/wdl_11560/wdl_11560.pdf'
PAGES = {367: ARCHIVE / 'pages/r366.jpg', 368: ARCHIVE / 'pages/r367.jpg', 370: ROOT / 'rome-visual/p370.jpg'}
FOLIOS = {367:'183v', 368:'184r', 370:'185r'}


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f, delimiter='\t')


def local(path):
    return quote(relpath(path.resolve(strict=True), ROOT))


def link(url, label):
    return f'<a href="{esc(url)}">{esc(label)}</a>'


def image(src, name, location):
    return f'''<a href="{src}" class="picture" data-caption="{esc(location)}">
    <img alt="{esc(name)}" src="{src}" loading="lazy"></a>'''


def crop(page, key, box):
    x, y, right, bottom = box
    path = ASSETS / f'{page}-{key}.webp'
    if not path.exists() or path.stat().st_mtime < max(f.stat().st_mtime for f in (PAGES[page], Path(__file__))):
        run(['vips','crop',PAGES[page],f'{path}[lossless]',str(x),str(y),str(right-x),str(bottom-y)],check=True)
    label = f'MS 459 · p. {page} {key} · x{x}–{right} y{y}–{bottom}'
    return image(local(path), label, label)


def references(page):
    fragment = f'#page={page}'
    return '<nav>'+link(local(PAGES[page]), 'Full image')+link(local(ARCHIVE/'originals/rome.pdf')+fragment,
            'Local PDF')+link(ROME+fragment, 'Library of Congress ↗')+'</nav>'


# Coordinates in native page JPEGs, including the initial below each object.
ROME_DETAILS = {
  367:[
    ('L1',(172,53,570,290),'Old oil','The grey pot heads <i>Oleum vetus</i>. The opening discusses smell and taste.'),
    ('L2',(179,658,579,966),'Oil name uncertain','The flask heads a making formula. Line 6 appears to mention a glass vessel, <i>vase vit(re)o</i>. The word ending is compressed.'),
    ('L3',(178,948,582,1190),'Almond oil','A stand holds a shallow pan above an entry mentioning <i>amigdalas</i>. A lip or wick is possible. There is no visible transfer.'),
    ('R1',(632,305,1056,543),'Dill oil','A darker lower bulb suggests contents. The entry begins <i>Oleum anetinum</i> and explains preparation.'),
    ('R2',(651,647,1061,875),'Oil name disputed','The broad pot heads an entry referring back to almond oil for its method. Proposed readings of the name differ.'),
    ('R3',(646,922,1068,1303),'Oleum catholicum','The red tip may be a wick. The text distinguishes a cauldron (line 6) from a flask (line 9). The painting has no clear flask neck.')],
  368:[
    ('L1',(98,47,520,254),'Oil name uncertain','A pink pitcher stands above an entry combining a making formula with claims about the oil.'),
    ('L2',(118,433,540,655),'Laurel oil','One barrel heads <i>Oleum laurinu(m)</i>. The entry gives more than one way of preparing the oil.'),
    ('L3',(118,886,540,1062),'Mastic oil','The low banded form could be a tub or basket. The entry glosses the oil as <i>de mastice</i>.'),
    ('L4',(127,1148,549,1356),'Myrtle oil','The single red pot resembles the grey one on p. 367 R2. The text continues at the top of the right column, mentioning a double vessel.'),
    ('R1',(596,365,1005,552),'Oil name uncertain','A long neck rises from a darker bulb. The tentative reading <i>raffaninu(m)</i> remains open.'),
    ('R2',(598,588,1008,788),'Oil made like laurel oil','An open tub heads an entry referring to laurel oil, <i>ut laurinu(m)</i>. Compare the different form at L2.'),
    ('R3',(596,796,1006,1025),'Oil name uncertain','The ribbed yellow dome has no clear opening. A clause about making the oil follows the discussion of uses.'),
    ('R4',(596,1137,1006,1408),'Violet oil','The jug has a lip but nothing pours from it. The entry names violet flowers and oil. The two ingredients have no separate pictures.')]
}


def roman_page(page):
    items = ''.join(f'''<figure id="p{page}-{key}">{crop(page,key,box)}
      <figcaption><a class="pos" href="#p{page}-{key}">{key}</a> <b>{name}</b>
      <p>{note}</p></figcaption></figure>''' for key,box,name,note in ROME_DETAILS[page])
    continuation = ''
    if page == 368:
        continuation = f'''<details><summary>Follow L4 into the right column</summary>
        <p>Line 3 mentions <i>duplici vase</i>, “in a double vessel.” The two-handled pot on the left remains the only picture for this entry.</p>
        <div class="continuation">{crop(368,'R top',(590,140,992,373))}</div></details>'''
    return f'''<section id="p{page}"><div class="row"><h3>Folio {FOLIOS[page]} · PDF p. {page}</h3>
      {references(page)}</div><div class="details page{page}">{items}</div>{continuation}</section>'''


def rome():
    return f'''
    <article id="rome">
    <div class="eyebrow">02 · Rome · Biblioteca Casanatense, MS 459 · Late 14th century</div>
    <h2>Is the vessel holding the oil or helping make it?</h2>
    <p class="lead">The strongest reading is that each picture marks an entry about an oil.
    The writing can describe both making the oil and putting it away. The vessel’s outline rarely tells us which stage the artist meant.</p>
    <nav><a href="#p367">Six on p. 367</a><a href="#p368">Eight on p. 368</a>
    <a href="#p370">A worker on p. 370</a><a href="rome-visual/README.md">Visual record</a>
    <a href="rome-text/README.md">Latin readings</a></nav>
    <div class="contrast">
      <div><h3>One oil, two vessels</h3>
      <p>Below the possible lamp at <a href="#p367-R3">367 R3</a>, line 6 mentions a cauldron.
      Line 9 reads <i>Oleum vero pone i(n) ampulla</i>, “put the oil itself in a flask.”
      Neither phrase explicitly points to the illustration.</p></div>
      <div><h3>A possible receiving flask</h3>
      <p>At <a href="#p367-L2">367 L2</a>, line 1 announces preparation.
      Line 6 mentions putting the oil away in a glass vessel. The flask fits this reading, though the picture leaves the material and stage open.</p></div>
    </div>
    <p class="quiet">Fourteen pictures sit over fourteen decorated initials. Both right columns start with continuing text above the first picture.
    L and R count entries down each column. Folios follow the lower Arabic numbering.
    Parentheses expand abbreviations. Open any crop to see the location in original pixels.</p>
    {roman_page(367)}{roman_page(368)}
    <section id="p370">
    <div class="row"><h3>Folio 185r · PDF p. 370</h3>{references(370)}</div>
    <div class="worker">{crop(370,'L',(88,460,535,963))}
      <div><h2>What does working the contents look like?</h2>
      <p>A seated figure grips a pestle that enters the green material in a footed mortar. This contact makes active preparation much clearer than on the two preceding oil pages. The image leaves pounding and grinding open.</p>
      <p>The adjacent tree has its own decorated initial. Treating it as the ingredient in the mortar would cross an entry boundary.</p>
      <p><b>For MS 408</b> · This gives us a reason to check entry boundaries before adding nearby drawings together. It supplies no plant identity or reading of a sign.</p>
      <nav><a href="../recipe-parallels/index.html#folios/simples-2">Other illustrated examples</a>
      <a href="../recipe-parallels/simples/sources.tsv">Facsimile record</a></nav></div>
    </div></section></article>'''


# These witnesses exhibit minimal numbers of separate list records. Each
# position may be used once. Variants are records, not independent evidence.
WITNESS = {
    '38': ['salerno-12a@46','salerno-12a@24'],
    '9': ['trotula-21@2','salerno-12a@46','salerno-12a@24'],
    '24': ['salerno-12a@8','salerno-12a@46','salerno-19a@2','salerno-29@2','salerno-23@2','english-142@2']
}
TITLES = {
    '38': 'Black henbane + deadly nightshade',
    '9': 'Sea holly takes us to a second recipe',
    '24': 'Six drawings would require valerian twice'
}
COMMENTS = {
    '38': '''<p>The atlas ranked the two small drawings in isolation. Its first guesses were mandrake and
    lords-and-ladies. The <a href="../recipe-parallels/test/terms.tsv">recipe comparison</a> grouped
    “cuckoo-pint” and “lords-and-ladies” under <i>Arum maculatum</i>.
    <i>Potio Sancti Pauli</i> lists those two guesses in <a href="#positions">reverse order</a> among 78 ingredients.</p>''',
    '9': '''<p class="lead">Sea holly, the second suggestion for #30, occurs only in <i>Trotula</i> §214 in this pool.
    The translation itself has alternatives. The other two names can come from the same long list as V38.
    No single recipe supplies all three.</p>''',
    '24': '''<p class="lead">Only valerian connects #105 and #106 to this vocabulary. The example below borrows its two occurrences from related golden ointment lists, one with a late Latin witness.
    Choosing cyclamen for #108 still leaves at most five distinct plants.</p>'''
}


def specimen(src, row, name):
    coords = 'x{left}–{right} y{top}–{bottom}'.format(**row)
    return image(local(src), name, f"MS 408 · {row['panel']} · {name} · {coords}")


def comparison_link(row, saved):
    n = row['drawing']
    comparison = ''
    if n in saved:
        record = saved[n]
        assert record['folio'] == row['panel']
        assert record['box'] == ','.join(row[k] for k in ('left','top','right','bottom'))
        fragment = urlsplit(record['link']).fragment
        assert fragment.split('/')[:2] == [n, record['plant']]
        dest = '../visualize-roots/index.html#' + fragment
        comparison = link(dest, 'Saved comparison · ' + record['plant_folio'])
    return comparison


def test_card(row, match, instance, term, saved):
    n = row['drawing']
    comparison = comparison_link(row, saved)
    candidates = match['candidate_taxa'].split(' | ')
    labels = []
    for rank, field in [('Atlas 1','atlas'),('Atlas 2','alternative')]:
        hit = row[field] in candidates
        label = esc(row[field+'_name'])
        labels.append(f'<span class="{"hit" if hit else "miss"}">{rank} · {label}?</span>')
    recipe, num = instance.split('@')
    ref = f"../recipe-parallels/index.html#J{row['canister']}/{recipe}/both/any/main"
    return f'''<figure>
      {specimen(PRIOR / f'assets/p{n}.webp', row, '#'+n)}
      <figcaption><b>#{n}</b>{comparison}{''.join(labels)}<small>{esc(term)}<br>
      {link(ref,recipe+' · '+num)}</small></figcaption></figure>'''


def source_links(records, recipe):
    row = records[recipe]
    page = urlsplit(row['url']).fragment
    if recipe == 'english-142':
        page = 'page=37'
    frag = '#'+page if page else ''
    url = row['url'].split('#')[0]+frag
    path = PRIOR / recipe.split('-')[0] / row['local']
    return f'''<li><b>{esc(recipe)}</b> · {esc(row['work'])} · {esc(row['location'])}
      {link(local(path)+frag, 'Local')} · {link(url, 'Original ↗')}</li>'''


def bar(terms, label):
    p, q = (terms.index(s)+1 for s in ('cuckoo-pint','mandrake'))
    ticks = ''.join(f'<i class="{"first" if i==p else "second" if i==q else ""}" title="{i} · {esc(s)}"></i>'
                    for i,s in enumerate(terms,1))
    return f'''<div class="bar"><div class="row"><strong>{len(terms)} {label}</strong>
      <span>{q-p-1} entries between</span></div>
      <div class="scale" aria-hidden="true">{ticks}</div>
      <div class="row"><b class="one">{p} · Cuckoo-pint #204</b><b class="two">{q} · Mandrake #203</b></div></div>'''


def positions(records):
    a, b = [records['salerno-12'+s] for s in 'ab']
    for field, p, q in [('botanical',24,46),('english',29,52)]:
        for record in (a,b):
            terms = record[field].split(' + ')
            assert (terms[p-1], terms[q-1]) == ('cuckoo-pint','mandrake')
    return f'''<section id="positions"><h3>Where do the old guesses occur in <i>Potio Sancti Pauli</i>?</h3>
    <p>Each tick represents one entry in Green’s edition, counting from the left. The second row restores the 16 other ingredients.</p>
    {bar(a['botanical'].split(' + '),'botanical entries')}
    {bar(a['english'].split(' + '),'entries in all')}
    <p>The same two positions survive a choice between wall germander and hyssop elsewhere in this formula. These are two readings of one recipe. The two Voynich drawings cannot account for the full list.</p>
    <ul>{source_links(records,'salerno-12a')}</ul>
    <nav><a href="../recipe-parallels/index.html#J38/salerno-12a/both/any/main">All 78 entries</a>
      <a href="../recipe-parallels/index.html#J38/salerno-12b/both/any/main">Alternative reading</a>
      <a href="../recipe-parallels/salerno/README.md">Edition history</a></nav></section>'''


def list_count(picks):
    return len({p.split('@')[0] for p in picks})


def comparison_passages():
    pdf = PRIOR/'targeted/originals/falcucci_1507.pdf'
    crop_base = ROOT/'v38/properties/falcucci-32r'
    phrase = crop_base.with_suffix('.png')
    if not phrase.exists() or phrase.stat().st_mtime < pdf.stat().st_mtime:
        run(['pdftoppm','-f','68','-l','68','-r','288','-x','281','-y','1417',
             '-W','425','-H','49','-singlefile','-png',pdf,crop_base],check=True)
    sample = ROOT.parent/'visualize-roots/nightshade/list-66.png'
    pal = ROOT.parent/'reproductive-tests/05-recipes/originals/pal/40v.jpg'
    return f'''<div class="contrast passages">
    <figure>{image(local(sample), 'List of examples in §66', 'Pal. lat. 1304 · f. 40v · right, lines 34–36')}
    <figcaption><b>Five examples · The Trotula</b><p>Green identifies <i>morelle</i> as deadly nightshade and
    <i>cassillaginis</i> as henbane. Other medieval sources use <i>morella</i> for black nightshade.</p>
    <nav>{link(local(pal),'Pal. lat. 1304 · f. 40v')} · <a href="https://digi.vatlib.it/view/MSS_Pal.lat.1304/0090">Vatican ↗</a></nav>
    </figcaption></figure>
    <figure id="falcucci">{image(local(phrase), 'aqua solatri ⁊ iusquiami', 'Falcucci · 1507 · f. 32r · left column · chapter XX')}
    <figcaption><b>Two names · Falcucci, 1507</b><p><i>Aqua solatri ⁊ iusquiami</i> names nightshade and henbane
    together for testicular inflammation. This later passage falls outside the table.
    The plant order is reversed and the species of nightshade is uncertain.</p>
    <nav>{link(local(pdf)+'#page=68','Sermo sextus · f. 32r')} ·
    <a href="https://hcmc.uvic.ca/project/perfecta/textes_m/pdf/falcucci_1507.pdf#page=68">Victoria ↗</a></nav>
    </figcaption></figure></div>'''


def fertility_comparison():
    """Keep distinct excerpts of Falcucci separate, in page coordinates at 432 dpi."""
    pdf = PRIOR/'targeted/originals/falcucci_1507.pdf'
    base = ROOT/'v38/controls'
    clips = {}
    for page, name, x, y, w, h, alt in [
        (60, 'varieties', 2529, 1113, 1278, 75, 'Garden and wild nightshade, white and black henbane'),
        (72, 'black-henbane', 2844, 963, 540, 75, 'Henbane, especially black'),
        (72, 'fertility', 2535, 1038, 279, 78, 'He will not beget')]:
        target = base/(name+'.png')
        if not target.exists() or target.stat().st_mtime < pdf.stat().st_mtime:
            run(['pdftoppm','-f',str(page),'-l',str(page),'-r','432','-singlefile','-png',
                 '-x',str(x),'-y',str(y),'-W',str(w),'-H',str(h),pdf,base/name],check=True)
        clips[name] = image(local(target),alt,f'Falcucci · PDF p. {page} · right column · {alt}')

    def page_links(page, folio):
        source = 'https://hcmc.uvic.ca/project/perfecta/textes_m/pdf/falcucci_1507.pdf'
        frag = '#page='+str(page)
        return link(local(pdf)+frag,'f. '+folio)+' · '+link(source+frag,'Victoria ↗')

    return f'''<section id="fertility">
    <div class="eyebrow">Falcucci · Sermo sextus · 1507</div>
    <h3>Which plant does the author connect to infertility?</h3>
    <p>In his chapter on sterility, Falcucci singles out <strong>black henbane</strong> in a discussion of
    male infertility. The two excerpts below come from successive lines. Words between them are omitted.</p>
    <div class="excerpt">
    <figure>{clips['black-henbane']}<figcaption>Right column, line 6 · Henbane, especially black</figcaption></figure>
    <figure>{clips['fertility']}<figcaption>Line 7 · <i>Non generabit</i> · He will not beget</figcaption></figure>
    </div>
    <nav>III.2 · {page_links(72,'34r')}</nav>
    <p>In a separate chapter on preventing conception he includes henbane among substances
    thought to act through cold. Neither passage names nightshade. These are historical claims.</p>
    <nav>III.3 · {page_links(77,'36v')}</nav>
    <details><summary>Where the two names do occur together</summary>
    <figure class="varieties">{clips['varieties']}<figcaption>Right column, line 9 · Garden and wild nightshade,
    white and black henbane. The longer list concerns excessive sexual desire. It offers several alternatives.</figcaption></figure>
    <nav>II.7 · {page_links(60,'28r')}</nav>
    </details>
    <p><strong>A comparison outside reproductive medicine.</strong> The medieval surgical text <i>On Wounds</i>
    lists plantain, houseleek, henbane and nightshade together for swellings in general.
    Four of the five broad plant names in §66 recur, without identifying a nightshade species.</p>
    <nav><a href="v38/controls/general/originals/T600012.html#pb.3">On Wounds §4 · local</a>
    <a href="https://celt.ucc.ie/document/T600012/#pb.3">CELT ↗</a>
    <a href="v38/controls/README.md">What the comparison changes</a>
    <a href="v38/controls/green/README.md">All nine Trotula passages</a></nav></section>'''


def working_pair(slots, saved, records, vessel):
    """Keep the saved visual links, the fixed names and the historical comparison separate."""
    pair = list(rows(ROOT/'v38/pair.tsv'))
    assert [r['drawing'] for r in pair] == [s['drawing'] for s in slots] == ['203','204']
    earlier = list(rows(ROOT/'v38/pair-black.tsv'))
    assert earlier[0] == pair[0]
    gallery = {(r['view'], r['scientific']):r for r in rows(ROOT.parent/'visualize-roots/plant-names.tsv')}
    for r in pair + earlier:
        entry = gallery[r['plant'], r['scientific']]
        assert entry['name'] == r['name'] and entry['folio'] == r['plant_folio']
        assert all(r[k] == saved[r['drawing']][k] for k in ('folio','plant','plant_folio'))
    cards = []
    for r, slot in zip(pair, slots):
        n = r['drawing']
        photo = specimen(PRIOR/f'assets/p{n}.webp', slot, '#'+n)
        cards.append(f'''<figure>{photo}<figcaption><b>#{n} · {esc(r['name'])}</b>
        <i>{esc(r['scientific'])}</i>{comparison_link(slot,saved)}</figcaption></figure>''')

    # Keep species qualifiers. The key “henbane” also covers “henbane juice”.
    keys = [r['recipe_key'] for r in pair]
    terms = {r['term']: r['key'] for r in rows(PRIOR/'test/terms.tsv')}
    closed = {r['id'] for r in rows(PRIOR/'test/lists.tsv') if r['complete']=='yes'}
    lists = {k: [terms[t] for t in r['botanical'].split(' + ') if t] for k,r in records.items()}
    multi = {k for k,v in lists.items() if k in closed and len(v)>=2}
    assert len(lists)==392 and len(multi)==287
    hits = [{k for k,v in lists.items() if key in v} for key in keys]
    assert [len(h & multi) for h in hits] == [6, 0]
    assert hits[1] == {'trotula-01','trotula-02'}
    assert hits[0] & hits[1] == {'trotula-01'} and 'trotula-01' not in closed
    assert [lists['trotula-01'].index(key)+1 for key in keys] == [4,1]
    assert len(lists['trotula-01']) == 5
    old_keys = [r['recipe_key'] for r in earlier]
    assert {k for k,v in lists.items() if old_keys[1] in v} == {'salerno-11'}
    assert lists['salerno-11'][4:6] == old_keys and 'salerno-11' in multi
    assert len(lists['salerno-11']) == 12 and records['salerno-11']['n_all']=='14'

    def sequence(recipe, selected):
        names = records[recipe]['botanical'].split(' + ')
        return ''.join(f'<li class="hit">{esc(t)}</li>' if terms[t] in selected else
                       f'<li>{esc(t)}</li>' for t in names)

    return f'''<p class="lead">The <a href="../visualize-roots/nightshade/index.html#plants">saved comparisons</a>
    link #203 with f37v and #204 with f1v. We hold these two species fixed for this test.
    <strong>None of the 287 complete multi-plant lists names both.</strong></p>
    <div class="plants v38">{vessel}{''.join(cards)}</div>
    {fertility_comparison()}
    <section id="trotula66"><div class="eyebrow">The Trotula · §§65–66 · Green, pp. 90–91</div>
    <h3>Five examples for uterine lesions attributed to heat</h3>
    <p>Across all 392 records, only §66 includes both names in Green’s translation.
    They appear in reverse order, separated by two other plants. The list continues with “and similar things”.</p>
    <ol class="formula">{sequence('trotula-01', keys)}</ol>
    <p>The passage gives examples of cooling remedies. It does not say to combine just these two plants
    or that they promote or prevent conception.</p>
    {comparison_passages()}
    <nav><a href="v38/properties/README.md">Properties and historical evidence</a>
    <a href="v38/properties/modern/belladonna/README.md">Poisoning risks</a>
    <a href="v38/pair.tsv">Fixed names</a><a href="v38/README.md">Check the grouping</a>
    <a href="../visualize-roots/last-pairs/originals/comparisons.tsv">Saved records</a></nav>
    <ul>{source_links(records,'trotula-01')}</ul></section>
    <details><summary>Previous test · black nightshade and Populeon</summary>
    <section id="populeon"><div class="eyebrow">Antidotarium Nicolai · Earlier choice for #204</div>
    <h3>Populeon, a poplar-bud ointment</h3>
    <p>Green names henbane and <strong>black nightshade</strong> at positions five and six.
    The whole ointment was recommended for fever heat and sleeplessness.</p>
    <ol class="formula">{sequence('salerno-11',old_keys)}</ol>
    <p>These are the twelve plants in Green’s version. Pork fat and wine bring the input count to fourteen.
    <a href="v38/properties/black-nightshade.md">See the earlier comparison</a>.</p>
    <ul>{source_links(records,'salerno-11')}</ul></section></details>'''


def case(n, records, inventory, vocabulary, saved):
    jar = next(r for r in rows(ROOT.parent/'vessel-comparison/canisters.tsv') if r['canister']==n)
    formula = next(r for r in rows(PRIOR/'formulas/formulas.tsv') if r['canister']==n)
    slots = [r for r in rows(PRIOR/'formulas/slots.tsv') if r['canister']==n]
    options = [inventory[r['drawing']]['instances'].split() for r in slots]
    picks = WITNESS[n]
    # Minimize the number of records, never using a recipe position twice.
    minimum = min(list_count(used) for used in product(*options) if len(set(used))==len(used))
    assert list_count(picks)==minimum and len(set(picks))==len(slots)==len(picks)
    cards = []
    for slot, available, pos in zip(slots,options,picks):
        assert pos in available
        match = inventory[slot['drawing']]
        cards.append(test_card(slot,match,pos,vocabulary[pos]['term'],saved))
    picture = specimen(ROOT.parent/'canister-parallels/assets'/f'canister-{n}.webp',jar,f'V{n}')
    keys = dict.fromkeys(p.split('@')[0] for p in picks)
    refs = (positions(records) if n=='38' else '<details><summary>Sources for this example</summary><ul>'+
            ''.join(source_links(records,k) for k in keys)+'</ul></details>')
    extra = 'list record' if minimum==1 else 'list records'
    print(f'V{n} · original atlas: {minimum} {extra}')
    vessel = f'''<figure>{picture}<figcaption><b>V{n}</b><span>{jar['panel']}</span>
      <small>{link(local(PRIOR/'index.html')+'#J'+n,'Group view')}<br>
      {link(local(ROOT.parent/'vessel-comparison'/jar['local_file']), 'TIFF')} · {link(jar['yale'],'Yale ↗')}</small></figcaption></figure>'''
    content = f'''{COMMENTS[n]}
    <div class="plants v{n}">
      {vessel}{''.join(cards)}
    </div>
    <p class="legend"><span class="hit">In the pool</span> <span class="miss">Outside the pool</span>
      <b>Minimum · {minimum} {extra}</b></p>
    <p class="quiet">Atlas 1 and 2 give the <a href="../../Historical%20plant%20matches.csv">small drawing’s two tentative names</a> in rank order.
    Saved comparisons link drawings to full plants. Only the atlas names enter the counts.
    Each drawing uses a separate position. Different records can come from related versions of one recipe.</p>
    {refs}'''
    if n=='38':
        content = working_pair(slots,saved,records,vessel) + f'''
        <details><summary>Earlier atlas calculation · mandrake and lords-and-ladies</summary>{content}</details>'''
    return f'''<article id="V{n}">
    <div class="eyebrow">V{n} · {jar['panel']} · {formula['status']} grouping</div>
    <h2>{TITLES[n]}</h2>{content}</article>'''


def build():
    coverage = ROOT/'coverage'
    pool = {r['mode']:r for r in rows(coverage/'pooled.tsv') if r['pool']=='multi'}
    assert pool['both']['pooled_jars'].split()==['9','24','38'] and pool['both']['lists']=='287'
    assert pool['lead']['pooled_jars']=='38' and pool['loose']['pooled_n']=='14'
    inventory = {r['drawing']:r for r in rows(coverage/'drawings.tsv') if r['mode']=='both'}
    vocabulary = {r['recipe']+'@'+r['position']:r for r in rows(coverage/'vocabulary.tsv') if r['multi']=='1'}
    records = {r['id']:r for path in PRIOR.glob('*/recipes.tsv') for r in rows(path)}
    saved = {r['drawing']: r for r in rows(SAVED) if r['judgment'] == 'Keep for review'}
    for drawing, folio in [('203', 'f37v'), ('204', 'f1v')]:
        assert saved[drawing]['plant_folio'] == folio and not saved[drawing]['note']
    cases = ''.join(case(n,records,inventory,vocabulary,saved) for n in WITNESS)
    out = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Canisters and recipes · MS 408</title>
<link rel="stylesheet" href="assets/view.css"><script defer src="assets/view.js"></script></head>
<body id="top">
<header><div class="eyebrow">Voynich manuscript · Beinecke MS 408</div>
<h1>Canisters and recipes</h1>
<p class="lead">Can a medieval recipe supply a name for every drawing beside a canister?
What can a picture tell us about the vessel’s role?</p></header>
<nav class="jump"><a href="#V38">V38</a><a href="#V9">V9</a><a href="#V24">V24</a>
<a href="#rome">Rome</a><a href="#p370">Mortar</a><a href="#top">↑ Top</a></nav>
<main><div class="intro"><div class="eyebrow">01 · A reverse comparison</div>
<h2>Three groups out of forty</h2>
<p>We pooled the names in 287 lists with at least two botanical ingredients.
Of 238 small drawings, 136 have at least one of their two tentative atlas names in this vocabulary.
For three of the forty groups with multiple drawings, every drawing has a proposed name in this pool.
Only V38 has atlas suggestions for every drawing in one list. <strong>None accounts for a whole recipe.</strong>
The separate V38 test below uses the two fixed names from the full plants.</p>
<details><summary>How much turns on the name choices?</summary>
<p>Allow only the leading atlas name and V38 alone survives. Allow either of two names and V9 and V24 join it.
Allow wider or doubtful glosses and the count rises to fourteen. We use the middle rule below.
All three groups depend on the Salerno collection. Overlapping names cannot verify species, plant parts or inscriptions.</p>
<nav><a href="coverage/README.md">Methods</a><a href="coverage/drawings.tsv">All name occurrences</a>
<a href="coverage/vocabulary.tsv">Recipe vocabulary</a><a href="coverage/pooled.tsv">Counts</a>
<a href="../recipe-parallels/index.html#formulas">All 45 groups</a></nav></details></div>
{cases}{rome()}
</main><footer><nav><a href="#top">Top ↑</a><a href="README.md">Study notes</a><a href="../recipe-parallels/index.html">Full recipe browser</a>
<a href="../canister-parallels/index.html">Vessel comparisons</a><a href="build.py">Crop coordinates and calculations</a></nav></footer>
<dialog aria-labelledby="label"><div class="row"><strong id="label"></strong><a id="raw">Image file</a>
<button id="close" autofocus>Close</button></div><img alt=""></dialog>
</body></html>'''
    (ROOT/'index.html').write_text(out, encoding='utf-8')


if __name__ == '__main__':
    build()

"""One-way export of the visual book's current readings, never a second transcription."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import json
import shutil
import subprocess

from editor import ROOT
from symbols import HELD, OUT, encode, key_from, recount, write_table

BOOK = ROOT / 'analysis/parallel'
CURRENT = OUT / 'current'


def load_marks():
    """Use exactly the book's positions, including joins, splits and open readings."""
    node = shutil.which('node') or Path.home()/'.local/bin/node'
    result = subprocess.run([node, BOOK/'inventory.cjs'], stdout=subprocess.PIPE, check=True)
    return [json.loads(line) for line in result.stdout.splitlines()]


def read_table(path, delimiter='\t'):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def catalogue():
    # map.json supplies export notation and order. The book owns the key.
    tags = key_from(json.loads((OUT/'map.json').read_text()))
    codes = {r['group']:r for r in read_table(BOOK/'groups.tsv') if r['symbol']}
    if {g:s for (g,_),(s,_) in tags.items()} != {g:r['symbol'] for g,r in codes.items()}:
        raise ValueError('Reconcile map.json with the assigned signs in parallel/groups.tsv')
    return {g:dict(code=codes[g]['code'], symbol=s, combo=combo, ascii=a)
            for (g,combo),(s,a) in tags.items()}


def numbers(items):
    return ' '.join(map(str, items))


def reading_note(mark):
    # f114v and f115r keep the open condition in inkNotes, other scans in openReview.
    return mark.get('note') or ' · '.join(mark.get('separate') or mark.get('review') or [])


def derive(editor, marks):
    """Keep the original run boundaries. Repeated ink IDs are parts, aliases count once."""
    atlas = editor.data['atlas']
    entries = editor.data['entries']
    decisions = editor.load()['decisions']
    key = catalogue()
    by_id = defaultdict(list)
    aliases = {}
    covered = set()
    for m in marks:
        n = m['id']
        by_id[n].append(m)
        for other in m['aliases']:
            if aliases.setdefault(other, n) != n:
                raise ValueError(f'Ink {other} belongs to more than one outline')
        if m['status']=='form':
            assert key[m['group']]['code']==m['code'], m
    outside = {int(r['ink']) for r in read_table(BOOK/'outside.csv', ',')}
    # Current order comes from the book. Retain the original catalogue order
    # separately in original_ink, including aliases and excluded locations.
    rank = {n:i for i,n in enumerate(by_id)}
    assert not (aliases.keys() & by_id.keys() or outside & (by_id.keys() | aliases.keys()))
    spans = {wid:n for n,link in atlas['spans'].items() for wid in link['words']}
    rows = []
    for k in atlas['words']:
        w = entries[k]
        leaf = w.get('register', 'leaf') == 'leaf'
        word = decisions.get(k, {}).get('label') or w['proposal']
        scan, wid = w['scan'], w['word']
        ids, tokens, ascii_tokens, details, extra = [], [], [], [], []
        flags = set()
        for n in sorted(w['members'], key=lambda n:rank.get(n, len(rank))):
            assert n not in covered
            covered.add(n)
            if str(n) in atlas['features']:
                extra.append(n)
            if n in aliases:
                if by_id[aliases[n]][0]['word'] != wid:
                    flags.add('shared outline')
                continue
            if n in outside:
                flags.add('outside page')
                continue
            assert n in by_id, n
            for m in by_id[n]:
                assert int(scan)==m['scan'] and wid==m['word'], (n,scan,wid,m)
                status = m['status']
                if status in ('separate','folio'):
                    flags.add('set aside' if status=='separate' else 'folio number')
                    continue
                ids.append(n)
                info = []
                if status=='open':
                    flags.add('unresolved sign')
                    shape = pair = '?'
                else:
                    assert status=='form'
                    group = key[m['group']]
                    slants = m['slants']
                    guides = (slants+2 if slants is not None else 0)
                    saved = decisions.get('ink-'+str(n),{}).get('variant')
                    if saved:
                        flags.add('variant')
                    shape,pair = encode((group['symbol'],group['ascii']),group['combo'],guides,saved)
                    if m['variant']:
                        info.append(m['variant'])
                    if m.get('returnVariant'):
                        info.append(m['returnVariant'])
                    if slants==0:
                        flags.add('no separate slant')
                        info.append('no separate slant')
                    if m['tentative']:
                        flags.add('tentative')
                        info.append('tentative')
                tokens.append(shape)
                ascii_tokens.append(pair)
                details.append('/'.join(info) or '-')
        span = spans.get(wid, '')
        if not leaf:
            flags.add('other register')
        elif span:
            flags.add('high link')
        elif extra:
            flags.add('diagram mark')
        elif word==HELD:
            flags.add('held run')
        status = ', '.join(sorted(flags)) or 'comparable'
        rows.append(dict(word=wid, scan=scan, folio=atlas['scans'][scan]['folio'],
                         segment=w['line'], symbols=''.join(tokens), ascii=' '.join(ascii_tokens),
                         status=status, before=w['gaps'][0], after=w['gaps'][1],
                         original_group=word, ink=numbers(ids),
                         features=numbers(extra), span=span, box=numbers(w['area']),
                         rotation=w.get('rotation',0), original_ink=numbers(w['members']),
                         details='|'.join(details), register=w.get('register','leaf')))
    assert covered == outside | aliases.keys() | by_id.keys()
    rows.sort(key=lambda r:(int(r['scan']),int(r['segment'])))
    summary = recount(rows)
    stats = Counter(m['status'] for m in marks)
    summary['inventory'] = dict(stats, original=len(covered), outside=len(outside),
        aliases=len(aliases), extra_parts=len(marks)-len(by_id), runs=len(rows),
        tentative=sum(bool(m['tentative']) for m in marks))
    return rows, summary


def export(editor, marks, folder=CURRENT):
    rows, summary = derive(editor, marks)
    folder.mkdir(parents=True,exist_ok=True)
    by_word = {w['word']:w for w in rows}
    records = []
    counts = Counter()
    for m in marks:
        w = by_word[m['word']]
        counts[m['code']] += 1
        records.append(dict(scan=m['scan'], folio=w['folio'], segment=w['segment'],
            word=m['word'], ink=m['id'], aliases=numbers(m['aliases']), part=m['part'],
            status=m['status'], code=m['code'], variant=m['variant'], slants=m['slants'],
            return_variant=m.get('returnVariant'), contact=m.get('contact'),
            tentative=int(bool(m['tentative'])), box=numbers(m['box']), panels=numbers(m['panels']),
            note=reading_note(m)))
    write_table(folder/'locations.tsv',records)
    write_table(folder/'words.tsv', rows)
    write_table(folder/'key.tsv',[dict(code=r['code'],symbol=r['symbol'],group=g,
        kind='combination' if r['combo'] else 'sign',occurrences=counts[r['code']])
        for g,r in catalogue().items()])
    (folder/'counts.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('Current inventory:',summary['inventory'])
    return rows

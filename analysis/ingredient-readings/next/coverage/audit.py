"""Audit the two same-side groups around each P7 site. No hidden target or role is read."""
import argparse
import csv
import hashlib
import io
import json
import subprocess
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

here = Path(__file__).resolve().parent
analysis = here.parents[2]
book = analysis / 'parallel'
current = analysis / 'dictionary/10-review/visual/symbols/current'
names = analysis / 'rescan/distinct/names'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true', help='compare without writing')
args = parser.parse_args()
inputs = set()
if not __debug__:
    raise SystemExit('Run with assertions enabled.')


def rows(path):
    inputs.add(path)
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f, delimiter=',' if path.suffix == '.csv' else '\t')
        for r in reader:
            r['_n'] = reader.line_num
            yield r


def write(name, columns, records):
    out = io.StringIO()
    writer = csv.writer(out, delimiter='\t', lineterminator='\n')
    writer.writerow(columns.split())
    for record in records:
        assert len(columns.split()) == len(record)
        writer.writerow(record)
    path = here / (name + '.tsv')
    if args.check:
        if path.read_bytes() != out.getvalue().encode():
            raise SystemExit(f'Check inputs and regenerate {path.name}')
    else:
        path.write_text(out.getvalue(), encoding='utf-8')


def join(xs):
    return ' '.join(map(str, xs))


def slot(w, ws):
    if not ws:
        return ''
    assert w in ws
    if len(ws) == 1:
        return 'only'
    return 'first' if w == ws[0] else 'last' if w == ws[-1] else 'middle'


# Check, in book order, every projected position against current/locations.tsv.
# Word IDs alone do not identify positions. Preserve part order and never unfold aliases.
words = {r['word']: r for r in rows(current / 'words.tsv')}
codes = {r['code']: int(r['occurrences']) for r in rows(current / 'key.tsv')}
held = defaultdict(list)
for r in rows(current / 'held.tsv'):
    held[r['word']].append(r)
outside = {r['ink'] for r in rows(book / 'outside.csv')}
layout = json.loads((book / 'lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
inputs.update(book / p for p in ['inventory.cjs', 'viewer.js', 'book.js', 'parts.js',
                                  'lines/layout.js', 'lines/map.js'])
inputs.update((book / 'data').glob('*.js'))
marks = defaultdict(list)
counts = Counter()
with subprocess.Popen(['node', book / 'inventory.cjs', '--mode', 'forms'],
                      stdout=subprocess.PIPE) as process:
    for line, z in zip(process.stdout, rows(current / 'locations.tsv'), strict=True):
        m = json.loads(line)
        w = z['word']
        assert z['segment'] == words[w]['segment']
        for field, attr in [('scan', 'scan'), ('ink', 'id'), ('word', 'word'), ('part', 'part'),
                            ('status', 'status'), ('code', 'code'), ('variant', 'variant'),
                            ('slants', 'slants'), ('return_variant', 'returnVariant'),
                            ('contact', 'contact')]:
            expect = m.get(attr)
            assert z[field] == ('' if expect is None else str(expect)), (z, field)
        for field in ('aliases', 'panels', 'box'):
            assert z[field] == join(m[field]), (z, field)
        assert int(z['tentative']) == int(m['tentative'])
        assert not outside.intersection([z['ink'], *z['aliases'].split()])
        z['line'] = str(m['line']) if m['line'] is not None else ''
        marks[w].append(z)
        if z['code']:
            counts[z['code']] += 1
    assert process.wait() == 0
assert counts == Counter(codes)

segment = defaultdict(list)
signature, family, firm, frequencies = {}, {}, set(), Counter()
for w, ms in marks.items():
    r = words[w]
    if r['register'] != 'leaf' or int(r['segment']) >= 900:
        continue
    segment[r['scan'], r['segment']].append(w)  # includes open and one-position runs
    if r['status'] != 'comparable':
        continue
    assert w not in held and all(m['status'] == 'form' and m['tentative'] == '0' for m in ms)
    assert r['ink'] == join(m['ink'] for m in ms)
    signature[w] = tuple((m['code'], m['slants'], m['variant'], m['return_variant'], m['contact'])
                         for m in ms)
    family[w] = tuple(x[:2] for x in signature[w])  # previous register lookup only
    frequencies[signature[w]] += 1
    if r['before'] in ('clear', 'start') and r['after'] in ('clear', 'end'):
        firm.add(w)

roster = {r['run']: r for r in rows(here.parent / 'sites.tsv')}
source = {r['drawing']: r for r in rows(names.parent / 'trace/captions.tsv') if r['anchor_run']}
seen = {r['runs']: r for r in rows(names / 'windows.tsv') if r['extent'] == 'whole'}
earlier = {(r['target'], r['side']): r for r in rows(names / 'context/sites.tsv')}
edges = {r['run']: r for r in rows(names / 'context/edges.tsv') if r['name']}
photos = {r['scan']: r for r in rows(analysis / 'rescan/shared/sources.tsv')}
seeds = {family[r['run']]: k for k, r in source.items()}
assert len(seeds) == 5 and len(roster) == 27 and len(earlier) == 44
assert {w for w in family if family[w] in seeds} == set(roster) == set(seen) == set(edges)
assert sum(len(k) >= 2 for k in family.values()) == 35812


def ink(w):
    return join(m['ink'] + ('.' + m['part'] if m['part'] else '') for m in marks[w])


def box(w):
    return join(op(int(m['box'].split()[i]) for m in marks[w])
                for i, op in enumerate((min, min, max, max)))


def aligned(ws, row, panel):
    return bool(row) and all((m['line'], m['panels']) == (row, panel) for w in ws for m in marks[w])


def gap(a, b):
    return int(marks[b][0]['box'].split()[0]) - int(marks[a][-1]['box'].split()[2])


def failure(w, v, u, minimum):
    r = roster[w]
    if r['use'] == 'caption':
        return 'source'
    for k, target in [('first', v), ('second', u)]:
        if not target:
            return k + ' edge'
        if not aligned([target], r['line'], r['panel']):
            return k + ' unmapped'
        if target not in signature:
            return k + ' ' + words[target]['status']
        if len(signature[target]) < minimum:
            return k + ' short'
    return 'eligible'


windows, groups, accepted = [], set(), defaultdict(list)
second_present = Counter()
for w, r in roster.items():
    name, scan, line, panel = (r[f] for f in ('candidate', 'scan', 'line', 'panel'))
    cap, plant = source[name]['run'], source[name]['anchor_run']
    assert name == seeds[family[w]] == seen[w]['name'] == edges[w]['name']
    assert r['use'] == ('caption' if w == cap else 'plant' if w == plant else 'other')
    assert r['assigned_panel'] == source[name]['predicted_panel']
    assert all(r[f] == words[w][f] for f in ('scan', 'folio', 'before', 'after'))
    assert ink(w) == r['ink'] and box(w) == r['box_px']
    assert all((m['line'], m['panels']) == (line, panel) for m in marks[w])
    assert join(m['aliases'].replace(' ', '+') or '-' for m in marks[w]) == seen[w]['aliases']
    assert r['exposure'] == 'previously examined'
    for f, target in [('caption_details', cap), ('plant_details', plant)]:
        assert int(r[f]) == (signature[w] == signature[target])
    s = segment[scan, words[w]['segment']]
    row = [str(x) for x in layout[scan]['rows'][line] if str(x) in words and
           (str(x) not in marks or marks[str(x)][0]['panels'] == panel)] if line else []
    piece = [x for x in s if marks[x][0]['panels'] == panel] if line else []
    assert (slot(w, row), slot(w, piece)) == (r['row_slot'], r['segment_slot'])
    assert join(row) == edges[w]['row_runs']
    i = s.index(w)
    for side, step in [('left', -1), ('right', 1)]:
        v, u = [s[j] if 0 <= j < len(s) else '' for j in (i + step, i + 2 * step)]
        if not line:  # no local inference around a wheel or isolated caption
            u = ''
        groups.update(x for x in (w, v, u) if x)
        old = earlier.get((w, side))
        if old:
            assert old['neighbour'] == v and old['eligibility'] == r[side]
            assert not v or old['neighbour_ink'] == ink(v)
            actual = ('segment edge' if not v else 'no shared row' if not aligned([v], line, panel)
                      else 'incomplete or short' if v not in signature or len(signature[v]) < 2
                      else 'eligible')
            assert actual == r[side]
            assert r[side + '_firm'] == (str(int({w, v} <= firm)) if actual == 'eligible' else '')
        else:
            assert r[side] == 'source' and not v
        if r[side] == 'eligible' and u and aligned([u], line, panel):
            second_present[side] += 1
        reason, singles = (failure(w, v, u, n) for n in (2, 1))
        gaps = [gap(a, b) if step == 1 else gap(b, a)
                for a, b in ((w, v), (v, u)) if b and line]
        clear = int({w, v, u} <= firm) if singles == 'eligible' else ''
        if singles == 'eligible':
            assert all(row[row.index(w) + step*j] == x for j, x in enumerate([w, v, u]))
            accepted[side].append((w, v, u, reason == 'eligible', clear, max(gaps)))
        windows.append([r['_n'], name, r['use'], scan, panel, line, words[w]['segment'],
                        r['row_slot'], r['segment_slot'], r['withhold_together'], w, side, v, u,
                        *gaps, *['']*(2-len(gaps)), r[side], reason, singles, clear, r['exposure'],
                        seen[w]['_n'], old['_n'] if old else '', edges[w]['_n']])

write('windows', 'roster_row candidate use scan panel line segment row_slot segment_slot block '
      'anchor side intervening outside gap1_px gap2_px prior_immediate two_plus allow_single '
      'all_firm exposure names_windows_row context_sites_row context_edges_row', windows)
write('groups', 'run folio scan panel line segment ink aliases_by_position box_px before after '
      'positions status tentative_ink held_rows exact_book_frequency words_row locations_first_row '
      'locations_last_row photo_source_row', (
          [w, words[w]['folio'], words[w]['scan'], marks[w][0]['panels'], marks[w][0]['line'],
           words[w]['segment'], ink(w), join(m['aliases'].replace(' ', '+') or '-' for m in marks[w]),
           box(w), words[w]['before'], words[w]['after'], len(marks[w]), words[w]['status'],
           join(m['ink'] for m in marks[w] if m['tentative'] == '1'),
           join(r['_n'] for r in held.get(w, [])), frequencies[signature[w]] if w in signature else '',
           words[w]['_n'], marks[w][0]['_n'], marks[w][-1]['_n'], photos[words[w]['scan']]['_n']]
          for w in sorted(groups, key=int)))

pairs, totals, filters = [], [], []
for side, available in accepted.items():
    # Keep side counts and pair counts separate. A single site may contribute both sides.
    mapped = [r for r in roster.values() if r['use'] != 'caption' and r['line']]
    first = [r for r in mapped if r[side] != 'segment edge']
    first_ok = [r for r in first if r[side] == 'eligible']
    full = [a for a in available if a[3]]
    assert len(first_ok) == sum(r[side] == 'eligible' for r in roster.values())
    filters.extend([side, 'sites', condition, n] for condition, n in [
        ('registered', len(roster)),
        ('outside source caption', sum(r['use'] != 'caption' for r in roster.values())),
        ('mapped row', len(mapped)), ('immediate group present', len(first)),
        ('immediate comparable with at least two positions', len(first_ok)),
        ('second group present', second_present[side]),
        ('second comparable with at least two positions', len(full))])
    for a, b in combinations(available, 2):
        w, v, u, ok, clear, dist = a
        x, y, z, ok2, clear2, dist2 = b
        r, s = roster[w], roster[x]
        pairs.append([side, w, x, r['candidate'], s['candidate'], v, y, u, z,
                      int(ok and ok2), int(r['withhold_together'] != s['withhold_together']),
                      int((r['row_slot'], r['segment_slot']) == (s['row_slot'], s['segment_slot'])),
                      int(clear and clear2), int(max(dist, dist2) <= 150),
                      int(signature[w] == signature[x]), int(signature[v] != signature[y]),
                      int(signature[u] == signature[z])])
    for scope, keep in [('two_plus', lambda a: a[3]), ('firm', lambda a: a[3] and a[4]),
                        ('gap_le_150', lambda a: a[3] and a[5] <= 150),
                        ('allow_single', lambda a: True)]:
        for name in ['all', *sorted(source)]:
            xs = [a for a in available if keep(a) and
                  (name == 'all' or roster[a[0]]['candidate'] == name)]
            same, other = [], []
            for a, b in combinations(xs, 2):
                k = 'candidate'
                (same if roster[a[0]][k] == roster[b[0]][k] else other).append((a, b))
            strict = [(a, b) for a, b in same if signature[a[0]] == signature[b[0]]]
            changed = [(a, b) for a, b in strict if signature[a[1]] != signature[b[1]]]
            hits = [(a, b) for a, b in changed if signature[a[2]] == signature[b[2]]]
            totals.append([scope, side, name, len(xs), len({roster[a[0]]['withhold_together'] for a in xs}),
                           len(same), len(strict), len(changed), len(hits),
                           sum(signature[a[2]] == signature[b[2]] for a, b in same),
                           len(other), sum(signature[a[2]] == signature[b[2]] for a, b in other)])
    for branch in ('outside first', 'placement first'):
        remaining = list(combinations(full, 2))
        tests = [('all complete pairs', lambda a, b: True),
                 ('same candidate', lambda a, b: roster[a[0]]['candidate'] == roster[b[0]]['candidate']),
                 ('same recorded anchor details', lambda a, b: signature[a[0]] == signature[b[0]]),
                 ('changed immediate group', lambda a, b: signature[a[1]] != signature[b[1]])]
        if branch == 'placement first':
            tests.extend([
                ('same row and segment slots', lambda a, b: all(
                    roster[a[0]][k] == roster[b[0]][k] for k in ('row_slot', 'segment_slot'))),
                ('different blocks', lambda a, b: roster[a[0]]['withhold_together'] !=
                                                  roster[b[0]]['withhold_together']),
                ('all edges firm', lambda a, b: a[4] and b[4])])
        tests.append(('same second group', lambda a, b: signature[a[2]] == signature[b[2]]))
        for condition, test in tests:
            remaining = [(a, b) for a, b in remaining if test(a, b)]
            filters.append([side, branch, condition, len(remaining)])

write('filters', 'side branch cumulative_filter remaining', filters)
write('pairs', 'side anchor_a anchor_b candidate_a candidate_b intervening_a intervening_b '
      'outside_a outside_b two_plus distinct_blocks same_row_and_segment_slots all_firm '
      'gap_le_150 same_anchor_details intervening_changed same_outside_details', pairs)
write('counts', 'scope side candidate windows blocks same_candidate_pairs same_anchor_details '
      'then_intervening_changed then_same_outside same_outside_any_anchor_details '
      'other_candidate_pairs other_candidate_same_outside', totals)
write('inputs', 'repository_path sha256', ([p.relative_to(analysis.parent),
      hashlib.sha256(p.read_bytes()).hexdigest()] for p in sorted(inputs)))
for r in totals:
    if r[2] == 'all':
        print(*r)

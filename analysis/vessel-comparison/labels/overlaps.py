"""Consecutive shared forms in the primary inscriptions shown on the cards."""
from collections import defaultdict
from html import escape
from itertools import combinations


def windows(sequences, owners, size):
    groups = defaultdict(list)
    for w, seq in sequences.items():
        for i in range(len(seq) - size + 1):
            part = seq[i:i + size]
            if None not in part:
                groups[part].append((w, i))
    return [hits for hits in groups.values() if len({owners[w] for w, i in hits}) > 1]


def totals(groups, owners, inside=None):
    pairs = set()
    for hits in groups:
        ids = {owners[w] for w, i in hits if inside is None or w in inside}
        pairs.update(combinations(sorted(ids), 2))
    return len({v for pair in pairs for v in pair}), len(pairs)


def comparison(owners, marks, matches, inside, original):
    whole = {w: tuple((m['code'], m.get('slants')) if m['code'] and not m['tentative']
                      else None for m in marks[w]) for w in owners}
    parts = {w: tuple(m[1] if m[1] != '?' and not m[4] else None
                      for m in matches[w][0]) for w in owners}
    # The revised runs contain no composites, so the two views coincide there.
    for w in marks:
        if marks[w] is not original[w]:
            assert all(m['code'] != 'G13' for m in marks[w])
            parts[w] = tuple(g[0] if g else None for g in whole[w])
    exact = {owners[w] for w, seq in parts.items() if None not in seq and
             any(seq == other and owners[w] != owners[t] for t, other in parts.items())}
    complete = {owners[w] for w, seq in parts.items() if None not in seq}
    rows, listings = [], []
    for n in range(2, 6):
        groups = windows(whole, owners, n)
        expanded = windows(parts, owners, n)
        count, pairs = totals(groups, owners)
        inner, _ = totals(groups, owners, inside)
        split, _ = totals(expanded, owners)
        rows.append(f'<tr><th scope="row">{n}+</th><td>{count}</td><td>{pairs}</td>'
                    f'<td>{inner}</td><td>{split}</td></tr>')
        if not groups:
            continue
        lines = []
        for hits in groups:
            members = []
            changed = False
            for w, i in hits:
                mm = marks[w]
                tokens = [escape((m.get('formToken') or m['token']) if m['code'] and
                                 not m['tentative'] else '?') for m in mm]
                left, mid, right = (''.join(t) for t in (tokens[:i], tokens[i:i+n], tokens[i+n:]))
                site = 'inside' if w in inside else 'beside'
                revised = any(m.get('proposed') for m in mm[i:i+n])
                changed |= revised
                tag = ' · proposed' if revised else ''
                members.append(f'<a href="#{owners[w]}">{owners[w]} · {site}{tag} '
                               f'<span class="forms">{left}<mark>{mid}</mark>{right}</span></a>')
            lines.append((changed, '<div>' + ''.join(members) + '</div>'))
        lines = [line for _, line in sorted(lines, key=lambda row: not row[0])]
        opened = ' open' if n == 4 else ''
        listings.append(f'<details{opened}><summary>{n} consecutive groups · {len(groups)} shared sequences'
                        f'</summary>{"".join(lines)}</details>')
    return f"""<p>{len(complete)} canisters have at least one run with every position assigned in this comparison.
    <strong>{len(exact)} share a complete run</strong> with another canister.</p>
    <table><thead><tr><th>Groups</th><th>Canisters</th><th>Pairs</th><th>Inside only</th><th>Canisters with G13 expanded</th></tr></thead>
    <tbody>{''.join(rows)}</tbody></table>
    <p>Each row counts distinct canisters and pairs sharing at least that many consecutive groups.
    Select a canister to see the photograph. The shared signs are highlighted.</p>
    {''.join(reversed(listings))}"""


def render(owners, marks, matches, enclosed, symbols, edits, v26_trials):
    inside = set(enclosed)
    assert inside <= owners.keys()
    book = {w: marks[w] for w in owners}

    def proposal(code):
        return dict(code=code, token=symbols[code], tentative=False, proposed=True)

    revised = book.copy()
    for w, changes in edits.items():
        revised[w] = book[w].copy()
        for i, code in changes.items():
            assert not book[w][i]['code'], (w, i)
            revised[w][i] = proposal(code)

    controls, panels = [], []
    for label, codes in zip('AB', v26_trials, strict=True):
        trial = {**revised, '17610401': [proposal(code) for code in codes]}
        signs = escape(''.join(symbols[c] for c in codes))
        controls.append((label, f'V26 · {label} <span class="forms">{signs}</span>', trial))
    controls.append(('book', 'Visual book · original counts', book))
    choices = []
    for mode, title, source in controls:
        checked = ' checked' if mode == 'A' else ''
        choices.append(f'<input type="radio" name="comparison" id="mode-{mode}"{checked}>'
                       f'<label for="mode-{mode}">{title}</label>')
        panels.append(f'<section class="results" id="results-{mode}">'
                      f'{comparison(owners, source, matches, inside, book)}</section>')
    return f"""<details class="overlaps" id="overlaps"><summary>Shared signs between canisters · consecutive groups</summary>
    <p>{len(set(owners.values()))} of 45 canisters have candidate inscriptions. Both revised counts use the proposed readings for
    <a href="#V06">V06</a>, <a href="#V22">V22</a>, <a href="#V23">V23</a> and <a href="#V24">V24</a>.
    Position four on V24 stays open. Choose one reading of <a href="#V26">V26</a> at a time.</p>
    <p><a href="positions.html"><strong>Compare four photographs · What changes at signs three and five?</strong></a> · <a href="contrast.html">See the tests</a></p>
    <p>V03 and V06 now share their last three groups, as do V24 and V44. Only reading B gives V26 a four-group match with V17.
    Matches that use a proposed sign appear first and carry the label “proposed”.</p>
    <details><summary>How the groups are counted</summary>
    <p>Signs must occur in the same order within one run. An unresolved position breaks a match.
    Tip variants count together. G13 counts as one group with matching slant count, except in the last column.
    Expanding G13 gives V12 and V13 five shared positions from three whole groups.
    “Inside only” counts canisters sharing a sequence inside both outlines. Other counts include nearby writing.
    Short matches can occur by chance.</p></details>
    {''.join(choices)}{''.join(panels)}</details>"""

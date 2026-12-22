"""Rebuild the editorial links only. Run with Python 3, no downloads.

Use the site's own pair eligibility and proposed divisions, before consulting
its strict list. Preserve literal strings from pages.json. No comma joining,
splitting, alternative selection, character substitution or markup removal.
Both editions must supply the same complete label and the same adjacent
pair in a common prose locus outside the source leaf. Only a dot counts
between tokens. A bar ends a stretch. No alignment of strokes is implied.

The P0-only reconstruction reproduces the published list. Other matching
P-prefixed types are recorded separately. The first_* edition columns are
the site's single-edition examples, which need not be common to both.
In links.tsv, stretch/start gives one-based indices within a line and
within a stretch. Multiple possible positions are separated by a space.
"""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "originals"
for path in ("labels.js", "data/labels.json", "data/pages.json"):
    assert (SITE / path).read_bytes() == (
        HERE.parent / "originals/repo/site/public/voynich" / path
    ).read_bytes(), path

bank = json.loads((SITE / "data/labels.json").read_bytes())
pages = json.loads((SITE / "data/pages.json").read_bytes())


def index(edition):
    rows = {}
    for page in pages:
        for folio, lines in page.get(edition, {}).items():
            for number, kind, text in lines:
                loc = f"{folio[1:]}.{number}"
                # The same panel can be included with multiple scans.
                saved = rows.setdefault(loc, (kind, text))
                assert saved == (kind, text), loc
    return rows


def leaf(loc):
    return re.match(r"[0-9]+", loc)[0]


def stretches(text):
    return [s.strip().split(".") for s in text.split("|")]


def pairs(text):
    return {pair for s in stretches(text) for pair in zip(s, s[1:])}


def positions(text, pair):
    """One-based stretch and first token, counted within that stretch."""
    hits = [(j, k) for j, s in enumerate(stretches(text), 1)
            for k, p in enumerate(zip(s, s[1:]), 1) if p == pair]
    return " ".join(f"{j}/{k}" for j, k in hits)


def write(name, columns, rows):
    with (HERE / name).open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(columns.split())
        writer.writerows(rows)


zl, it = index("zl"), index("it")
common = defaultdict(set)
for loc in zl.keys() & it.keys():
    kind, text = zl[loc]
    if kind.startswith("P") and kind == it[loc][0] and loc[0].isdigit():
        for pair in pairs(text) & pairs(it[loc][1]):
            common[pair].add(loc)

tables = [{r[0]: r for r in bank[ed][mode]["table"]} for ed, mode in
          (("ZL", "join"), ("IT", "join"), ("ZL", "split"))]
forms, rebuilt, candidates, links = {}, {}, [], []
for loc in sorted(tables[0].keys() & tables[1].keys()):
    _, section, raw, parts, _, witnesses = tables[0][loc]
    other = tables[1][loc]
    if not witnesses or not other[5] or other[1:4] != [section, raw, parts]:
        continue
    if not (zl[loc][0].startswith("L") and zl[loc] == it[loc]
            and zl[loc][1] == raw == "".join(parts)):
        continue
    assert tables[2][loc][2:4] == [raw, parts]
    form = forms.setdefault(raw, loc)  # Representative locus in lexical order.
    pair = tuple(parts)
    hits = sorted(r for r in common[pair] if leaf(r) != leaf(loc))
    main = [r for r in hits if zl[r][0] == "P0"]
    if main:
        rebuilt[loc] = main
    candidates.append((loc, section, form, len(main), " ".join(r for r in hits if r not in main),
                       *(t[loc][5][2] for t in tables)))
    for r in main:
        z, i = zl[r][1], it[r][1]
        joined = all(any(raw in s for s in stretches(text)) for text in (z, i))
        links.append((loc, r, form, positions(z, pair), positions(i, pair),
                      int(z == i), int(joined), int([loc, r] in bank["plates"])))

assert rebuilt == bank["firm"]
write("candidates.tsv", "label section first_same_label links extra_P_rows "
      "first_ZL_join first_IT_join first_ZL_split", candidates)
write("links.tsv", "label prose first_same_label ZL_stretch/start IT_stretch/start "
      "identical_full_row joined_also_in_both plate", links)
print(f"{len(candidates)} eligible labels, {len(forms)} distinct spellings")
print(f"{len(rebuilt)} hits, {len({x[2] for x in links})} distinct spellings, "
      f"{len(set(map(leaf, rebuilt)))} source leaves")
print(f"{len(links)} links, {len({x[1:3] for x in links})} distinct spelling/row pairs, "
      f"{len({x[1] for x in links})} prose rows on {len({leaf(x[1]) for x in links})} leaves")

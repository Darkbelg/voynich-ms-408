"""Exploratory historical control. No MS 408 data. Run with --check to verify outputs."""
from collections import Counter, defaultdict
from csv import DictReader, writer
from io import StringIO
from itertools import combinations, groupby
from pathlib import Path
import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
here = Path(__file__).resolve().parent
src = here.parents[5] / "recipe-parallels/english"


def read(name):
    with (src/name).open() as f:
        return list(DictReader(f, delimiter="\t"))


def write(name, columns, rows):
    buf = StringIO()
    w = writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(columns.split())
    w.writerows(rows)
    dest = here/name
    if args.check:
        if dest.read_bytes() != buf.getvalue().encode():
            raise SystemExit(f"Unexpected result in {dest}")
    else:
        dest.write_text(buf.getvalue())


data = read("entries.tsv")
audit = {r["chapter_id"]: r for r in read("audit.tsv")}
lists = {}
for k, rows in groupby(enumerate(data, 2), key=lambda t: t[1]["chapter_id"]):
    assert k not in lists
    lists[k] = tuple((n, r["ingredient"]) for n, r in rows)
    assert len(lists[k]) == int(audit[k]["entries"])
assert len(data) == 3548 and lists.keys() == audit.keys() and len(lists) == 421
terms = {k: tuple(x for _, x in v) for k, v in lists.items()}
letters = {k for k in lists if audit[k]["exclusion"] == "lettered subdivision"}
counts = Counter(terms[k] for k in lists if k not in letters)
duplicates = {k for k in lists if k not in letters and counts[terms[k]] > 1}
keep = [k for k in lists if k not in letters | duplicates]
assert (len(letters), len(duplicates), len(keep)) == (44, 10, 367)
write("excluded.tsv", "id chapter_id reason same_ordered_list_ids", [
    [audit[k]["index"], k, "subdivision" if k in letters else "exact duplicate",
     " ".join(audit[n]["index"] for n in lists if n != k and terms[n] == terms[k])]
    for k in lists if k not in keep])


def heading(k):
    # Keep subdivisions and repeated chapter titles in the same partition.
    return k.partition("_")[0].strip()


def locator(n):
    r = data[n-2]
    return r["pdf_page"] + "." + r["row_excluding_headings"]


def pack(values):
    return " | ".join(sorted(values))


def compare(keys, terminal):
    by_middle, by_prefix = defaultdict(list), defaultdict(list)
    for k in keys:
        line = lists[k][0][0]
        v = terms[k]
        for i in range(len(v)-2):
            if terminal and i != len(v)-3:
                continue
            a, b, x = v[i:i+3]
            by_middle[heading(k), b].append((k, line+i, a, x))
            by_prefix[a, b].append((k, line+i, x))
    cases = []
    for (topic, b), items in by_middle.items():
        for (k, m, a, x), (l, n, d, y) in combinations(items, 2):
            if k == l or a == d:
                continue
            # Use only other headings for the forecast. Never condition eligibility on x==y.
            left, right = [[(i, z) for key, i, z in by_prefix[q, b] if heading(key) != topic]
                           for q in (a, d)]
            for i, _ in left + right:
                assert heading(data[i-2]["chapter_id"]) != topic
            p, q = {z for i, z in left}, {z for i, z in right}
            shared = p & q
            cases.append([m, n, k, l, locator(m), locator(n), a, d, b,
                          " ".join(str(i) for i, _ in left), " ".join(str(i) for i, _ in right),
                          pack(p), pack(q), pack(shared), len(p), len(q), len(shared), x, y,
                          int(x == y), int(len(shared) == 1 and x == y and x in shared)])
    return sorted(cases)


summary = []
for rule, keys, terminal in [
        ("main", keep, False),
        ("without_Lienteria", [k for k in keep if heading(k) != "De Lienteria"], False),
        ("terminal_only", keep, True), ("all_IDs", lists, False)]:
    cases = compare(keys, terminal)
    if rule == "main":
        write("cases.tsv", "line1 line2 id1 id2 start1 start2 A D B other_start_lines_AB "
              "other_start_lines_DB following_AB following_DB intersection n_AB n_DB n_shared "
              "actual_X actual_Y equal correct_singleton", cases)
    covered = [r for r in cases if r[14] and r[15]]
    singles = [r for r in covered if r[16] == 1]
    hard = [r for r in singles if min(r[14:16]) >= 2]
    summary.append([rule, len(keys), len(set(map(heading, keys))), len(cases),
                    sum(r[-2] for r in cases), len(covered), sum(r[-2] for r in covered),
                    len(singles), sum(r[-2] for r in singles), sum(r[-1] for r in singles),
                    len(hard), sum(r[-1] for r in hard)])
write("summary.tsv", "selection lists headings comparisons actual_equal covered covered_equal "
      "singleton singleton_equal singleton_correct both_ambiguous_singleton both_ambiguous_correct", summary)
for r in summary:
    print(*r)

"""Reproduce the two-clue historical control. Pass --check to verify without writing."""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from io import StringIO
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGLISH = HERE.parents[2] / "recipe-parallels/english"
CONTROL = HERE.parents[2] / "rescan/distinct/retry/prior-work/plan/control"
INPUTS = {
    HERE / "protocol.md": "3364fc7876df92880b54d8c5da0fc0be50a11cd76a2220b7cd70bec654f3d8fa",
    ENGLISH / "entries.tsv": "9989f2824c4179a45de3326bd63eb90a31e31032c0d6cb0c192e2b30c865a40e",
    ENGLISH / "audit.tsv": "5ab33ad0f87866969058fe7a79a2d9d441866f9d9f9e87acf865dec7a752d3c6",
    ENGLISH / "correspondence.tsv": "463f243214d11733ea015014c3dfb44584795dd0d4153230a46a76bce36b2d4b",
    CONTROL / "excluded.tsv": "26c3100dc35c535ed5ea3925c7bdb6fa87fb7c9d695b28d2f8b0993cdc29e2cb",
}


def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def publish(name, items, check):
    stream = StringIO()
    table = csv.DictWriter(stream, fieldnames=items[0], delimiter="\t", lineterminator="\n")
    table.writeheader()
    table.writerows(items)
    result = stream.getvalue().encode()
    if check:
        if result != (HERE / name).read_bytes():
            raise SystemExit(f"Results differ in {name}")
    else:
        (HERE / name).write_bytes(result)


def load_lists():
    audit = {int(r["index"]): r for r in rows(ENGLISH / "audit.tsv")}
    ids = {r["chapter_id"]: i for i, r in audit.items()}
    ordered = defaultdict(list)
    for line, r in enumerate(rows(ENGLISH / "entries.tsv"), 2):
        i = ids[r["chapter_id"]]
        ordered[i].append((r["ingredient"], line, r["pdf_page"] + "." + r["row_excluding_headings"]))
    assert len(ordered) == len(ids) == len(audit) == 421
    assert sum(map(len, ordered.values())) == 3548
    for i, items in ordered.items():
        assert int(audit[i]["entries"]) == len(items)
    sequence = {i: tuple(x[0] for x in items) for i, items in ordered.items()
                if audit[i]["exclusion"] != "lettered subdivision"}
    counts = Counter(sequence.values())
    keep = sorted(i for i, s in sequence.items() if counts[s] == 1)
    assert len(sequence) == 377 and len(keep) == 367
    assert set(audit) - set(keep) == {int(x["id"]) for x in rows(CONTROL / "excluded.tsv")}

    glossed = defaultdict(list)
    for r in rows(ENGLISH / "correspondence.tsv"):
        i = int(r["id"].removeprefix("english-"))
        pos = len(glossed[i])
        name, _, loc = ordered[i][pos]
        assert int(r["position"]) == pos + 1 and r["normalized_name"] == name
        assert loc == r["page"] + "." + r["row"]
        glossed[i].append(r["counted_as_botanical"] == "1" and bool(r["gloss"]) and "?" not in r["gloss"])
    assert len(glossed) == 195
    assert all(len(ordered[i]) == len(flags) for i, flags in glossed.items())
    test = {i: [entry for entry, ok in zip(ordered[i], glossed[i]) if ok]
            for i in keep if i in glossed}
    assert all(len(set(sequence[i])) == len(sequence[i]) for i in test)
    titles = {i: audit[i]["chapter_id"] for i in keep}
    return titles, ordered, test


def forecast(training, clues, terms, ordered):
    # Only training lists and the two literal clues enter the calculations.
    frequency = Counter()
    companions = [set(), set()]
    evidence = [[], []]
    for i in training:
        frequency.update(terms[i])
        for side, clue in enumerate(clues):
            if clue in terms[i]:
                companions[side].update(terms[i])
                evidence[side].extend(str(n) for name, n, loc in ordered[i] if name == clue)
    for clue in clues:
        frequency.pop(clue, None)
    for options in companions:
        options.difference_update(clues)
    peak = max(frequency.values())
    top = sorted(name for name, n in frequency.items() if n == peak)
    return companions, evidence, top, peak


def compare(titles, ordered, test):
    headings = {i: title.partition("_")[0].strip() for i, title in titles.items()}
    terms = {i: {entry[0] for entry in ordered[i]} for i in titles}
    cases = []
    seen = set()
    cross = single = 0
    for a, b in combinations(test, 2):
        pair = frozenset([headings[a], headings[b]])
        if len(pair) < 2:
            continue
        cross += 1
        shared = terms[a] & terms[b]
        if len(shared) != 1:
            continue
        single += 1
        hints = [next((item for item in test[i] if item[0] not in terms[j]), None)
                 for i, j in [(a, b), (b, a)]]
        if None in hints:
            continue
        clues = [hint[0] for hint in hints]
        training = [i for i in titles if headings[i] not in pair]
        sets, evidence, top, peak = forecast(training, clues, terms, ordered)
        common = sets[0] & sets[1]
        answer = next(iter(common)) if len(common) == 1 else ""
        actual, = shared
        row = dict(first_for_headings=int(pair not in seen), training_lists=len(training))
        seen.add(pair)
        for side, i in enumerate([a, b]):
            clue, line, loc = hints[side]
            _, target_line, target_loc = next(x for x in ordered[i] if x[0] == actual)
            row.update({f"{key}_{side+1}": value for key, value in dict(
                id=i, title=titles[i], clue=clue, clue_line=line, clue_page_row=loc,
                target_line=target_line, target_page_row=target_loc,
                other_clue_lines=" ".join(evidence[side]), candidates=len(sets[side])).items()})
        row.update(covered=int(all(sets)), intersection_size=len(common),
                   intersection=" | ".join(sorted(common)), prediction=answer, shared=actual,
                   shared_in_intersection=int(actual in common), correct=int(answer == actual),
                   both_narrowed=int(bool(answer) and min(map(len, sets)) > 1),
                   frequent=top[0], training_frequency=peak, tied_for_first=len(top),
                   frequent_correct=int(actual == top[0]))
        cases.append(row)
    funnel = dict(lookup_lists=len(titles), lookup_headings=len(set(headings.values())),
                  test_lists=len(test), test_headings=len({headings[i] for i in test}),
                  cross_heading_pairs=cross, one_shared=single, lacking_clue=single-len(cases),
                  eligible=len(cases), heading_pairs=len(seen))
    return cases, funnel


def summarize(cases):
    for selection in ("all", "first_per_heading_pair"):
        group = [r for r in cases if selection == "all" or r["first_for_headings"]]
        for subset, selected in [
            ("eligible", group),
            ("covered", [r for r in group if r["covered"]]),
            ("no_intersection", [r for r in group if not r["intersection_size"]]),
            ("multiple", [r for r in group if r["intersection_size"] > 1]),
            ("unique", [r for r in group if r["prediction"]]),
            ("unique_both_narrowed", [r for r in group if r["both_narrowed"]]),
        ]:
            yield dict(selection=selection, subset=subset, pairs=len(selected),
                       shared_in_intersection=sum(r["shared_in_intersection"] for r in selected),
                       predictions=sum(bool(r["prediction"]) for r in selected),
                       correct=sum(r["correct"] for r in selected),
                       frequent_correct=sum(r["frequent_correct"] for r in selected),
                       both_correct=sum(r["correct"] and r["frequent_correct"] for r in selected),
                       frequency_ties=sum(r["tied_for_first"] > 1 for r in selected))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, digest in INPUTS.items():
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit(f"Input changed in {path}")
    cases, funnel = compare(*load_lists())
    summary = list(summarize(cases))
    publish("selection.tsv", [funnel], args.check)
    publish("cases.tsv", cases, args.check)
    publish("summary.tsv", summary, args.check)
    print(funnel)
    for row in summary:
        print(*row.values())

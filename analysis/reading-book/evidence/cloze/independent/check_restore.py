"""Rebuild restorations from readings.js, then verify every field in restore.tsv.

Use python3 -B check_restore.py from this directory. The CSVs are outputs
of the independent calculation. No leads list is used for selection.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from csv import DictReader, DictWriter
import json

from recount import HERE, BOOK, OMIT, RESERVED, SECOND, fragments


def groups(pages):
    for page in pages:
        scan = page["scan"]
        sample = ("reserve" if scan in RESERVED else "second" if scan in SECOND
                  else "omit" if scan in OMIT else "train")
        if sample == "omit":
            continue
        row = {}
        parts = defaultdict(list)
        for line, kind, runs in page["lines"]:
            for run in runs:
                for part in run[-1]:
                    row[part[0]] = line
                    parts[part[0]].append(part)
        for sites in fragments(page):
            for start in range(2, len(sites)-3):
                if not 20 <= sites[start][2] - sites[start-1][3] <= 150:
                    continue
                for stop in range(start+1, min(start+7, len(sites)-1)):
                    distance = sites[stop][2] - sites[stop-1][3]
                    if -25 <= distance < 20:
                        continue
                    if 20 <= distance <= 150 and stop >= start+2:
                        flanks = sites[start-2:start] + sites[stop:stop+2]
                        if all(s[1] for s in flanks):
                            word = sites[start:stop]
                            holes = [s[0] for s in word if not s[1]]
                            if not holes or (sample != "train" and len(holes) == 1
                                             and all(x[1] == "?" for x in parts[holes[0]])):
                                yield sample, scan, row[word[0][0]], sites[start-1:stop+1], parts, page["label"]
                    break


def assemble(pages):
    index = defaultdict(list)
    tasks = []
    ntrain = 0
    for sample, scan, line, block, parts, label in groups(pages):
        ids = tuple(x[0] for x in block)
        word = tuple(x[1] for x in block[1:-1])
        if sample == "train":
            ntrain += 1
            for n in range(4):
                for i in range(len(word)+1-n):
                    key = word[:i], word[i+n:]
                    span = block[i+n+1][2] - block[i][3]
                    bounds = ids[i:i+n+2]
                    index[key].append((span, word[i:i+n], scan, line, label, bounds,
                                       ids[1], ids[-2], block[i][3], block[i+n+1][2]))
        else:
            for i, site in enumerate(word):
                if site and None in word:
                    continue
                span = block[i+2][2] - block[i][3]
                tasks.append((sample, scan, line, ids[1:-1], word, i, span))
    print("Physical groups used in training", ntrain)
    return index, tasks


def evaluate(index, tasks):
    rows = []
    matches = []
    for sample, scan, line, ids, word, i, span in tasks:
        context = word[:i], word[i+1:]
        examples = index[context]
        counts = Counter(v[0] for _, v, *_ in examples if len(v) == 1)
        if not counts:
            continue
        peak = max(counts.values())
        if peak < 10 or Fraction(peak, counts.total()) < Fraction(4,5):
            continue
        winners = [v for v in counts if counts[v] == peak]
        assert len(winners) == 1
        guess = winners[0]
        categories = Counter()
        for d, v, s, r, label, bounds, first, last, left, right in examples:
            if not span-10 <= d <= span+10:
                continue
            if len(v) == 1:
                categories["same" if v[0] == guess else "other"] += 1
            else:
                categories["multi" if v else "empty"] += 1
                if ids[i] == 76015007:
                    record = dict(scan=s, folio=label, row=r, first=first, last=last,
                                  left_ink=bounds[0], left_x2=left, right_ink=bounds[-1],
                                  right_x1=right, span=d, locations=len(v))
                    for pos in range(1, 4):
                        record[f"ink_{pos}"] = bounds[pos] if pos <= len(v) else ""
                        record[f"group_{pos}"] = "+".join(v[pos-1]) if pos <= len(v) else ""
                    matches.append(record)
        rows.append(dict(sample=sample, status="assigned" if word[i] else "unknown", ink=ids[i],
                         scan=scan, row=line, first=ids[0], last=ids[-1], length=len(ids),
                         pos=i+1, span=span, guess="+".join(guess), support=peak,
                         possible=counts.total(), same=categories["same"], empty=categories["empty"],
                         other=categories["other"], multi=categories["multi"],
                         hit=Fraction(word[i] in winners, len(winners)) if word[i] else ""))
    return rows, matches


def narrow(row):
    close = sum(row[name] for name in ("same", "other", "empty", "multi"))
    return row["same"] >= 5 and Fraction(row["same"], close) >= Fraction(4, 5)


def write(name, rows):
    with (HERE/name).open("w", newline="", encoding="utf-8") as file:
        writer = DictWriter(file, fieldnames=rows[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    raw = BOOK.read_text(encoding="utf-8")
    pages = json.JSONDecoder().raw_decode(raw, raw.index("{"))[0]["pages"]
    rows, matches = evaluate(*assemble(pages))
    for r in matches:
        page = pages[r["scan"] - 1]
        r["local"] = str(BOOK.parents[2] / page["source"])
        r["yale"] = page["yale"]
        for i in range(1, 4):
            boxes = [part[-1] for line, _, runs in page["lines"] if line == r["row"]
                     for run in runs for part in run[-1] if part[0] == r[f"ink_{i}"]]
            r[f"boxes_{i}"] = " | ".join(" ".join(map(str, box)) for box in boxes)
    write("matches-76015007.tsv", matches)
    summary = []
    for sample in ("reserve", "second", "combined"):
        for test in ("strong", "strong_and_nearby"):
            group = [r for r in rows if (sample == "combined" or sample == r["sample"])
                     and (test == "strong" or narrow(r))]
            assigned = [r for r in group if r["status"] == "assigned"]
            unknown = [r for r in group if r["status"] == "unknown"]
            hits = sum(r["hit"] for r in assigned)
            summary.append(dict(sample=sample, test=test, assigned=len(assigned), hits=hits,
                                hit_fraction=hits/len(assigned), percent=f"{100*float(hits)/len(assigned):.4f}",
                                unknown=len(unknown), unknown_ids=" ".join(str(r["ink"]) for r in unknown)))
    write("restore-summary.tsv", summary)
    with (HERE.parent/"restore.tsv").open(encoding="utf-8") as file:
        reported = list(DictReader(file, delimiter="\t"))
    def keyed(records):
        result = {int(r["ink"]): {k: str(v) for k,v in r.items()} for r in records}
        assert len(result) == len(records)
        return result
    expected, actual = keyed(rows), keyed(reported)
    assert expected.keys() == actual.keys(), expected.keys() ^ actual.keys()
    for ink in expected:
        assert expected[ink] == actual[ink], (expected[ink], actual[ink])
    print("Matching records", len(rows), "fields per record", len(rows[0]))


if __name__ == "__main__":
    main()

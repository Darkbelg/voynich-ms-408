"""List every next entry in the published Lylye table for the two proposed pairs.

The pairs and the example on p. 83 were known beforehand. The comparison is
descriptive. It neither learns readings from MS 408 nor uses a transcription of it.
"""
import csv
from pathlib import Path
from itertools import groupby

HERE = Path(__file__).resolve().parent
TABLE = HERE.parents[3] / "recipe-parallels/english/entries.tsv"


def main():
    with TABLE.open() as src:
        rows = list(enumerate(csv.DictReader(src, delimiter="\t"), start=2))
    lists = [(title, list(items)) for title, items in
             groupby(rows, key=lambda row: row[1]["chapter_id"])]
    assert len(rows) == 3548 and len(lists) == len(set(t for t, _ in lists)) == 421
    results = []
    for title, items in lists:
        for i, (line, a) in enumerate(items[:-1]):
            b = items[i+1][1]
            first, second = a["ingredient"], b["ingredient"]
            if "absinthium" not in second.split():
                continue
            for name in ("mente", "plantago"):
                if name not in first.split():
                    continue
                juice = first == "juse of " + name and second == "juse of absinthium"
                item = items[i+2][1] if i+2 < len(items) else None
                results.append(dict(
                    plant=name, both_juices=int(juice), entry_line=line, chapter_id=title,
                    start_page_row=a["pdf_page"] + "." + a["row_excluding_headings"],
                    first=first, second=second, next=item["ingredient"] if item else "",
                    next_page_row=(item["pdf_page"] + "." + item["row_excluding_headings"]) if item else "",
                ))
    with (HERE/"continuations.tsv").open("w") as out:
        writer = csv.DictWriter(out, fieldnames=results[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)
    for juices_only in [True, False]:
        possibilities = []
        for plant in ("mente", "plantago"):
            matches = [r for r in results if r["plant"] == plant and
                       (not juices_only or r["both_juices"])]
            following = {r["next"] for r in matches if r["next"]}
            print("juices" if juices_only else "names", plant, len(matches),
                  "pairs,", sum(not r["next"] for r in matches), "last in list,", sorted(following))
            possibilities.append(following)
        print("Shared next entry", sorted(set.intersection(*possibilities)))


if __name__ == "__main__":
    main()

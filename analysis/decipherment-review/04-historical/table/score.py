"""Reproduce rule.md offline with Python 3."""
import csv, html, re
from pathlib import Path
from collections import Counter

root = Path(__file__).parent
page = (root / "edition.html").read_text().split("</main>")[0]
parts = re.split(r'<p class="mb-6">\[(\d{3}[rv])\]</p>', page)
map_value = {"calida": "frigidis", "frigida": "calidis"}
anchors = ["electio", "iuuamentum", "nocumentum", "remotio nocumenti", "quid generat"]
with (root / "results.csv").open("w", newline="") as out:
    table = csv.writer(out)
    table.writerow(["folio", "after_complexio", "predicted", "first_missing_anchor", "after_conuenit_magis", "chain", "phrase_alone"])
    stats = Counter()
    for fol, block in zip(parts[1::2], parts[2::2]):
        if not "061r" <= fol <= "080v":
            continue
        body = block.split("</p>", 1)[1]
        text = html.unescape(re.sub(r"<[^>]*>", "", body)).lower()
        words = " " + " ".join(re.findall(r"[^\W\d_]+", text)) + " "
        passage = " " + words.partition(" complexio ")[2].partition(" complexio ")[0] + " "
        first = (passage.split() or [""])[0]
        guess = map_value.get(first, "")
        remainder = passage
        missing = ""
        for anchor in anchors:
            _, found, tail = remainder.partition(" " + anchor + " ")
            if not found:
                missing = anchor
                remainder = ""
                break
            remainder = " " + tail
        observed = (passage.partition(" conuenit magis ")[2].split() or [""])[0]
        for name, target in [("chain", remainder), ("phrase", passage)]:
            for rule, value in [("rule", guess), ("constant1", "frigidis"), ("constant2", "calidis")]:
                hit = bool(value and (" conuenit magis " + value + " ") in target)
                stats[name, rule] += hit
                if rule == "rule":
                    if name == "chain":
                        chain = hit
                    else:
                        phrase = hit
        table.writerow([fol, first, guess, missing, observed, int(chain), int(phrase)])
    print(stats)

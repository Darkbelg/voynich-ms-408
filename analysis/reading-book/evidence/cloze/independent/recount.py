"""Recount the pooled cloze scores directly from the published reading book.

Run with Python 3.10+ from any working directory. Regenerates recount.tsv.
Each physical site is one tuple, including all its expanded parts. The
variant tags are ignored. The test samples always use physical boundaries.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import groupby
from pathlib import Path
import csv
import json


HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2] / "readings.js"
RESERVED = {37,38,39,40,73,74,75,76,101,102,103,104,119,120,131,132,
            145,146,147,148,167,168,175,176,191,192,199,200}
SECOND = {15,16,17,18,53,54,55,56,89,90,91,92,113,114,115,116,139,
          140,141,142,161,162,163,187,188,189,190,201,202,203,204}
OMIT = {128,129,130,132,156,164,165,171,179,181} | RESERVED | SECOND


def fragments(page):
    """Align trial marks to the final part of each site and retain straight text."""
    marks = iter(page["evidence"])
    divisions = iter(page["divisions"])
    for _, kind, runs in page["lines"]:
        pieces = []
        disputed = "inside" in [next(divisions) for _ in runs]
        for _, _, _, _, starts_piece, symbols in runs:
            if not pieces or starts_piece:
                pieces.append([])
            for symbol in symbols:
                mark = next(marks)
                pieces[-1].append((symbol, mark))
        if kind != "line" or disputed:
            continue
        for piece in pieces:
            sites = []
            for ink, parts in groupby(piece, key=lambda x: x[0][0]):
                signs, proposals = zip(*parts)
                assert all(x[0] == "none" for x in proposals[:-1])
                glyphs = tuple(x[1] for x in signs)
                assert "G13" not in glyphs
                if "?" in glyphs or any(x[4] for x in signs):
                    glyphs = None
                sites.append((ink, glyphs, min(x[5][0] for x in signs),
                              max(x[5][2] for x in signs), proposals[-1][:2]))
            assert len({site[0] for site in sites}) == len(sites)
            yield sites
    assert next(marks, None) is None
    assert next(divisions, None) is None


def windows(pages):
    for page in pages:
        scan = page["scan"]
        sample = ("reserved" if scan in RESERVED else "second" if scan in SECOND
                  else "omit" if scan in OMIT else "train")
        if sample == "omit":
            continue
        for sites in fragments(page):
            forms = tuple(site[1] for site in sites)
            gaps = [b[2] - a[3] for a, b in zip(sites, sites[1:])]
            for i in range(2, len(sites) - 3):
                for j in range(i + 2, min(len(sites) - 1, i + 7)):
                    if None in forms[i-2:j+2]:
                        continue
                    physical = (20 <= gaps[i-1] <= 150 and 20 <= gaps[j-1] <= 150
                                and all(-25 <= x < 20 for x in gaps[i:j-1]))
                    trial = (sites[i-1][4][0] == sites[j-1][4][0] == "space"
                             and all(site[4] == ["none", "joined"] for site in sites[i:j-1]))
                    if physical or (trial and sample == "train"):
                        yield sample, physical, trial, (forms[i:j], forms[i-1],
                                                       forms[j], forms[i-2], forms[j+1])


class Fit:
    def __init__(self):
        self.freq = defaultdict(Counter)
        self.ends = defaultdict(set)
        self.cache = {}

    def add(self, answer, l1, r1, l2, r2):
        k = len(answer)
        for key in [(k,), (k,l1,r1), (k,l1,r1,l2,r2)]:
            self.freq[key][answer] += 1
        self.ends[k, answer[0], answer[-1]].add(answer)

    def winners(self, key, endpoints):
        """Rank with integer numerators so exact ties survive smoothing.

        For each extra pair of flanks, replace n/d by
        (d * count + 10 * n) / (d * (total + 10)).
        At a fixed context and depth, the denominator is common to all groups.
        """
        if (key, endpoints) in self.cache:
            return self.cache[key, endpoints][2]
        if len(key) == 1:
            counts = self.freq[key]
            groups = counts if endpoints is None else self.ends[endpoints]
            nums = {word: counts[word] for word in groups}
            denom = sum(counts.values())
        else:
            prev, d, _ = self.cache[key[:-2], endpoints]
            counts = self.freq.get(key)
            if not counts:
                self.cache[key, endpoints] = self.cache[key[:-2], endpoints]
                return self.cache[key, endpoints][2]
            nums = {word: d * counts[word] + 10 * val for word, val in prev.items()}
            denom = d * (sum(counts.values()) + 10)
        best = max(nums.values(), default=0)
        tied = {word for word, val in nums.items() if val == best}
        # Only the first two layers are used as priors.
        if len(key) <= 3:
            self.cache[key, endpoints] = nums, denom, tied
        return tied


def recount():
    raw = BOOK.read_text(encoding="utf-8")
    pages = json.JSONDecoder().raw_decode(raw, raw.index("{"))[0]["pages"]
    fits = {"physical": Fit(), "trial": Fit()}
    tests = defaultdict(list)
    for sample, physical, trial, window in windows(pages):
        if sample == "train":
            if physical:
                fits["physical"].add(*window)
            if trial:
                fits["trial"].add(*window)
        else:
            assert physical
            tests[sample].append(window)

    with (HERE / "recount.tsv").open("w", newline="", encoding="utf-8") as file:
        out = csv.writer(file, delimiter="\t", lineterminator="\n")
        out.writerow(["test", "training", "train_n", "given", "model",
                      "test_n", "unseen", "hits_fraction", "hits", "percent"])
        for sample, cases in sorted(tests.items()):
            for name, fit in fits.items():
                ntrain = sum(sum(c.values()) for k,c in fit.freq.items() if len(k) == 1)
                for given in ("length", "length_and_endpoints"):
                    hits = [Fraction(0) for _ in range(3)]
                    n = unseen = 0
                    for word, *flanks in cases:
                        endpoint_key = None
                        if given != "length":
                            endpoint_key = len(word), word[0], word[-1]
                            if len(fits["physical"].ends[endpoint_key]) < 2:
                                continue
                        n += 1
                        unseen += word not in fit.freq[len(word),]
                        for depth in range(3):
                            key = (len(word), *flanks[:2*depth])
                            top = fit.winners(key, endpoint_key)
                            if word in top:
                                hits[depth] += Fraction(1, len(top))
                    for model, score in zip(("length", "two", "four"), hits):
                        out.writerow([sample, name, ntrain, given, model, n, unseen, score,
                                      f"{float(score):.8f}", f"{float(100*score/n):.6f}"])


if __name__ == "__main__":
    recount()

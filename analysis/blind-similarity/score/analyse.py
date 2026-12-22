"""Reproduce the seven analyses in ../protocol.md, without altering inputs."""
import csv
from collections import Counter, defaultdict
from itertools import combinations, product
from math import isfinite, log1p
from pathlib import Path

import numpy as np


OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
PANELS = (1, 2, 3)
CHANNELS = {"picture": "alpha", "writing": "beta"}
SLOTS = ("ac", "bd", "ad", "bc")
COVARIATES = ("x", "y", "density", "log_folio")
EXCLUDE = {"recognized", "leak", "unusable"}
TOL = 1e-12


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write(name, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as stream:
        if not rows:
            return
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def pair(left, right):
    return tuple(sorted((left, right)))


def inputs():
    pages = read(ROOT / "keys/pages.csv")
    sheets = defaultdict(list)
    for p in pages:
        p["panel"], p["folio"] = int(p["panel"]), int(p["folio"])
        for k in ("x", "y", "density"):
            p[k] = float(p[k])
            if not isfinite(p[k]):
                raise ValueError(f"Nonfinite {k} on folio {p['folio']}")
        sheets[p["sheet"]].append(p)
    if (len(pages) != 28 or len({p["folio"] for p in pages}) != 28 or
            Counter(p["panel"] for p in pages) != {1: 10, 2: 10, 3: 8}):
        raise ValueError("Expected 28 distinct folios in panels of 10, 10 and 8")
    for s, faces in sheets.items():
        faces.sort(key=lambda p: p["folio"])
        if len(faces) != 2 or faces[0]["panel"] != faces[1]["panel"]:
            raise ValueError(f"Expected two rectos in a single panel for {s}")
    if len({(faces[0]["panel"], s[0]) for s, faces in sheets.items()}) != len(sheets):
        raise ValueError("Repeated gathering in panel")

    scores = {}
    for channel, packet in CHANNELS.items():
        folder = ROOT / "packets" / packet
        cards = read(folder / "cards.csv")
        flags = {r["id"]: r["flag"] for r in cards}
        if (len(cards) != 28 or len(flags) != 28 or "" in flags or
                set(flags) != {p[channel] for p in pages} or
                set(flags.values()) - EXCLUDE - {"ok", "uncertain"}):
            raise ValueError(f"Check IDs and flags for {packet}")
        for p in pages:
            p[channel + "_flag"] = flags[p[channel]]
        expected = {pair(p[channel], q[channel]) for p, q in combinations(pages, 2)
                    if p["panel"] == q["panel"]}
        scores[channel] = {}
        for r in read(folder / "ratings.csv"):
            ids = pair(r["left"], r["right"])
            score = int(r["score"])
            if ids not in expected or ids in scores[channel] or not 0 <= score <= 6:
                raise ValueError(f"Check rating for {packet} {ids}")
            scores[channel][ids] = score
        if scores[channel].keys() != expected:
            raise ValueError(f"Missing pairs for {packet}: {expected - scores[channel].keys()}")
    return sheets, scores


def midranks2(values):
    """Integer twice-midrank. Divide by 2N after crossing to keep exact zeros."""
    seen, ranks = 0, {}
    for score, count in sorted(Counter(values).items()):
        ranks[score] = 2 * seen + 1 + count
        seen += count
    return ranks


def cross(ac, bd, ad, bc):
    return ac + bd - ad - bc


def panel_rows(run, panel, sheets, scores):
    ids = sorted(s for s, faces in sheets.items() if faces[0]["panel"] == panel)
    rows = []
    for i, j in combinations(ids, 2):
        faces = dict(zip("abcd", sheets[i] + sheets[j]))
        row = dict(run=run, panel=panel, i=i, j=j)
        for key in ("folio", *CHANNELS):
            for face, p in faces.items():
                row[f"{key}_{face}"] = p[key]
        for channel in CHANNELS:
            for a, b in SLOTS:
                row[f"{channel}_{a}{b}"] = scores[channel][pair(faces[a][channel], faces[b][channel])]
        for k in COVARIATES:
            field = "folio" if k == "log_folio" else k
            distances = [abs(faces[a][field] - faces[b][field]) for a, b in SLOTS]
            row["D_" + k] = cross(*map(log1p, distances)) if field == "folio" else cross(*distances)
        rows.append(row)
    n = 4 * len(rows)
    for channel in CHANNELS:
        ranks = midranks2(r[channel + "_" + t] for r in rows for t in SLOTS)
        for r in rows:
            r["N"] = n
            raw = [r[channel + "_" + t] for t in SLOTS]
            doubled = [ranks[v] for v in raw]
            for t, v in zip(SLOTS, doubled):
                r[f"{channel}_rank_{t}"] = v / (2 * n)
            r[channel + "_D_raw"] = cross(*raw)
            r[channel + "_D_rank"] = cross(*doubled) / (2 * n)
    return rows


def evaluate(run, sheets, rows):
    """Column zero is the observed assignment. Each remaining column is one swap mask."""
    ids = sorted(sheets)
    # inputs() bounds the number of columns to 2^14.
    swaps = np.asarray(list(product((1, -1), repeat=len(ids))), dtype=np.int8).T
    signs = dict(zip(ids, swaps))
    scale = "raw" if run == "raw" else "rank"
    picture = np.asarray([r["picture_D_" + scale] for r in rows], dtype=float)
    writing = np.asarray([r["writing_D_" + scale] for r in rows], dtype=float)
    pair_signs = np.asarray([signs[r["i"]] * signs[r["j"]] for r in rows])
    signed = writing[:, None] * pair_signs.reshape(len(rows), swaps.shape[1])
    design_rank = ""
    if run == "layout" and rows:
        x = np.asarray([[1, *(r["D_" + k] for k in COVARIATES)] for r in rows])
        # Each column, including every swapped writing vector, gets its own fit.
        y = np.column_stack((picture, signed))
        coef, _, design_rank, _ = np.linalg.lstsq(x, y, rcond=None)
        residual = y - np.einsum("ij,jk->ik", x, coef)
        # Treat residual vectors indistinguishable from round-off as zero.
        floor = np.finfo(float).eps * max(x.shape) * np.linalg.norm(y, axis=0)
        residual[:, np.linalg.norm(residual, axis=0) <= floor] = 0
        picture, signed = residual[:, 0], residual[:, 1:]
    products = picture * signed[:, 0]
    for r, p, w, v in zip(rows, picture, signed[:, 0], products):
        r.update(picture_D=p, writing_D=w, product=v)

    def strongest(values, choose):
        if not len(values):
            return ""
        best = choose(values)
        return " ".join(f"{r['panel']}/{r['i']}-{r['j']}" for r in rows
                        if r["product"] * best > 0 and abs(r["product"] - best) <= TOL)

    pn = np.linalg.norm(picture)
    wn = np.linalg.norm(signed, axis=0)
    dots = np.einsum("i,ij->j", picture, signed)
    out = dict(positive=sum(products > 0), negative=sum(products < 0), zero=sum(products == 0),
               strongest_positive=strongest(products[products > 0], max),
               strongest_negative=strongest(products[products < 0], min),
               design_rank=design_rank, dot=dots[0], picture_norm=pn, writing_norm=wn[0],
               cosine="", swaps=len(dots), undefined_swaps=len(dots) if pn == 0 else sum(wn == 0),
               greater="", tied="", p_numerator="", p_denominator="", p="")
    if pn and wn[0]:
        out["cosine"] = dots[0] / (pn * wn[0])
    if not out["undefined_swaps"]:
        cosines = dots / (pn * wn)
        delta = cosines - cosines[0]
        greater = np.count_nonzero(delta > TOL)
        tied = np.count_nonzero(abs(delta) <= TOL)
        out.update(greater=greater, tied=tied, p_numerator=greater + tied,
                   p_denominator=len(dots), p=(greater + tied) / len(dots))
    return out


def analyse(sheets, scores):
    summary, contrasts = [], []
    for run in ("primary", "raw", "omit_1", "omit_2", "omit_3", "omit_uncertain", "layout"):
        drop_flags = EXCLUDE | ({"uncertain"} if run == "omit_uncertain" else set())
        flagged = sorted(s for s, faces in sheets.items()
                         if any(p[k + "_flag"] in drop_flags for p in faces for k in CHANNELS))
        omitted = sorted(s for s, faces in sheets.items() if run == f"omit_{faces[0]['panel']}")
        kept = {s: faces for s, faces in sheets.items() if s not in flagged + omitted}
        rows = [r for panel in PANELS for r in panel_rows(run, panel, kept, scores)]
        counts = Counter(r["panel"] for r in rows)
        result = dict(run=run, sheets=len(kept), pages=2 * len(kept),
                      excluded=len(sheets) - len(kept), flagged=" ".join(flagged),
                      panel_omissions=" ".join(omitted), contrasts=len(rows),
                      N1=4 * counts[1], N2=4 * counts[2], N3=4 * counts[3])
        result.update(evaluate(run, kept, rows))
        summary.append(result)
        contrasts.extend(rows)
    return summary, contrasts


if __name__ == "__main__":
    sheets, scores = inputs()
    summary, contrasts = analyse(sheets, scores)
    flags = [dict(sheet=s, panel=p["panel"], folio=p["folio"], picture=p["picture"],
                  picture_flag=p["picture_flag"], writing=p["writing"], writing_flag=p["writing_flag"])
             for s in sorted(sheets) for p in sheets[s]]
    write("flags.csv", flags)
    write("summary.csv", summary)
    write("contrasts.csv", contrasts)
    for r in summary:
        print(r["run"], "cosine", r.get("cosine", ""), "p", r.get("p_numerator", ""),
              "/", r.get("p_denominator", ""), "tied", r.get("tied", ""))

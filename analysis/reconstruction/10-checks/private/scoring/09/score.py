"""Role 09. Score sealed tables only. No image, observation or nomination searches."""
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHAPE = HERE.parent / "shape"
SPLIT = HERE.parents[2] / "split.csv"
SCANS = ("sheet scan group folio file_from_root url institution local_date image_id "
         "sha256 x0 y0 x1 y1 count sheet_sha256")
SIGNS = {"right": 1, "left": -1, "both": 0, "neither": 0,
         "success": 1, "failure": -1, "unclear": 0}
CATEGORIES = {"R": ("right", "left", "both", "neither", "unclear"),
              "T": ("success", "failure", "unclear")}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def read(path, header):
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = csv.reader(f, delimiter="\t" if path.suffix == ".tsv" else ",", strict=True)
        keys = next(rows)
        require(keys == header.split(), (path, keys))
        data = []
        for n, row in enumerate(rows, 2):
            require(len(row) == len(keys), (path, n, "column count"))
            data.append(dict(zip(keys, row)))
        return data


def write(folder, name, header, rows):
    fields = header.split()
    with (folder / (name + ".csv")).open("x", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(fields)
        for row in rows:
            require(len(row) == len(fields), (name, "column count"))
            writer.writerow(row)


def validate_votes(noms, calls, rims, uprights):
    def keyed(rows):
        result = {r["id"]: r for r in rows}
        require(len(result) == len(rows), "duplicate ID")
        return result

    select = {}
    for c in calls:
        key = f'{int(c["sheet"]):02d}-{int(c["card"]):03d}'
        require(key not in select and c["call"] in ("Y", "U", "N") and c["reason"].strip(),
                ("selector", key))
        select[key] = c
    require(select.keys() == noms.keys(), "selector roster")
    r, t = keyed(rims), keyed(uprights)
    require(list(r) == [i for i in noms if select[i]["call"] != "N"], "rim roster or order")
    for i, v in r.items():
        valid_sides = ("Y", "N", "U", "X") if v["eligible"] == "N" else ("Y", "N", "U")
        require(v["eligible"] in ("Y", "N", "U") and v["left"] in valid_sides
                and v["right"] in valid_sides and v["tail"] in ("L", "R", "B", "-", "?")
                and v["landmarks"].strip(), ("rims", i))
    require(list(t) == [i for i in r if r[i]["eligible"] != "N" and r[i]["right"] == "Y"],
            "upright roster or order")
    for i, v in t.items():
        require(v["call"] in ("Y", "N", "U") and v["landmarks"].strip(), ("uprights", i))
    return select, r, t


def classify(r, t):
    raw = {"R": {}, "T": {}}
    for i, v in r.items():
        if v["eligible"] == "N":
            continue
        sides = v["left"] + v["right"]
        raw["R"][i] = ("unclear" if v["eligible"] == "U" or "U" in sides else
                       {"NY": "right", "YN": "left", "YY": "both", "NN": "neither"}[sides])
        if i in t:
            raw["T"][i] = ("unclear" if v["eligible"] == "U" else
                           {"Y": "success", "N": "failure", "U": "unclear"}[t[i]["call"]])
    return raw


def relations(noms, r, t, raw):
    edges = {"R": {}, "T": {}}
    log = []
    for source, rows in (("R", r), ("T", t)):
        for i, v in rows.items():
            if v["links"].strip() == "-":
                continue
            for token in v["links"].split(","):
                token = token.strip()
                doubt = token.startswith("?")
                j = token[1:] if doubt else token
                require(j in noms and i != j and noms[i]["scan"] == noms[j]["scan"],
                        ("invalid link", source, i, j))
                pair = tuple(sorted((i, j)))
                active = i in raw[source] and j in raw[source]
                if active:
                    edges[source][pair] = doubt or edges[source].get(pair, False)
                log.append((source, i, j, int(doubt), int(active)))
    # Judge documented all shared disputed ink separately for each question.
    changes = []
    for pair in sorted(set(edges["R"]) | set(edges["T"])):
        if all(i in raw["T"] for i in pair):
            states = [("uncertain" if e[pair] else "shared") if pair in e else "unlinked"
                      for e in (edges["R"], edges["T"])]
            if states[0] != states[1]:
                changes.append((*pair, *states))
    return edges, log, changes


def components(raw, edges):
    graph = {i: {} for i in raw}
    for (i, j), doubt in edges.items():
        graph[i][j] = graph[j][i] = doubt
    seen = set()
    for first in raw:  # insertion order is checked against the scan/card ledger
        if first in seen:
            continue
        stack, members, uncertain = [first], [], False
        while stack:
            i = stack.pop()
            if i in seen:
                continue
            seen.add(i)
            members.append(i)
            stack.extend(graph[i])
            uncertain |= any(graph[i].values())
        members.sort()
        readings = [raw[i] for i in members]
        flags = []
        if uncertain:
            flags.append("uncertain link")
        if "unclear" in readings:
            flags.append("unclear reading")
        if len(set(readings)) > 1:
            flags.append("different readings")
        outcome = "unclear" if flags else readings[0]
        yield first, members, outcome, " | ".join(flags)


def decision(sums):
    pos, neg = sum(x > 0 for x in sums), sum(x < 0 for x in sums)
    verdict = ("insufficient" if pos + neg < 4 else "support" if pos > neg else
               "contradict" if neg > pos else "tie")
    return pos, neg, len(sums) - pos - neg, verdict


def aggregate(folder, contrast, groups, noms, raw, edges):
    before = {g: Counter() for g in groups}
    after = {g: Counter() for g in groups}
    for i, label in raw.items():
        before[noms[i]["group"]][label] += 1
    units, keys = [], {}
    for first, members, outcome, flags in components(raw, edges):
        g = noms[first]["group"]
        after[g][outcome] += 1
        for i in members:
            keys[i] = first
        units.append((first, g, " ".join(members), " ".join(raw[i] for i in members),
                      flags, outcome, SIGNS[outcome], -1 if outcome == "unclear" else SIGNS[outcome]))
    require(keys.keys() == raw.keys(), "incomplete grouping")
    write(folder, contrast + "-units", "id group members readings flags outcome signed adverse", units)
    cats = CATEGORIES[contrast]
    summaries = []
    for g in groups:
        counts = [counter[k] for counter in (before[g], after[g]) for k in cats]
        total = sum(after[g][k] * SIGNS[k] for k in cats)
        summaries.append((g, *counts, total, total - after[g]["unclear"]))
    write(folder, contrast + "-leaves",
          "group " + " ".join("raw_" + k for k in cats) + " " + " ".join(cats) + " signed adverse",
          summaries)
    normal, adverse = (decision([row[k] for row in summaries]) for k in (-2, -1))
    reversal = {normal[-1], adverse[-1]} == {"support", "contradict"}
    return keys, [(contrast, mode, *result, int(reversal)) for mode, result in
                  (("primary", normal), ("adverse", adverse))]


def validate_scans(split, scans, nominations):
    expected = sorted((int(row["scan"]), row["group"]) for row in split if row["split"] == "test")
    groups = list(dict.fromkeys(g for _, g in expected))
    require(len(groups) == 14 and len({i for i, g in expected}) == 28 and
            all(n == 2 for n in Counter(g for i, g in expected).values()), "split")
    require([(int(s["scan"]), s["group"]) for s in scans] == expected, "scan ledger")
    noms = {}
    for number, s in enumerate(scans, 1):
        count = int(s["count"])
        require(int(s["sheet"]) == number and count >= 0, ("sheet", number))
        x0, y0, x1, y1 = [int(s[k]) for k in ("x0", "y0", "x1", "y1")]
        require((x0, y0, y1) == (200, 100, 1100) and x1 > x0, ("crop", number))
        for card in range(1, count + 1):
            i = f"{number:02d}-{card:03d}"
            require(len(noms) < len(nominations), ("missing nomination", i))
            n = nominations[len(noms)]
            require((n["id"], int(n["scan"]), n["group"], int(n["card"])) ==
                    (i, int(s["scan"]), s["group"], card), ("nomination order", i))
            require(x0 <= int(n["x"]) < x1 and y0 <= int(n["y"]) < y1, ("coordinates", i))
            noms[i] = n
    require(len(noms) == len(nominations), "extra nomination")
    return groups, noms


def score(folder, groups, noms, select, r, t):
    raw = classify(r, t)
    edges, links, differences = relations(noms, r, t, raw)
    folder.mkdir()
    write(folder, "links", "contrast source target uncertain included", links)
    write(folder, "differences", "id1 id2 R T", differences)
    keys, results = {}, []
    for c in ("R", "T"):
        keys[c], decisions = aggregate(folder, c, groups, noms, raw[c], edges[c])
        results.extend(decisions)
    audit = []
    for i, n in noms.items():
        v, u = r.get(i, {}), t.get(i, {})
        reason = "selector rejection" if i not in r else "context exclusion" if i not in raw["R"] else ""
        audit.append((i, n["scan"], n["group"], n["x"], n["y"], select[i]["call"], select[i]["reason"],
                      *(v.get(k, "") for k in ("eligible", "left", "right", "tail", "landmarks", "links")),
                      *(u.get(k, "") for k in ("call", "landmarks", "links")),
                      raw["R"].get(i, reason), keys["R"].get(i, ""),
                      raw["T"].get(i, reason or "no clear right rim"), keys["T"].get(i, "")))
    write(folder, "audit", "id scan group x y selector reason eligible left right tail R_landmarks R_links "
          "uprights T_landmarks T_links raw_R unit_R raw_T unit_T", audit)
    write(folder, "decisions", "claim treatment positive negative zero verdict fragile", results)


def run():
    tables = [(SPLIT, "scan group split"), (SHAPE / "scans.csv", SCANS),
              (SHAPE / "nominations.csv", "id scan group card x y"),
              (SHAPE / "selector/calls.csv", "sheet card call reason"),
              (SHAPE / "judge/rims.tsv", "id eligible left right tail landmarks links"),
              (SHAPE / "judge/uprights.tsv", "id call landmarks links")]
    digests = {p: sha256(p.read_bytes()).hexdigest() for p, _ in tables}
    require(digests[SPLIT] == "06799b9c9c5f1d5704b4c8aba68c00dd1ee65d4331aca14ea866b03172631749",
            "changed split")
    split, scans, nominations, calls, rims, uprights = [read(*record) for record in tables]
    groups, noms = validate_scans(split, scans, nominations)
    select, r, t = validate_votes(noms, calls, rims, uprights)
    out = HERE / "results"
    score(out, groups, noms, select, r, t)
    with (out / "inputs.sha256").open("x") as f:
        for path, digest in digests.items():
            f.write(f"{digest}  {path.relative_to(SPLIT.parent)}\n")


if __name__ == "__main__":
    run()

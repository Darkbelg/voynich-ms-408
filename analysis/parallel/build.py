"""Publish a local, read-only view of the existing MS 408 visual index."""
import argparse
import base64
import csv
import io
import json
import re
import sys
import subprocess
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REVIEW = ROOT / "analysis/dictionary/10-review"
SYMBOLS = REVIEW / "visual/symbols"
SCANS = list(csv.DictReader((ROOT / "index.csv").open()))
KEY = ["Bare", "Group 87", "Group 3", "Group 296", "Group 64", "Group 75",
       "Group 1", "Group 7", "Group 54", "Group 63", "Group 57", "Marked",
       "Group 36005026", "Group 799", "Group 30001014", "Group 4", "Crossed return"]
# The stem and bar guides describe a single crossing in the display.
WHOLE = {"Group 4", "Crossed return"}
with (HERE / "groups.tsv").open() as key_file:
    ASSIGNED = {r["group"]: r["symbol"] for r in csv.DictReader(key_file, delimiter="\t") if r["symbol"]}
MARKS = {label: ASSIGNED[label] for label in KEY}
assert len(set(MARKS.values())) == len(KEY)
EXTRA = {label: symbol for label, symbol in ASSIGNED.items()
         if label not in KEY and label != "Group 13"}
# New shapes proposed by visual review, kept separate from the source dictionary.
REVIEW_COVERS = {"Group 114017005": 114017005}
VARIANT_NAMES = {"G9a": "Open return", "G9b": "Apparently closed return",
                 "G63a": "High hook with a long upright foot"}
SLANT_EXAMPLES = [5016005, 31010008, 185037003, 104001010]


def plate(row):
    from PIL import Image
    path = HERE / "plates" / ("%03d.jpg" % int(row["order"]))
    src = ROOT / row["file"]
    if path.exists() and path.stat().st_mtime >= src.stat().st_mtime:
        return
    with Image.open(src) as img:
        assert img.size == (int(row["width"]), int(row["height"]))
        img.convert("RGB").save(path.with_suffix(".tmp"), "JPEG", quality=94, subsampling=0)
        path.with_suffix(".tmp").replace(path)


def index():
    sys.path.insert(0, str(REVIEW))
    from editor import Editor
    ed = Editor(REVIEW / "decisions.json")
    data = ed.data
    decisions = ed.load()["decisions"]
    atlas = data["atlas"]
    structures = set(atlas["structures"])
    entries = data["entries"]
    records = {row["order"]: [] for row in SCANS}
    seen = set()
    for key in atlas["words"]:
        word = entries[key]
        for n in word["members"]:
            assert n not in seen
            seen.add(n)
            ink = "ink-" + str(n)
            entry = entries[ink]
            label = decisions.get(ink, {}).get("label") or entry["proposal"]
            feature = atlas["features"].get(str(n))
            if feature:
                label = feature
            shape = MARKS.get(label, "?") if not feature and (n not in structures or label in WHOLE) else "?"
            assert word["scan"] == entry["scan"]
            records[word["scan"]].append([n, word["word"], word["line"], label,
                shape, word.get("rotation", 0), *entry["area"], bool(feature)])
    assert len(seen) == json.loads((REVIEW / "visual/totals.json").read_text())["locations"]
    guides = {int(n): boxes for line in data["pages"] if line["visual"]
              for n, boxes in line.get("parts", {}).items()}
    return records, guides


def key_samples(records):
    """Keep the original dictionary covers and checked Group 13 examples available offline."""
    from PIL import Image
    covers = json.loads((REVIEW / "visual/index.json").read_text())["covers"]
    # G22 occurs once in symbols/key.tsv and has no separate dictionary cover.
    covers.setdefault("Group 71001004", 71001004)
    covers.update(REVIEW_COVERS)
    chosen = {covers[label]: label for label in [*KEY, *EXTRA]}
    chosen.update({n: "Group 13" for n in SLANT_EXAMPLES})
    samples = {}
    for row in SCANS:
        wanted = [r for r in records[row["order"]] if r[0] in chosen]
        if not wanted:
            continue
        with Image.open(ROOT / row["file"]) as photo:
            for n, _, _, label, _, angle, l, t, r, b, _ in wanted:
                if chosen[n] in REVIEW_COVERS:
                    assert label == "Held aside" and REVIEW_COVERS[chosen[n]] == n
                else:
                    assert label == chosen[n]
                area = [l-3, t-3, r+3, b+3]
                buf = io.BytesIO()
                crop = photo.crop(area)
                if angle:
                    # The indexed direction is clockwise in image coordinates.
                    crop = crop.convert("RGBA").rotate(angle, Image.Resampling.BICUBIC, expand=True)
                crop.save(buf, "PNG")
                samples[n] = dict(scan=int(row["order"]), area=area,
                                  src="data:image/png;base64," + base64.b64encode(buf.getvalue()).decode())
                if angle:
                    samples[n]["angle"] = angle
    assert samples.keys() == chosen.keys()
    return dict(covers={label: covers[label] for label in [*KEY, *EXTRA]}, examples=SLANT_EXAMPLES, images=samples)


def inside(x, y, poly):
    """Odd-even rule on the hand-drawn boundary of this particular page."""
    ok = False
    a, b = poly[-1]
    for c, d in poly:
        if (b > y) != (d > y) and x < a + (c - a) * (y - b) / (d - b):
            ok = not ok
        a, b = c, d
    return ok


def outlines():
    bounds = {}
    for path in sorted((HERE / "pages").glob("*.json")):
        pages = json.loads(path.read_text())
        assert not bounds.keys() & pages.keys()
        bounds.update(pages)
    return bounds


def check_rings(page, rows, width, height):
    """Keep complete runs in one view, including the diagonal by the lower right ring."""
    rings = page["rings"]
    assert len(rings) == 9 and not page.get("splits")
    assert all(0 <= l < r <= width and 0 <= t < b <= height for l, t, r, b in rings)
    # Verify coverage between the outer limits of the traced parchment.
    xs, ys = zip(*page["polygon"])
    for x in {min(xs), *(r for _, _, r, _ in rings if r < max(xs))}:
        for y in {min(ys), *(b for _, _, _, b in rings if b < max(ys))}:
            assert any(l <= x < r and t <= y < b for l, t, r, b in rings), (x, y)
    owners = {}
    for ink, run, _, _, _, x, y, u, v, _ in rows:
        # The last matching rectangle owns ink in overlapping context.
        matches = [i for i, (l, t, r, b) in enumerate(rings)
                   if l <= (x+u)/2 < r and t <= (y+v)/2 < b]
        assert matches, ink
        i = matches[-1]
        l, t, r, b = rings[i]
        assert l <= x < u <= r and t <= y < v <= b, ink
        assert owners.setdefault(run, i) == i, run
    assert set(owners.values()) == set(range(9))


def foliation():
    """Keep the reading of a leaf number separate from the dictionary's shape labels."""
    numbers = {}
    with (HERE / "folios.csv").open() as f:
        for row in csv.DictReader(f):
            scan, value = row["scan"], row["folio"]
            ids = list(map(int, row["ink_ids"].split()))
            faint = list(map(int, row["faint_ids"].split()))
            assert scan not in numbers and len(set(ids)) == len(ids) == len(value)
            assert set(faint) <= set(ids)
            numbers[scan] = dict(value=value, ids=ids, faint=faint)
    return numbers


def write_js(path, prefix, value, suffix=";"):
    path.write_text(prefix + json.dumps(value, ensure_ascii=False, separators=(",", ":")) + suffix + "\n")


def add_g3(book, variants):
    heads = REVIEW / "visual/g3"
    for code,(symbol,name) in json.loads((heads/"forms.json").read_text()).items():
        variants[code] = dict(group="Group 3", description=name, symbol=symbol)
    with (heads/"catalogue.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            page = book[int(r["scan"])-1]
            assert variants[r["code"]]["group"] == "Group 3"
            page.setdefault("g3", {})[r["ink"]] = r["code"]


def line_map(records, pages):
    """Keep row membership separate from the transcription and its gap decisions."""
    visual = REVIEW / "visual"
    batches = json.loads((visual / "batches.json").read_text())
    # The first strips of 036, 194 and 203 were released as individual files.
    first = {}
    for name in json.loads((visual / "index.json").read_text())["lines"]:
        strip = json.loads((visual / name).read_text())
        first.setdefault(int(strip["scan"]), []).append(strip["line"])
    result = {}
    for page in pages:
        n = page["scan"]
        batch = batches[str(n)]
        segments = sorted(first.get(n, [])) + batch["segments"]
        physical = dict(zip(segments, batch["rows"], strict=True))
        assert len(physical) == len(segments)
        lines = {i: {} for i in physical.values() if i is not None}
        turned = {physical[j] for a, b, _ in batch.get("rings", []) for j in range(a, b+1)}
        for _, run, segment, _, _, angle, *_ in records[str(n)]:
            row = physical[segment]
            if row is not None:
                lines[row][run] = None
                if angle:
                    turned.add(row)
        horizontal = {i: list(runs) for i, runs in lines.items() if i not in turned}
        result[n] = dict(rows=horizontal)
        if page.get("transcript"):
            html = (HERE / page["transcript"]).read_text()
            starts = list(map(int, re.search(r'data-stars="([0-9 ]+)"', html)[1].split()))
            assert starts == sorted(set(starts)) and starts[0] == 1 and set(starts) <= horizontal.keys()
            result[n]["stars"] = starts
    return result


def group_codes(records):
    """Keep short names stable across rebuilds. The dictionary owns the original keys."""
    groups = {r[3] for rows in records.values() for r in rows if not r[-1] and r[3] != "Held aside"}
    symbols = {label: shape for label, _, shape, _ in json.loads((SYMBOLS / "map.json").read_text())}
    with (HERE / "groups.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    codes = {r["group"]: r["code"] for r in rows}
    assert not groups.intersection(REVIEW_COVERS)
    assert groups | REVIEW_COVERS.keys() == codes.keys()
    assert symbols == ASSIGNED
    assert len(rows) == len(codes) == len(set(codes.values()))
    for r in rows:
        code = r["code"]
        assert code == f'G{int(code[1:])}' and 0 < int(code[1:]) < 1000
        assert r["symbol"] == symbols.get(r["group"], "")
    return codes


def local_readings(by_id, folio, guides):
    """Apply selected readings without changing the historical index or its boxes."""
    with (HERE / folio / "decisions.tsv").open() as f:
        decisions = list(csv.DictReader(f, delimiter="\t"))
    if folio == "115r":
        with (HERE / folio / "review.tsv").open() as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
    else:
        rows = decisions
    notes = {int(r["ink"]): r["condition"] for r in rows}
    variants = {int(r["ink"]): r["variant"] for r in rows if r.get("variant")}
    assert len(notes) == len(rows)
    selected = set(notes)
    if folio == "115r":
        selected.update((131456, 203014044, 203014045))
    inverse = {symbol: label for label, symbol in (MARKS | EXTRA).items()}
    details, local13 = {}, {}
    if folio == "114v":
        with (HERE / folio / "details.tsv").open() as f:
            for r in csv.DictReader(f, delimiter="\t"):
                text = r["reading"]
                box = [int(r[k]) for k in ("left","top","right","bottom")]
                ink = int(r["ink"])
                l,t,u,b = by_id[ink][5:9]
                assert max(l,box[0]) < min(u,box[2]) and max(t,box[1]) < min(b,box[3])
                details.setdefault(ink, []).append([inverse[text.strip("[]")], text.startswith("["), *box])
    groups, tentative, joined = {}, [], []
    for r in decisions:
        ink, reading = int(r["ink"]), r["reading"]
        if ink not in selected:
            continue
        selected.remove(ink)
        assert by_id[ink][3] == r["previous"]
        if ink in details:
            parts = details[ink]
            labels = "".join("[" + MARKS[g] + "]" if flag else MARKS[g] for g,flag,*_ in parts)
            assert labels.replace("][", "") == reading
            continue
        if ink == 202026023:
            assert reading == "✦▼▼▷" and len(guides[ink]) == 4
            local13[ink] = guides[ink]
            continue
        assert by_id[ink][2] == "Held aside" or EXTRA.get(by_id[ink][2]) == reading
        if reading == "?":
            assert notes[ink] in ("Unreadable", "Unclassified")
            continue
        if reading.startswith("[") and reading.endswith("]"):
            tentative.append(ink)
            reading = reading[1:-1]
        groups[ink] = inverse[reading]
        if r.get("foot"):
            foot = int(r["foot"])
            assert by_id[foot][1] == by_id[ink][1] and foot != ink
            assert (by_id[foot][3], reading) in (("▼","◈"),("●","◆"),("?","✚"),("◆","◤"))
            joined.append([ink, foot])
    assert not selected
    result = dict(localGroups=groups, tentative=tentative, inkNotes=notes, inkVariants=variants)
    if details:
        assert set(details) <= set(notes)
        result["details"] = details
    if local13:
        result["local13"] = local13
    extra = {g: EXTRA[g] for g in groups.values() if g in EXTRA}
    if extra:
        result["extraKey"] = extra
    if joined:
        assert len({i for pair in joined for i in pair}) == 2*len(joined)
        result["joined"] = joined
    return result


def publish(records, guides):
    codes = group_codes(records)
    order = {}
    with (HERE / "review/order.tsv").open() as f:
        for edit in csv.DictReader(f, delimiter="\t"):
            order.setdefault(int(edit["scan"]), []).append(edit)
    by_code = {code: group for group, code in codes.items() if group in MARKS or group in EXTRA}
    cups = {}
    for path in ("cups.tsv", "guided-cups.tsv", "audit-cups.tsv", "ring-cups.tsv"):
        with (HERE / path).open() as f:
            for edit in csv.DictReader(f, delimiter="\t"):
                cups.setdefault(int(edit["scan"]), []).append(edit)
    joins = {}
    with (HERE / "review/joins.tsv").open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            joins.setdefault(int(row["scan"]), []).append([int(row["primary"]), int(row["also"])])
    regions = {}
    with (HERE / "review/parts.tsv").open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            regions.setdefault(int(row["ink"]), []).append(
                [int(row[k]) for k in ("left", "top", "right", "bottom")])
    reviews = {}
    with (HERE / "review/decisions.tsv").open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            scan, ink = int(row["scan"]), int(row["ink"])
            assert row["previous"] == "?" and row["note"].strip()
            changes = reviews.setdefault(scan, {})
            assert scan != 202 and ink not in changes
            if scan == 203:
                # The only f115r box pending after the page review.
                assert ink == 203019064 and row["reading"] == "G799"
            components = row["reading"].split("+")
            tags = [s if s in VARIANT_NAMES else None for s in components]
            labels = [by_code[s[:-1] if tag else s] for s, tag in zip(components, tags)]
            changes[ink] = (labels, row["note"], tags)
    unresolved = {}
    with (HERE / "review/open.tsv").open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            scan, ink = int(row["scan"]), int(row["ink"])
            entries = unresolved.setdefault(scan, {})
            assert row["condition"] in {"Unreadable", "Partly unreadable", "Unclassified",
                                         "Uncertain mark", "Diagram feature", "Outside main text"}
            assert ink not in entries and ink not in reviews.get(scan, {}) and row["note"].strip()
            entries[ink] = [row["condition"], row["note"]]
    separate = {}
    separate_labels = 0
    with (HERE / "review/scope/locations.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            entries = separate.setdefault(int(r["scan"]), {})
            ink = int(r["ink"])
            assert ink not in entries and r["category"] and r["note"]
            entries[ink] = r
    bounds = outlines()
    numbers = foliation()
    with (HERE / "return-tips.tsv").open() as f:
        tips = {}
        for row in csv.DictReader(f, delimiter="\t"):
            scan, ink = int(row["scan"]), int(row["ink"])
            assert ink not in tips.setdefault(scan, {})
            tips[scan][ink] = [row["variant"], row["lower_contact"]]
    assert bounds.keys() == records.keys()
    book, counts, excluded = [], Counter(), []
    shared = 0
    parts = {}
    (HERE / "data").mkdir(exist_ok=True)
    for row in SCANS:
        k = row["order"]
        scan, w, h = int(k), int(row["width"]), int(row["height"])
        page = bounds[k]
        poly, splits = page["polygon"], page.get("splits", [])
        assert 3 <= len(poly) and all(0 <= x <= w and 0 <= y <= h for x, y in poly), k
        assert splits == sorted(set(splits)) and all(0 < x < w for x in splits)
        label = row["yale_label"].strip("[]")
        kept = []
        for record in records[k]:
            n, word, line, group, shape, angle, l, t, r, b, feature = record
            if inside((l+r)/2, (t+b)/2, poly):
                kept.append([n, word, group, shape, angle, l, t, r, b, int(feature)])
                if group == "Group 13":
                    boxes = guides[n]
                    assert 2 <= len(boxes) <= 5
                    assert all(l <= x < u <= r and t <= y < v <= b for x,y,u,v in boxes)
                    parts[n] = boxes
                counts[shape] += 1
            else:
                excluded.append([k, n, line, l, t, r, b])
        display = {name: page[name] for name in ("shared","anchors") if name in page}
        if "rings" in page:
            check_rings(page, kept, w, h)
            display["rings"] = page["rings"]
            if "stripAngles" in page:
                runs = {r[1] for r in kept}
                for run, angle in page["stripAngles"].items():
                    assert int(run) in runs and -180 <= angle <= 180
                display["stripAngles"] = page["stripAngles"]
        by_id = {r[0]:r for r in kept}
        if scan == 203:
            # f115r, line 1. This reading uses the two short slants and high
            # return already outlined in 203-01.json. No leading arch here.
            assert by_id[131038][2] == "Held aside" and len(guides[131038]) == 3
            display["raisedReturn"] = {131038: guides[131038]}
        if scan in (202, 203):
            display.update(local_readings(by_id, label, guides))
            display["transcript"] = f"{label}/index.html"
        if k in numbers:
            folio = numbers.pop(k)
            for digit, ink in zip(folio["value"], folio["ids"]):
                mark = by_id[ink]
                assert mark[2] in ("Group 900" + digit, "Held aside") and mark[3] == "?"
                assert mark[6] < 400 and not mark[9]
            display["folio"] = folio
        # Local readings keep the original ink ID even for multiple outlined parts.
        if scan in reviews:
            groups, notes = display.setdefault("localGroups", {}), display.setdefault("inkNotes", {})
            changes = reviews.pop(scan)
            assert changes.keys().isdisjoint(groups) and changes.keys().isdisjoint(notes)
            combined = {}
            if scan in joins:
                pairs = display["joined"] = joins.pop(scan)
                # The two feet of one crossing can have separate old numbers.
                secondary = {also for _, also in pairs}
                assert len(secondary) == len(pairs)
                assert not secondary.intersection(primary for primary, _ in pairs)
                for primary, also in pairs:
                    assert by_id[primary][1] == by_id[also][1]
                    assert not by_id[also][9]
                    assert also not in display.get("folio", {}).get("ids", [])
                    if also in changes:
                        assert by_id[also][2:4] == ["Held aside", "?"]
                        assert changes[primary] == changes[also] and len(changes[primary][0]) == 1
                        del changes[also]
                    else:
                        # Repartition a held box, or identify a second box
                        # covering part of a labelled outline in the same run.
                        other = by_id[also]
                        assert other[3] != "?"
                        labels, note, _ = changes[primary]
                        # A former cup or slant can supply one foot of the
                        # larger outline. Its label and ID stay in the note.
                        included = (tuple(labels), other[2]) in {
                            (("Bare",), "Group 296"), (("Marked",), "Group 296"),
                            (("Group 4",), "Bare"), (("Group 4",), "Group 296"),
                            (("Crossed return",), "Bare"),
                            (("Crossed return",), "Group 87"), (("Crossed return",), "Group 296"),
                            (("Group 64",), "Group 296"),
                            (("Group 64",), "Group 36005026"),
                            (("Group 64", "Group 63"), "Group 296"),
                            (("Group 3", "Marked"), "Group 1"),
                            (("Group 3",), "Group 1"), (("Group 799",), "Group 296"),
                            (("Group 799",), "Group 36005026"), (("Group 799",), "Group 75"),
                        }
                        if included:
                            assert str(also) in note and codes[other[2]] in note
                        else:
                            assert labels.count(other[2]) == 1
                        assert by_id[primary][4] == other[4]
                        if included or len(labels) == 1:
                            x, y, r, b = by_id[primary][5:9]
                            l, t, u, v = other[5:9]
                            # At 196016047–048 a dark horizontal stroke fills
                            # the one-pixel gap between the old rectangles.
                            gap = max(x, l) - min(r, u)
                            bridged = (labels == ["Group 799"] and other[2] == "Group 36005026"
                                       and (primary, also) == (196016048, 196016047) and gap == 1)
                            assert (gap < 0 or bridged) and max(y, t) < min(b, v)
                        previous = combined.get(primary, by_id[primary][5:9])
                        combined[primary] = [op(a,b) for op,a,b in
                                             zip((min,min,max,max), previous, other[5:9])]
            for ink, (labels, note, tags) in changes.items():
                assert by_id[ink][3] == "?" and not by_id[ink][9]
                if any(g in EXTRA for g in labels):
                    assert len(labels) == 1 and by_id[ink][2] in ("Held aside", labels[0])
                    display.setdefault("extraKey", {})[labels[0]] = EXTRA[labels[0]]
                else:
                    assert by_id[ink][2] == "Held aside"
                assert ink not in display.get("folio", {}).get("ids", [])
                notes[ink] = note
                # One explicit rectangle can narrow a box that also caught
                # strokes from a different line. Keep the original in the index.
                if len(labels) == 1 and ink not in regions:
                    groups[ink] = labels[0]
                    if tags[0]:
                        display.setdefault("inkVariants", {})[ink] = tags[0]
                else:
                    if any(tags):
                        display.setdefault("partVariants", {})[ink] = tags
                    boxes = regions.pop(ink)
                    assert len(labels) == len(boxes)
                    x, y, x1, y1 = by_id[ink][5:9]
                    if ink in combined:
                        l, t, r, b = combined[ink]
                        x, y, x1, y1 = min(x,l), min(y,t), max(x1,r), max(y1,b)
                    assert all(x <= a < b <= x1 and y <= c < d <= y1 for a,c,b,d in boxes)
                    display.setdefault("details", {})[ink] = [
                        [g, False, *box] for g, box in zip(labels, boxes)]
        if scan == 81:
            # f41r, upper right, last line. The old hook box also holds a short slant.
            arch, end = 81010021, 81010022
            assert by_id[arch][1:4] == [8101004, "Group 57", "✦"]
            assert by_id[end][1:4] == [8101004, "Group 63", "◈"]
            display.setdefault("joined", []).append([arch, end])
            display["local13"] = {arch: [by_id[arch][5:9], [2165, 555, 2180, 569],
                                         [2168, 535, 2208, 569]]}
            display.setdefault("tentative", []).append(arch)
            display.setdefault("inkNotes", {})[arch] = (
                "One likely slant before a broad open return. The low join is faint. "
                "The index put both under G63 at 81010022.")
        if scan == 130:
            # The right leg is continuous with the arch. Preserve the old cup in the index.
            ink = 130099006
            assert by_id[ink][1:4] == [13009902, "Group 296", "●"]
            display.setdefault("localGroups", {})[ink] = "Group 57"
            display.setdefault("inkNotes", {})[ink] = (
                "A short right leg descends from the top of the arch. Compare 130070006. "
                "The index recorded an open cup (G296).")
        if scan == 197:
            # Control in review/f112r-1. Retain the source label for comparison.
            ink = 197003028
            assert by_id[ink][1:4] == [19700306, "Group 63", "◈"]
            assert ink not in display.get("localGroups", {})
            display.setdefault("localGroups", {})[ink] = "Group 30001014"
            display.setdefault("inkVariants", {})[ink] = "G9a"
            display.setdefault("inkNotes", {})[ink] = (
                "The thick scoop turns upward at the far right rim and ends in a free tip. "
                "No foot projects past the turn. Earlier index G63. Compare the projecting foot at 130040018.")
        if scan == 200:
            # The last component has a projecting foot. Keep the four guide
            # boxes and raw G13, bypassing its automatic bowl in every view.
            ink = 200002019
            assert by_id[ink][1:4] == [20000205, "Group 13", "?"]
            boxes = parts.pop(ink)
            assert len(boxes) == 4 and boxes[-1] == [1107, 294, 1139, 340]
            labels = ["Group 57", "Group 36005026", "Group 36005026", "Group 63"]
            display.setdefault("details", {})[ink] = [
                [label, False, *box] for label, box in zip(labels, boxes)]
            display.setdefault("inkNotes", {})[ink] = (
                "Arch and two free slants. The hook rises from the upper side of a dark foot "
                "that projects beyond it. Contrast the rounded outer rim at 200002022. "
                "The old G13 guide supplied a G9 ending.")
        if scan == 195:
            # f111r. Repartition already named guides, leaving the index and ink IDs intact.
            # On row 37 the second number now covers the middle and last cups separately.
            # On row 38 only the first guide splits. The final G296 stays in place.
            revised = {
                195037019: (["Bare", "◆"], [["Group 296", False, 992, 2142, 1011, 2161]],
                            "First of three low cups. The upper tip is free."),
                195037020: (["Group 296", "●"], [["Group 296", False, 1008, 2142, 1027, 2161],
                                                 ["Group 296", False, 1023, 2142, 1045, 2161]],
                            "Two G296 cups share this number. The tips may touch. A faint G2 is also possible."),
                195038015: (["Bare", "◆"], [["Group 296", False, 925, 2203, 945, 2220],
                                            ["Bare", False, 941, 2194, 994, 2220]],
                            "G296 then G2 share this ink number. The first cup touches the pair low down.")
            }
            assert by_id[195038016][2:4] == ["Group 296", "●"]
            for ink, (prior, boxes, note) in revised.items():
                assert by_id[ink][2:4] == prior and not by_id[ink][9]
                assert ink not in display.get("localGroups", {}) and ink not in display.get("details", {})
                assert ink not in display.get("inkNotes", {})
                display.setdefault("details", {})[ink] = boxes
                display.setdefault("inkNotes", {})[ink] = note
        # Recheck of already named cups. Keep the original numbered records and
        # link both numbers when the earlier guides covered the same bend.
        for edit in cups.pop(scan, []):
            ids = [int(edit["ink"])] + ([int(edit["also"])] if edit["also"] else [])
            ink = ids[0]
            assert [by_id[i][2] for i in ids] == edit["prior"].split("|")
            assert all(by_id[i][1] == by_id[ink][1] and not by_id[i][9] for i in ids)
            prior = [by_id[i][2] for i in ids]
            assert any(g in ("Bare", "Group 296") for g in prior)
            assert all(i not in display.get(field, {}) for i in ids
                       for field in ("localGroups", "details", "inkNotes", "local13"))
            assert not any(set(ids).intersection(pair) for field in ("joined", "shared")
                           for pair in display.get(field, []))
            boxes = json.loads(edit["parts"])
            allowed = {"Bare", "Group 296", prior[0]}
            # A cup may already supply a foot of the adjoining construction.
            if prior[0] not in ("Bare", "Group 296"):
                assert prior[0] in ("Group 4", "Group 7", "Group 57", "Group 75")
                assert prior[1:] == ["Group 296"] and len(boxes) == 1 and boxes[0][0] == prior[0]
                a, b = [by_id[i][5:9] for i in ids]
                # At cup-audit site 1846 the continuous G4 crossing spans
                # three pixels between the registered boxes.
                gap = max(a[0], b[0]) - min(a[2], b[2])
                assert (gap < 0 or (ids == [49004003, 49004004] and gap == 3))
                assert max(a[1], b[1]) < min(a[3], b[3])
                assert boxes[0][2:] == [op(x,y) for op,x,y in zip((min,min,max,max), a,b)]
            elif len(boxes) == 1 and boxes[0][0] in ("Group 63", "Marked"):
                # Only a single reviewed cup can acquire a high hook. A
                # detached mark above a bar extends its guide upwards.
                new = boxes[0][0]
                assert prior == (["Bare"] if new == "Marked" else ["Group 296"])
                l, t, r, b = by_id[ink][5:9]
                assert boxes[0][2:] == [l, boxes[0][3], r, b]
                assert (boxes[0][3] < t if new == "Marked" else boxes[0][3] == t)
                allowed = {new}
            else:
                assert all(g in ("Bare", "Group 296") for g in prior)
            assert boxes and all(g in allowed and not doubtful
                                 and 0 <= l < r <= w and 0 <= t < b <= h
                                 for g, doubtful, l, t, r, b in boxes)
            if len(ids) == 2:
                display.setdefault("joined", []).append(ids)
            display.setdefault("details", {})[ink] = boxes
            display.setdefault("inkNotes", {})[ink] = edit["note"]
        if scan in tips:
            # Only the last component carries the observation, never the entire G13.
            display["returnTips"] = tips.pop(scan)
            for ink in display["returnTips"]:
                boxes = display.get("local13", {}).get(ink) or parts[ink]
                assert 2 <= len(boxes) <= 5
        if scan in unresolved:
            display["openReview"] = unresolved.pop(scan)
            for ink in display["openReview"]:
                assert by_id[ink][3] == "?" and by_id[ink][2] != "Group 13"
                assert ink not in display.get("folio", {}).get("ids", [])
                assert ink not in display.get("inkNotes", {})
                assert all(ink not in pair for pair in display.get("joined", []))
        if scan in separate:
            # Scope belongs to one occurrence. Never suppress a dictionary
            # group or infer the scope of a neighbouring mark from its x/y.
            other = display["separate"] = {}
            for ink, entry in separate.pop(scan).items():
                mark = by_id[ink]
                assert mark[1:3] == [int(entry["run"]), entry["original"]]
                if entry["condition"] == "Previously labelled":
                    # The complete oval between two questions in the opening on f116v.
                    assert (ink, mark[2], mark[3]) == (206952002, "Group 87", "▲")
                    separate_labels += 1
                else:
                    assert mark[3] == "?"
                assert mark[5:9] == [int(entry[k]) for k in ("left","top","right","bottom")]
                assert mark[2] != "Group 13" and ink not in display.get("inkNotes", {})
                assert ink not in display.get("folio", {}).get("ids", [])
                assert all(ink not in pair for f in ("joined","shared") for pair in display.get(f, []))
                prior = display.get("openReview", {}).get(ink)
                if mark[3] == "?":
                    assert entry["condition"] == (prior[0] if prior else "Unreviewed")
                else:
                    assert not prior
                other[ink] = [entry["category"], entry["note"]]
        for first, second in display.get("shared", []):
            assert by_id[first][2:4] == by_id[second][2:4]
            assert by_id[first][3] != "?"
            shared += 1
        # A long arm can put a box before the sign to its left at body height.
        # Move complete records, retaining source IDs, boxes and annotations.
        for edit in order.pop(scan, []):
            first, second = (by_id[int(edit[k])] for k in ("first", "second"))
            i = kept.index(second)
            assert kept[i+1] is first and first[1] == second[1] == int(edit["run"])
            kept[i:i+2] = [first, second]
            anchors = display.setdefault("anchors", {})
            for k, item in (("first", first), ("second", second)):
                anchors[str(item[0])] = [int(edit[k+"_x"]), int(edit[k+"_y"])]
        for n, (x, y) in display.get("anchors", {}).items():
            l,t,r,b = by_id[int(n)][5:9]
            assert l <= x <= r and t <= y <= b
        book.append(dict(scan=scan, label=label, width=w, height=h, source=row["file"],
                         yale=row["yale_original_url"], polygon=poly, splits=splits,
                         size=len(kept), **display))
        write_js(HERE / f"data/{scan:03}.js", f"receive({scan},", kept, ");")
    assert not numbers and not tips and not reviews and not unresolved and not regions and not joins and not separate and not cups and not order
    digits = sum(len(pg["folio"]["ids"]) for pg in book if "folio" in pg)
    assert set(counts) == set(MARKS.values()) | {"?"}
    assert sum(counts.values()) + len(excluded) == sum(map(len, records.values()))
    # A suffix describes a particular outline. It never creates a new key symbol.
    variants = {}
    for pg in book:
        tagged = [(ink, pg["localGroups"][ink], tag) for ink, tag in pg.get("inkVariants", {}).items()]
        for ink, tags in pg.get("partVariants", {}).items():
            components = pg["details"][ink]
            assert len(components) == len(tags)
            tagged.extend((ink, part[0], tag) for part, tag in zip(components, tags) if tag)
        for ink, group, tag in tagged:
            assert tag[:-1] == codes[group] and "a" <= tag[-1] <= "z"
            entry = dict(group=group, description=VARIANT_NAMES[tag])
            assert tag not in variants or variants[tag] == entry
            variants[tag] = entry
    for pg in book:
        for tag, _ in pg.get("returnTips", {}).values():
            assert MARKS[variants[tag]["group"]] == "▷"
    # Keep visual variants separate from earlier corrections to sign identity.
    # A G7 can occur inside an entry with more than one component.
    arms = REVIEW / "visual/g7"
    for code,(symbol,name) in json.loads((arms/"forms.json").read_text()).items():
        variants[code] = dict(group="Group 7", description=name, symbol=symbol)
    with (arms/"catalogue.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["book"] != "1":
                continue
            page = book[int(r["scan"])-1]
            assert variants[r["code"]]["group"] == "Group 7"
            page.setdefault("g7", {})[r["ink"]] = r["code"]
    add_g3(book, variants)
    write_js(HERE / "book.js", "const book=", dict(key=MARKS, codes=codes, variants=variants, pages=book))
    write_js(HERE / "lines/map.js", "const lineMap=", line_map(records, book))
    write_js(HERE / "parts.js", "const group13=", parts)
    write_js(HERE / "samples.js", "const specimens=", key_samples(records))
    with (HERE / "outside.csv").open("w") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["scan", "ink", "segment", "left", "top", "right", "bottom"])
        out.writerows(excluded)
    raised = [boxes for pg in book for boxes in pg.get("raisedReturn", {}).values()]
    joined = sum(len(pg.get("joined", [])) for pg in book)
    # A local division can also redraw an already classified neighbour.
    questions = counts["?"] - len(parts) - digits - len(raised)
    symbols = counts.total() - shared - joined + sum(len(v)-1 for v in parts.values()) + sum(len(v)-1 for v in raised)
    for pg in book:
        if not pg.get("inkNotes"):
            continue
        original = {r[0]: r[4] for r in records[str(pg["scan"])]}
        questions -= sum(original[i]=="?" for i in pg.get("localGroups", {}))
        for fields in ("details","local13"):
            for ink, boxes in pg.get(fields, {}).items():
                symbols += len(boxes)-1
                questions -= original[ink] == "?"
        questions -= sum(original[i]=="?" for _,i in pg.get("joined", []))
    separate_count = sum(len(pg.get("separate", {})) for pg in book)
    print(len(book), "scans,", counts.total(), "on-page records,", digits, "folio digits,",
          questions - separate_count + separate_labels, "question marks,", separate_count, "separate marks,",
          len(excluded), "outside page edges")
    print(sum(len(pg["rings"]) if "rings" in pg else len(pg["splits"]) + 1 for pg in book), "individual views,",
          symbols - questions - digits - separate_labels, "symbols with separate slants,",
          len(parts) + sum(len(pg.get("local13",{})) for pg in book), "Group 13 locations")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plates", action="store_true", help="Make full-size browser copies of the Yale photographs")
    args = parser.parse_args()
    if args.plates:
        (HERE / "plates").mkdir(exist_ok=True)
        with ThreadPoolExecutor(5) as pool:
            list(pool.map(plate, SCANS))
    publish(*index())
    from symbol_gallery import publish as publish_dictionary
    publish_dictionary()
    subprocess.run([sys.executable, HERE.parent / "reading-book/build.py"], check=True)

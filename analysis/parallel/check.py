"""Cross-check the saved edition and optionally exercise every panel in Chrome."""
import argparse
import csv
import json
from pathlib import Path
import subprocess
import tempfile

from build import HERE, ROOT, SCANS, MARKS, outlines, inside, index, key_samples, foliation, group_codes, check_rings, line_map
from review.make_queue import inventory, read


def verify():
    from PIL import Image
    book = json.loads((HERE / "book.js").read_text().removeprefix("const book=").rstrip(";\n"))
    assert book["key"] == MARKS
    polygons = outlines()
    records, guides = index()
    levels = json.loads((HERE / "lines/map.js").read_text().removeprefix("const lineMap=").rstrip(";\n"))
    assert levels == json.loads(json.dumps(line_map(records, book["pages"])))
    assert len(levels) == 213 and sum(len(pg["rows"]) for pg in levels.values()) == 4168
    assert book["codes"] == group_codes(records)
    with (HERE / "review/decisions.tsv").open() as f:
        reviews = list(csv.DictReader(f, delimiter="\t"))
    assert len({r["ink"] for r in reviews}) == len(reviews)
    symbols = {r["group"]: r["symbol"] for r in read(HERE / "groups.tsv")}
    cup_edits = {}
    for filename, count in (("cups.tsv", 24), ("guided-cups.tsv", 19), ("audit-cups.tsv", None), ("ring-cups.tsv", 1)):
        entries = list(read(HERE / filename))
        if count is None:
            assert entries == list(read(HERE.parent / "cup-audit/results/edits.tsv"))
        else:
            assert len(entries) == count
        for r in entries:
            assert r["ink"] not in cup_edits
            cup_edits[r["ink"]] = r
    assert not set(cup_edits).intersection(r["ink"] for r in reviews)
    assert sorted((p["scan"], primary, also) for p in book["pages"] if p["scan"] not in (202, 203)
                  for primary, also in p.get("joined", [])) == sorted(
        [(int(r["scan"]), int(r["primary"]), int(r["also"])) for r in read(HERE / "review/joins.tsv")]
        + [(81, 81010021, 81010022)]
        + [(int(r["scan"]), int(r["ink"]), int(r["also"])) for r in cup_edits.values() if r["also"] and r["scan"] not in ("202","203")])
    # Previously labelled shapes on f111r are outside the question-mark queue.
    low_turns = {
        "195037019": ("Bare", [["Group 296", False, 992,2142,1011,2161]]),
        "195037020": ("Group 296", [["Group 296", False, 1008,2142,1027,2161], ["Group 296", False, 1023,2142,1045,2161]]),
        "195038015": ("Bare", [["Group 296", False, 925,2203,945,2220], ["Bare", False, 941,2194,994,2220]]),
    }
    parts_by_ink = {}
    for r in read(HERE / "review/parts.tsv"):
        parts_by_ink.setdefault(r["ink"], []).append([int(r[k]) for k in ("left","top","right","bottom")])
    assert {r["ink"] for r in reviews if "+" in r["reading"]} <= set(parts_by_ink)
    assert set(parts_by_ink) <= {r["ink"] for r in reviews}
    unresolved = list(read(HERE / "review/open.tsv"))
    assert len({r["ink"] for r in unresolved}) == len(unresolved)
    assert {(p["scan"], i): v for p in book["pages"] for i, v in p.get("openReview", {}).items()} == {
        (int(r["scan"]), r["ink"]): [r["condition"], r["note"]] for r in unresolved}
    assert {int(r["scan"]) for r in reviews} <= {p["scan"] for p in book["pages"]} - {202}
    followup = [r for r in reviews if r["scan"] == "203"]
    assert [(r["ink"], r["reading"]) for r in followup] == [("203019064", "G799")]
    assert book["codes"]["Group 30001014"] == "G9" and book["codes"]["Group 36005026"] == "G8"
    g7 = HERE.parent/"dictionary/10-review/visual/g7"
    forms = json.loads((g7/"forms.json").read_text())
    assert set(forms) == {"G7a","G7b","G7m","G7u","G7x"}
    assert {(p["scan"], i): v for p in book["pages"] for i,v in p.get("g7",{}).items()} == {
        (int(r["scan"]), r["ink"]): r["code"] for r in read(g7/"catalogue.tsv") if r["book"]=="1"}
    g3 = g7.parent/"g3"
    heads = json.loads((g3/"forms.json").read_text())
    assert set(heads) == {"G3a","G3b","G3u"}
    assert {(p["scan"], i): v for p in book["pages"] for i,v in p.get("g3",{}).items()} == {
        (int(r["scan"]), r["ink"]): r["code"] for r in read(g3/"catalogue.tsv")}
    assert book["variants"] == {
        **{code:dict(group="Group 3",description=name,symbol=glyph) for code,(glyph,name) in heads.items()},
        **{code:dict(group="Group 7",description=name,symbol=glyph) for code,(glyph,name) in forms.items()},
        "G9a": {"group": "Group 30001014", "description": "Open return"},
        "G9b": {"group": "Group 30001014", "description": "Apparently closed return"},
        "G63a": {"group": "Group 63", "description": "High hook with a long upright foot"}}
    with (HERE / "return-tips.tsv").open() as f:
        tips = {(int(r["scan"]), r["ink"]): [r["variant"], r["lower_contact"]]
                for r in csv.DictReader(f, delimiter="\t")}
    assert {(p["scan"], i): v for p in book["pages"] for i,v in p.get("returnTips",{}).items()} == tips
    parts = json.loads((HERE / "parts.js").read_text().removeprefix("const group13=").rstrip(";\n"))
    samples = json.loads((HERE / "samples.js").read_text().removeprefix("const specimens=").rstrip(";\n"))
    assert samples == json.loads(json.dumps(key_samples(records)))
    assert samples["covers"]["Group 4"] == 131222
    assert samples["covers"]["Crossed return"] == 151009007
    assert [len(parts[str(n)]) for n in samples["examples"]] == [2,3,4,5]
    outside = list(csv.DictReader((HERE / "outside.csv").open()))
    removed = {int(r["ink"]) for r in outside}
    assert len(removed) == len(outside)
    assert all(int(r["segment"]) > 900 for r in outside)
    assert len(SCANS) == len(book["pages"]) == 213
    numbers = foliation()
    missing = {12, 59, 60, 61, 62, 63, 64, 74, 91, 92, 97, 98, 109, 110}
    assert [int(f["value"]) for f in numbers.values()] == sorted(set(range(1, 117)) - missing)
    assert sum(len(f["ids"]) for f in numbers.values()) == 210
    count = 0
    for src, pg in zip(SCANS, book["pages"]):
        k = src["order"]
        n = int(k)
        assert pg["scan"] == n and pg["source"] == src["file"] and pg["yale"] == src["yale_original_url"]
        assert (ROOT / src["file"]).stat().st_size == int(src["bytes"])
        assert pg["polygon"] == polygons[k]["polygon"]
        assert pg["splits"] == polygons[k].get("splits", [])
        with Image.open(HERE / f"plates/{n:03}.jpg") as im:
            assert im.size == (int(src["width"]), int(src["height"]))
            im.verify()
        text = (HERE / f"data/{n:03}.js").read_text()
        rows = json.loads(text.removeprefix(f"receive({n},").removesuffix(");\n"))
        assert pg.get("rings") == polygons[k].get("rings")
        if n == 158:
            check_rings(pg, rows, pg["width"], pg["height"])
            assert len(rows) == 2331 and len({r[1] for r in rows}) == 503
        shown = {r[0]:r for r in rows}
        assert pg.get("folio") == numbers.get(k)
        if n in (202, 203):
            fresh = {i:r for i,r in cup_edits.items() if int(r["scan"]) == n}
            joined_cups = [[int(i),int(r["also"])] for i,r in fresh.items() if r["also"]]
            for i,r in fresh.items():
                ids = [int(i)] + ([int(r["also"])] if r["also"] else [])
                assert [shown[k][2] for k in ids] == r["prior"].split("|")
                assert pg["details"][i] == json.loads(r["parts"])
                assert pg["inkNotes"][i] == r["note"]
                assert all(str(k) not in pg["localGroups"] for k in ids)
        if n == 202:
            assert {k: book["codes"][v] for k,v in pg["localGroups"].items() if k.startswith("202001")} == {
                "202001008":"G63", "202001019":"G63", "202001020":"G7", "202001024":"G75",
                "202001025":"G64", "202001028":"G64", "202001037":"G64", "202001039":"G64",
                "202001047":"G63"}
            assert {ink for ink in pg["tentative"] if ink<202002000} == {202001024, 202001025}
            assert pg["inkNotes"]["202001023"] == "Unreadable"
            assert pg["joined"] == [[202001019, 202001018], [202011024, 202011023],
                                    [202021011, 202021010], [202029033, 202029034]] + joined_cups
            assert pg["local13"] == {"202026023": guides[202026023]}
            assert pg["extraKey"] == {"Group 169008002": "◐"}
            assert pg["localGroups"]["202018047"] == "Group 169008002"
            assert shown[202001018][3] == "▼" and shown[202001019][3] == "?"
            assert set(pg["inkNotes"])-fresh.keys() | {str(b) for _,b in pg["joined"] if shown[b][3]=="?"} == (
                {str(r[0]) for r in rows if r[3]=="?" and r[2]!="Group 13"} | {"202007013","202011025"})
            assert len(pg["inkNotes"].keys()-pg["details"].keys()-pg["local13"].keys()-pg["localGroups"].keys()) == 5
            assert (HERE / pg["transcript"]).is_file()
        elif n == 203:
            assert pg["raisedReturn"] == {"131038": guides[131038]}
            assert shown[131038][2:4] == ["Held aside", "?"]
            assert {k: book["codes"][v] for k,v in pg["localGroups"].items()} == {
                "131456": "G64", "203014044": "G57", "203014045": "G63", "131218": "G64",
                "203010002": "G2", "203008024": "G63", "203011047": "G9", "203036005": "G9",
                "203041008": "G75", "203042006": "G54", "203019064": "G799"}
            assert set(pg["tentative"]) == {131218,203014044,203014045,203036005,203041008}
            assert pg.get("joined", []) == joined_cups
            assert len(pg["inkNotes"]) == 11 + len(fresh) and pg["inkNotes"]["203019064"] == followup[0]["note"]
            assert pg["inkVariants"] == {"203011047": "G9a", "203036005": "G9b"}
            assert {k for k,v in pg["inkNotes"].items() if v=="Unreadable"} == {"203009002","203011002"}
            assert pg["inkNotes"]["203022038"] == "Unclassified"
            assert all(shown[int(ink)][2:4] == ["Held aside", "?"] for ink in pg["localGroups"])
            assert shown[131411][2:4] == ["Group 64", "★"]
            with (HERE / "115r/crossings.tsv").open() as f:
                crossings = {int(r["ink"]): r["sign"] for r in csv.DictReader(f, delimiter="\t")}
            assert crossings[131222] == "◣" and list(crossings.values()).count("◣") == 9
            assert {i for i, sign in crossings.items() if sign == "◤"} == {203013051, 203035044}
            assert {r[0]: r[3] for r in rows if r[3] in ("◣", "◤")} == crossings
            assert [shown[i][3] for i in (131149, 131150)] == ["■", "◆"]
            assert [shown[i][3] for i in (203037036, 203037037)] == ["△", "◆"]
            assert [shown[i][3] for i in (203035043, 203035044, 203035045)] == ["◆", "◤", "✚"]
            assert (HERE / pg["transcript"]).is_file()
        else:
            assert "raisedReturn" not in pg
            changes = [r for r in reviews if int(r["scan"]) == n]
            actual = {k: book["codes"][v] for k, v in pg.get("localGroups", {}).items()}
            for ink, tag in pg.get("inkVariants", {}).items():
                assert actual[ink] == tag[:-1] and book["variants"][tag]["group"] == pg["localGroups"][ink]
                actual[ink] = tag
            assert pg.get("partVariants", {}).keys() <= pg.get("details", {}).keys()
            if n == 195:
                assert low_turns.keys() <= pg["details"].keys()
                assert shown[195038016][2:4] == ["Group 296", "●"]
                assert "195038016" not in actual and "195038016" not in pg["details"]
            for ink, parts_here in pg.get("details", {}).items():
                if ink == "200002019":
                    assert n == 200 and shown[200002019][1:4] == [20000205, "Group 13", "?"]
                    assert ink not in parts and ink not in actual
                    assert [p[2:] for p in parts_here] == guides[200002019]
                    assert [book["codes"][p[0]] for p in parts_here] == ["G57", "G8", "G8", "G63"]
                    assert not any(p[1] for p in parts_here)
                    continue
                if ink in cup_edits:
                    edit = cup_edits[ink]
                    ids = [int(ink)] + ([int(edit["also"])] if edit["also"] else [])
                    assert n == int(edit["scan"]) and ink not in actual
                    assert [shown[i][2] for i in ids] == edit["prior"].split("|")
                    assert parts_here == json.loads(edit["parts"])
                    continue
                if ink in low_turns:
                    prior, expected_parts = low_turns[ink]
                    assert n == 195 and ink not in actual and shown[int(ink)][2] == prior
                    assert parts_here == expected_parts
                    continue
                assert ink not in actual and not any(p[1] for p in parts_here)
                assert [p[2:] for p in parts_here] == parts_by_ink[ink]
                tags = pg.get("partVariants", {}).get(ink, [None] * len(parts_here))
                assert len(tags) == len(parts_here)
                assert all(tag is None or book["variants"][tag]["group"] == p[0]
                           for tag, p in zip(tags, parts_here))
                actual[ink] = "+".join(tag or book["codes"][p[0]] for tag, p in zip(tags, parts_here))
            notes = dict(pg.get("inkNotes", {}))
            for ink, edit in cup_edits.items():
                if n == int(edit["scan"]):
                    assert notes.pop(ink) == edit["note"]
            if n == 195:
                for ink in low_turns:
                    assert notes.pop(ink)
            if n == 81:
                # This correction regroups two already labelled sites, outside the question queue.
                assert shown[81010021][1:4] == [8101004, "Group 57", "✦"]
                assert shown[81010022][1:4] == [8101004, "Group 63", "◈"]
                assert pg["local13"] == {"81010021": [
                    shown[81010021][5:9], [2165, 555, 2180, 569], [2168, 535, 2208, 569]]}
                assert pg["tentative"] == [81010021] and [81010021, 81010022] in pg["joined"]
                assert "G63 at 81010022" in notes.pop("81010021")
            if n == 130:
                assert shown[130099006][1:4] == [13009902, "Group 296", "●"]
                assert actual.pop("130099006") == "G57"
                assert "130070006" in notes.pop("130099006")
            if n == 197:
                assert shown[197003028][1:4] == [19700306, "Group 63", "◈"]
                assert actual.pop("197003028") == "G9a"
                assert "130040018" in notes.pop("197003028")
            if n == 200:
                assert "200002022" in notes.pop("200002019")
            for primary, also in pg.get("joined", []):
                assert str(also) not in actual and shown[primary][1] == shown[also][1]
                if str(primary) in cup_edits:
                    assert str(also) == cup_edits[str(primary)]["also"]
                    continue
                if (primary, also) == (81010021, 81010022):
                    assert n == 81
                    continue
                if shown[also][3] != "?":
                    labels = actual[str(primary)].split("+")
                    prior = book["codes"][shown[also][2]]
                    included = (actual[str(primary)], prior) in {
                        ("G4", "G2"), ("G4", "G296"),
                        ("G6", "G87"), ("G6", "G296"),
                        ("G64", "G8"),
                        ("G3+G5", "G1"),
                        ("G3", "G1"), ("G799", "G296"),
                        ("G2", "G296"), ("G5", "G296"), ("G6", "G2"), ("G64", "G296"),
                        ("G64+G63", "G296"), ("G799", "G8"), ("G799", "G75"),
                    }
                    if included:
                        assert str(also) in notes[str(primary)] and prior in notes[str(primary)]
                    else:
                        assert labels.count(prior) == 1
                    if included or len(labels) == 1:
                        x, y, r, b = shown[primary][5:9]
                        l, t, u, v = shown[also][5:9]
                        if primary == 196016048:
                            assert (also, prior, labels) == (196016047, "G8", ["G799"])
                            assert u == 2473 and x == 2474
                        else:
                            assert max(x, l) < min(r, u)
                        assert max(y, t) < min(b, v)
                    continue
                actual[str(also)] = actual[str(primary)]
                notes[str(also)] = notes[str(primary)]
            assert actual == {r["ink"]: r["reading"] for r in changes}
            assert notes == {r["ink"]: r["note"] for r in changes}
            for r in changes:
                original, token = shown[int(r["ink"])][2:4]
                assert token == r["previous"] == "?"
                if original != "Held aside":
                    assert pg["localGroups"][r["ink"]] == original
                group = pg.get("localGroups", {}).get(r["ink"])
                if group and group not in MARKS:
                    assert pg["extraKey"][group] == symbols[group]
        if k in numbers:
            folio = numbers[k]
            assert pg["label"].startswith((folio["value"]+"r", folio["value"]+"v"))
            digits = [shown[ink] for ink in folio["ids"]]
            assert all(a[5] < b[5] for a, b in zip(digits, digits[1:]))
            for digit, mark in zip(folio["value"], digits):
                assert mark[2] in ("Group 900" + digit, "Held aside")
                assert mark[3] == "?" and mark[6] < 400 and mark[5] > 1700
        assert len(shown) == pg["size"] == len(rows)
        count += len(rows)
        for id_, word, line, group, shape, angle, l, t, r, b, feature in records[k]:
            if inside((l+r)/2, (t+b)/2, pg["polygon"]):
                assert shown.pop(id_) == [id_, word, group, shape, angle, l, t, r, b, int(feature)]
                assert MARKS.get(group,"?") == shape
                if group == "Group 13" and id_ != 200002019:
                    assert parts.pop(str(id_)) == guides[id_]
            else:
                removed.remove(id_)
        assert not shown
    original_details = {r["ink"] for r in read(HERE / "114v/details.tsv")}
    assert not original_details.intersection(cup_edits)
    assert set(parts_by_ink) | low_turns.keys() | cup_edits.keys() | original_details | {"200002019"} == {
        ink for pg in book["pages"] for ink in pg.get("details", {})}
    assert not removed and not parts
    expected = [{k: str(v) for k, v in r.items()} for r in inventory(book)]
    visible = {r["ink"]: r for r in expected}
    separate = list(read(HERE / "review/scope/locations.tsv"))
    assert len({r["ink"] for r in separate}) == len(separate)
    assert {(p["scan"], i): v for p in book["pages"] for i, v in p.get("separate", {}).items()} == {
        (int(r["scan"]), r["ink"]): [r["category"], r["note"]] for r in separate}
    assert not visible.keys() & {r["ink"] for r in separate}
    indexed = {**visible, **{r["ink"]:r for r in separate}}
    for r in unresolved:
        assert indexed[r["ink"]]["condition"] == r["condition"]
        assert indexed[r["ink"]]["reviewed"] == r["batch"]
    assert list(read(HERE / "review/queue.tsv")) == expected, "Refresh with python3 review/make_queue.py"
    print("Verified", len(expected), "question marks in the review queue")
    print("Verified", count, "on-page records and", len(outside), "locations outside the outlines")


def test_browser(browser):
    html = (HERE / "index.html").read_text().replace("</body>", '<script defer src="check.js"></script></body>')
    with tempfile.NamedTemporaryFile(dir=HERE, suffix=".html", mode="w") as page, tempfile.TemporaryDirectory() as profile:
        page.write(html)
        page.flush()
        result = subprocess.run([browser, "--headless", "--disable-gpu", "--disable-background-networking",
            "--no-first-run", "--no-default-browser-check", "--user-data-dir="+profile,
            "--window-size=980,720", "--virtual-time-budget=120000", "--dump-dom", Path(page.name).as_uri()],
            check=True, stdout=subprocess.PIPE, text=True, timeout=600)
        title = result.stdout.partition("<title>")[2].partition("</title>")[0]
        assert title.startswith("PASS "), title
        print(title)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", help="Path or name of a Chrome executable")
    args = parser.parse_args()
    verify()
    if args.browser:
        test_browser(args.browser)

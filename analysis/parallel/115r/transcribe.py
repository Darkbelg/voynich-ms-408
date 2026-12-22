"""Publish the f115r reading from the local geometric index and explicit visual decisions."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIEW = HERE.parent
REVIEW = VIEW.parent / "dictionary/10-review"
SYMBOLS = REVIEW / "visual/symbols"


def table(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter="\t" if path.suffix == ".tsv" else ",")


def saved(name, prefix, suffix=";"):
    text = (VIEW / name).read_text().strip()
    assert text.startswith(prefix) and text.endswith(suffix)
    return json.loads(text[len(prefix):-len(suffix)])


def publish():
    source = next(r for r in table(REVIEW / "corpus/sources.csv") if r["order"] == "203")
    assert hashlib.sha256((VIEW.parents[1] / source["file"]).read_bytes()).hexdigest() == source["sha256"]
    book = saved("book.js", "const book=")
    page = book["pages"][202]
    codes = book["codes"]
    assert page["label"] == "115r" and page["folio"]["value"] == "115"
    data = saved("data/203.js", "receive(203,", ");")
    records = {r[0]:r for r in data if r[0] not in page["folio"]["ids"]}
    parts = saved("parts.js", "const group13=")
    key = {r["group"]:r["symbol"] for r in table(SYMBOLS / "key.tsv")}
    changes = {int(r["ink"]):r for r in table(HERE / "decisions.tsv")}
    crossings = {}
    forms = {"Group 4": "Group 3", "Crossed return": "Group 7"}
    for r in table(HERE / "crossings.tsv"):
        ink = int(r["ink"])
        entry = records[ink]
        group = entry[2]
        assert entry[3] == r["sign"] == key[group] and entry[1] == int(r["run"])
        assert (r["stems_group"], r["bar_group"]) == (forms[group], "Bare")
        boxes = [list(map(int, r[k].split())) for k in ("stems_box", "bar_box")]
        l,t,u,b = entry[5:9]
        assert all(l<=x<z<=u and t<=y<v<=b for x,y,z,v in boxes)
        # Preserve the source boxes and narrow the Group 7 outline below the turn.
        shaft = None
        if group == "Crossed return":
            shaft = list(map(int, r["shaft_left_top_right"].split()))
            x,y,z = shaft
            a,c,d,e = boxes[0]
            assert a<x<z<d and c<y<e
        assert entry[1] not in crossings
        crossings[entry[1]] = dict(ink=ink, whole=entry[5:9], tall=boxes[0], bar=boxes[1],
                                    shaft=shaft, label=key[group]+" "+codes[group],
                                    part=key[forms[group]]+" "+codes[forms[group]])
    assert {c["ink"] for c in crossings.values()} == {r[0] for r in records.values() if r[2] in forms}
    assert len(crossings) == 11 and sum(c["shaft"] is not None for c in crossings.values()) == 2
    assert changes[131038]["reading"] == "▼▼◈" and len(page["raisedReturn"]["131038"]) == 3
    for ink, group in page["localGroups"].items():
        expected = f"[{key[group]}]" if int(ink) in page["tentative"] else key[group]
        assert changes[int(ink)]["reading"] == expected
    runs = []
    lines = []
    last = "end"
    for row in table(SYMBOLS / "words.tsv"):
        line = int(row["segment"])
        if row["scan"] != "203" or line > 45:
            continue
        if row["before"] == "start":
            assert last == "end" and line == len(lines) + 1
            lines.append("")
        else:
            assert row["before"] == last and line == len(lines)
            lines[-1] += ("·" if last.startswith("possible") else "") + ("^" if last.endswith("^") else "") + " "
        last = row["after"]
        raw, text, notes = [], [], []
        for n in map(int, row["ink"].split()):
            ink, word, group, token, *_ = records.pop(n)
            assert str(word) == row["word"]
            if group == "Group 13":
                token = "✦" + "▼" * (len(parts[str(ink)]) - 2) + "▷"
            elif token == "?":
                assert group == "Held aside"
            raw.append(token)
            if n in changes:
                decision = changes.pop(n)
                assert decision["previous"] == token, (n, token)
                token = decision["reading"]
                label = page["inkNotes"].get(str(n), "")
                if str(n) in page["localGroups"]:
                    code = page["inkVariants"].get(str(n)) or codes[page["localGroups"][str(n)]]
                    label = (code+" · "+label).removesuffix(" · ")
                notes.append(" · ".join(filter(None,[str(n), label, decision["note"]])))
            if token != "-":
                text.append(token)
        reading = "".join(text)
        lines[-1] += reading
        runs.append([line, word, reading, row["before"], last, row["box"], row["ink"],
                     "".join(raw), row["status"], " ".join(notes)])
    assert not records and not changes and last == "end"
    assert len(lines) == 45 and len(runs) == 450 and runs[5][2] == "▲◈▲▼▼◈"
    assert sum(r[4].startswith("possible") for r in runs) == 209
    with (HERE / "runs.tsv").open("w") as f:
        out = csv.writer(f, delimiter="\t", lineterminator="\n")
        out.writerow("line run reading before after box ink earlier earlier_status note".split())
        out.writerows(runs)
    # A local script can be opened under file:// without fetching the TSV.
    with (HERE / "lines.js").open("w") as f:
        f.write("const runs = [\n")
        for line, word, reading, _, gap, box, ink, earlier, status, note in runs:
            fields = [line, word, reading, gap, list(map(int, box.split())), ink, earlier, status, note]
            f.write(json.dumps(fields, ensure_ascii=False) + ",\n")
        f.write("]\nconst crossings = " + json.dumps(crossings, ensure_ascii=False) + "\n")
    (HERE / "transcription.txt").write_text("".join(f"{i:02}  {s}\n" for i,s in enumerate(lines,1)))
    body = "".join(lines)
    print(len(lines), "lines,", len(runs), "runs,", len(data)-3, "body locations,",
          body.count("?"), "open,", body.count("["), "tentative,", body.count("^"), "overhangs")


if __name__ == "__main__":
    publish()

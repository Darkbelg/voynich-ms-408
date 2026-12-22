"""Generate and check artificial comparison sheets. No project data inputs."""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

from matcher import build, conflict, query, read_rows, write_rows


def sheet():
    band = Image.new("L", (96, 32), 255)
    pen = ImageDraw.Draw(band)
    pen.ellipse((4, 8, 18, 24), outline=40, width=2)
    pen.line([(29, 6), (24, 25)], fill=40, width=2)
    pen.line([(40, 6), (36, 24), (49, 24), (55, 17)], fill=40, width=3)
    pen.line([(68, 7), (63, 24)], fill=40, width=2)
    pen.line([(72, 10), (89, 15), (78, 20)], fill=40, width=2)
    return band


def extent(name, scan, box, **overrides):
    record = dict(id=name, scan=scan, image_id=f"mock{scan}", panel="mock",
                  source=f"{scan}.png", box=box, context=[0, 0, 144, 144],
                  angles=[0], basis="synthetic drawing axes", scale="window",
                  parents=[], alternatives=[], uncertainty=[], group=f"g{scan}", support=[])
    record.update(overrides)
    return record


def fixtures(folder):
    folder.mkdir()
    bare = sheet()
    marked = bare.copy()
    marked.paste(40, (51, 4, 53, 6))
    window = marked.crop((32, 0, 64, 32))
    for scan in (901, 902, 903, 904, 905):
        frame = Image.new("L", (144, 144), 255)
        if scan == 902:
            frame.paste(marked.rotate(-90, expand=True), (16, 16))
        elif scan == 903:
            frame.paste(bare, (16, 16))
            frame.paste(window.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (48, 64))
            frame.paste(245, (48, 110, 50, 112))
        elif scan == 904:
            frame.paste(marked, (38, 51))
        else:
            frame.paste(marked, (16, 16))
        frame.save(folder / f"{scan}.png")
    # No interpolation in this diagnostic. Equal native pixel grids by construction.
    plain = bare.crop((32, 0, 64, 32))
    missing = ImageChops.subtract(plain, window)
    extra = ImageChops.subtract(window, plain)
    Image.merge("RGB", (missing, extra, extra)).save(folder / "difference.png")
    assert missing.getbbox() == (19, 4, 21, 6) and extra.getbbox() is None

    center = [48, 16, 80, 48]
    pair = [16, 16, 112, 48]
    turns = dict(angles=[0, 90, 270], basis="synthetic orientation alternatives",
                 uncertainty=["turn"])
    rows = [
        extent("a", 901, center, parents=["band"], support=["a-body", "a-dot"]),
        extent("dot", 901, [65, 17, 72, 25], parents=["a"], scale="detail", support=["a-dot"]),
        extent("band", 901, pair, scale="span"),
        extent("cut1", 901, [16, 16, 48, 48], parents=["band"], scale="partial",
               alternatives=["cut2"], uncertainty=["edge"]),
        extent("cut2", 901, [16, 16, 80, 48], parents=["band"], scale="partial",
               alternatives=["cut1"], uncertainty=["edge"]),
        extent("turned", 902, [16, 48, 48, 80], parents=["turned-band"], **turns),
        extent("turned-band", 902, [16, 16, 48, 112], scale="span", **turns),
        extent("bare", 903, center),
        extent("reflected-control", 903, [48, 64, 80, 96]),
        extent("faint", 903, [44, 106, 54, 116], scale="detail", uncertainty=["contrast"]),
        extent("empty", 903, [100, 100, 120, 120]),
        extent("outside", 903, [120, 100, 145, 130]),
        extent("repeat", 904, [70, 51, 102, 83], group="g901", support=["a-body", "a-dot"]),
        extent("unregistered", 904, [38, 51, 134, 83], group="g901", scale="span"),
    ]
    write_rows(folder / "input.jsonl", rows)
    write_rows(folder / "queries.jsonl", [
        rows[0], rows[2], rows[3], rows[4], rows[10],
        extent("new", 905, center, angles=[0, 180], uncertainty=["turn"]),
    ])


def verify(folder):
    index = folder / "index"
    build(folder / "input.jsonl", index)
    results = list(query(index, folder / "queries.jsonl", 20))
    write_rows(folder / "results.jsonl", results)
    by_id = {(r["query_id"], r["query_angle"]): r for r in results}
    assert len(by_id) == len(results) == 7
    a = by_id["a", 0]
    hits = {hit["id"]: hit for hit in a["hits"]}
    assert a["hits"][0]["id"] == "turned" and hits["turned"]["angle"] == 90
    assert hits["turned"]["score"] == 1 and len(hits["turned"]["turn_scores"]) == 3
    assert hits["reflected-control"]["score"] < hits["bare"]["score"] < 1
    assert hits["bare"]["query_excess"]["xy"] == [19, 4]
    assert not {"repeat", "unregistered", "band", "dot", "a"}.intersection(hits)
    assert a["suppressed"]["shared_ink"] and a["suppressed"]["unresolved_link"]
    band = by_id["band", 0]["hits"][0]
    assert (band["id"], band["angle"], band["score"]) == ("turned-band", 90, 1)
    for here, other in (("cut1", "cut2"), ("cut2", "cut1")):
        assert all(h["id"] != other for h in by_id[here, 0]["hits"])
    assert by_id["new", 0]["hits"][0]["id"] == "a"
    assert by_id["new", 180]["hits"][0]["angle"] == 270
    assert by_id["empty", 0]["status"] == "no_dark_contrast"
    losses = {r["id"]: r["reason"] for r in read_rows(index / "losses.jsonl")}
    assert losses == {"empty": "no_dark_contrast", "outside": "outside_context_or_frame"}
    indexed = read_rows(index / "occurrences.jsonl")
    assert len(indexed) == 14 and sum(len(r["views"]) for r in indexed) == 16
    assert all((index / r["source"]).is_file() for r in indexed)
    left = extent("l", 910, [10, 10, 20, 20], support=["l"])
    right = extent("r", 910, [20, 10, 30, 20], support=["r"])
    parent = extent("p", 910, [10, 10, 30, 20])
    assert conflict(left, parent) and conflict(parent, right) and not conflict(left, right)
    linked = extent("t", 911, [110, 60, 120, 70], group="g910")
    assert conflict(left, linked) == "unresolved_link"
    assert conflict(left, dict(linked, support=["l"])) == "shared_ink"
    assert not conflict(left, dict(linked, support=["r"]))
    print(f"{len(indexed)} extents, 16 indexed views, {len(losses)} losses, {len(results)} query views")
    print("Scores for the artificial window", {k: v["score"] for k, v in hits.items()})


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("The checks require Python assertions")
    output = Path(sys.argv[1])
    fixtures(output)
    verify(output)

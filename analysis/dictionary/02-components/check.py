"""One integrated check. Uses only synthetic images and development split metadata."""
import math

import numpy as np
from PIL import Image

from catalogue import HERE, compare, coverage, demo, rows, split
from measure import FIELDS, contrast, grid, original, connected


def geometry():
    region = dict(kind="box", x0=3, y0=7, x1=8, y1=10)
    pattern = Image.fromarray(np.asarray([[10, 11, 12, 13, 14],
                                         [20, 21, 22, 23, 24],
                                         [30, 31, 32, 33, 34]], dtype=np.uint8))
    for angle in (0, 90, 180, 270, 31, -17):
        turned = pattern.rotate(angle, resample=Image.Resampling.NEAREST, expand=True)
        region.update(width=turned.width, height=turned.height, ccw=angle)
        for u in range(turned.width):
            for v in range(turned.height):
                p = original(region, u+.5, v+.5)
                expected = 0 if p is None else pattern.getpixel((int(p[0])-3, int(p[1])-7))
                assert turned.getpixel((u, v)) == expected, (angle, u, v, p)
    ring = dict(kind="ring", width=104, height=20, cx=50, cy=55, radius=30,
                x0=10, y0=15, x1=91, y1=96, overlap=2, ccw=0)
    for u, v, expected in [(2, 10, (50, 25)), (27, 8, (82, 55)),
                           (52, 10, (50, 85)), (77, 12, (22, 55))]:
        assert math.dist(original(ring, u, v), expected) < 1e-8
    assert original(ring, 1.5, 10) is None and original(ring, 102.5, 10) is None
    ring["ccw"] = 180
    assert math.dist(original(ring, 77, 12), (82, 55)) < 1e-8


def whole_frame():
    image = Image.new("RGB", (81, 565), "white")
    for x in (29, 31, 33, 65):
        image.paste((50, 50, 50), (x, 487, x+1, 551))
    image.paste((255, 255, 255), (29, 512, 30, 513))
    counts = grid(image)
    d = contrast(image)
    assert counts.shape == (18, 3, len(FIELDS))
    assert counts[:, :, 1].sum() == np.count_nonzero(d >= 18)
    assert counts[16, 0, 6] == 1 and counts[16, 1, 5] == 32
    assert counts[:, :, 4].sum() == 5
    scan = dict(scan=0, width=81, height=565, source="artificial", yale_id="artificial")
    reviews = [dict(reader="A", box=[1, 508, 7, 515], state="blank"),
               dict(reader="B", box=[4, 506, 8, 519], state="inspected")]
    tiled = np.zeros((565, 81), dtype=np.int16)
    conflict = 0
    for row in coverage(scan, reviews, True):
        x, y, r, b = row["box"]
        tiled[y:b, x:r] += 1
        if row["state"] == "unresolved":
            conflict += (r-x) * (b-y)
    assert (tiled == 1).all() and conflict == 21
    m = np.asarray([[True, False], [False, True]])
    assert not connected(m, (0,0), (1,1), False) and connected(m, (0,0), (1,1), True)
    assert connected(m, (0,0), (1,0), True) is None


def pilot():
    demo()
    out = HERE / "demo"
    sites = rows(out / "sites.jsonl")
    notes = rows(out / "observations.jsonl")
    pairs = rows(out / "comparisons.jsonl")
    assert len(sites) == len(pairs) == 15 and len(notes) == 30
    assert all(p["readers"] == ["A", "B"] for p in pairs)
    assert pairs[1]["negative_ids"] == ["demo-01"]
    assert pairs[4]["contacts"] == ["unclear", "separated"] and "contacts" in pairs[4]["flags"]
    assert pairs[5]["states"] == ["unobservable"] * 2 and not pairs[14]["negative_ids"]
    assert all("unpaired" in p["flags"] and not p["negative_ids"]
               for p in compare(sites, notes[:15]))
    with Image.open(out / "canvas.png") as im:
        tiles = [np.asarray(im.crop(s["box"])) for s in sites]
    assert np.count_nonzero(tiles[0] != tiles[1]) == 9*3
    assert np.count_nonzero(tiles[2] != tiles[3]) == 3
    assert np.count_nonzero(tiles[2] != tiles[4]) == 3
    for i in [10, 12]:
        assert np.array_equal(tiles[i], tiles[i+1])
    measures = rows(out / "measurements.jsonl")
    assert measures[0]["paper"]["6"]["cuts"]["y17"] == []
    assert measures[1]["local"]["6"]["cuts"]["y17"] == []
    assert measures[1]["paper"]["6"]["cuts"]["y17"] == [[28, 37]]
    for i, sequence in enumerate([[False]*3, [True]*3, [True, False, False]], 2):
        for level, state in zip(["6", "18", "36"], sequence):
            assert measures[i]["paper"][level]["connected4_8"] == [state, state]
    assert measures[4]["local"]["6"]["connected4_8"] == [False, False]
    for i, count in [(6, 2), (7, 3)]:
        assert all(len(r) == count for r in measures[i]["paper"]["36"]["cuts"].values())
    for i, x in [(8, 31), (9, 19)]:
        assert measures[i]["paper"]["36"]["cuts"]["y44"][0][0] == x
    for i in (10, 11):
        assert measures[i]["paper"]["36"]["intervals"] == [4, 4, 4]
    assert measures[12]["paper"] == measures[13]["paper"]
    assert measures[14]["paper"]["36"]["cuts"]["y17"] == [[32, 64]]
    assert rows(out / "areas.jsonl")[0]["area_px"]["inspected"] == 15*64*56
    print("Paired notes with differing fields or uncertainty:",
          [(p["site_id"], p["flags"]) for p in pairs if p["flags"]])


if __name__ == "__main__":
    assert len(split("development")) == 181
    geometry()
    whole_frame()
    pilot()
    print("PASS: coordinates, strip and grid edges, coverage, 15 artificial windows and paired records")

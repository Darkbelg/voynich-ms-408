"""Rebuild the H 277 plant index and scan audit using only local sources."""
import csv
from hashlib import sha256
import json
from pathlib import Path

from PIL import Image

OUT = Path("analysis/herbal-index/inputs/h277")
BASE = Path("analysis/north-italy/origins")
FIELDS = "id book title date location status label common taxon image box original url register note"

# Coordinates in the JPEGs. Use Calames's spelling, including the case of the
# nouns in the rubrics. The English glosses name the entries, not species.
PLANTS = {
    9: [
        ("lower left", (109, 1014, 385, 1496), "De betonica", "betony",
         "Pointed, toothed leaves in pairs below the red rubric. Compare the opening of the right column."),
    ],
    29: [
        ("upper left", (105, 46, 365, 458), "De centaurea maiori", "greater centaury",
         "Four pairs of leaves on a bowed stem. The rubric is at the foot of 11v, right (770,1200,1038,1247). The name recurs in the first two lines below the plant."),
        ("upper right", (577, 48, 735, 154), "De centaurea minori", "lesser centaury",
         "Very faint. Several fine branches rise from a fan of narrow leaves. Only the top is distinct. See the rubric at lower left (142,1200,456,1249) and the opening of the right column."),
    ],
}

AUDIT = {
    9: "Sprig below the rubric in the left column.",
    11: "Round yellow spots at right also show on the other side. No plant outline.",
    12: "Small spots in and near the space below the plantain heading. No plant outline.",
    13: "Crossing fine lines in the reserved space. No distinct leaves.",
    28: "Yellow patches below the lapacio heading (805,447,966,606) lack clear outlines or a stem. The final rubric introduces the next page.",
    29: "Two drawings above separate entries. The upper right is very faint.",
    189: "Brush in the margin, identified by Calames, Description physique, f. 92.",
    246: "Faint lines below columns. No clear plant outline.",
    **{n: "Figures showing birth positions." for n in (329, 330, 331)},
}


def read_register(name):
    with (BASE / name).open(encoding="utf-8", newline="") as src:
        return {r["local_path"]: (i, r) for i, r in enumerate(csv.DictReader(src, delimiter="\t"), 2)}


def verify(entry):
    path = BASE / entry["local_path"]
    assert not entry["missing_reason"] and sha256(path.read_bytes()).hexdigest() == entry["sha256"], path
    return path


def save(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as dest:
        writer = csv.DictWriter(dest, fieldnames=columns.split(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    source = read_register("sources.tsv")
    manifest = json.loads(verify(source["originals/manifest.json"][1]).read_text(encoding="utf-8"))
    calames = verify(source["originals/calames.html"][1]).read_text(encoding="utf-8").splitlines()[87]
    images = read_register("images.tsv")
    assert len(images) == len(manifest["items"]) == 334
    plants, audit = [], []
    for n, canvas in enumerate(manifest["items"], 1):
        line, record = images[f"originals/h277/{n:03}.jpg"]
        path = verify(record)
        with Image.open(path) as im:
            w, h = im.size
            im.verify()
        assert (w, h) == (int(record["width"]), int(record["height"]))
        assert record["original_url"] == canvas["items"][0]["items"][0]["body"]["id"]
        folio = canvas["label"]
        reference = f"{BASE}/images.tsv#L{line}"
        ids = []
        for j, (position, box, label, gloss, note) in enumerate(PLANTS.get(n, []), 1):
            x0, y0, x1, y1 = box
            assert 0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h and label in calames
            ids.append(f"h277-{n:03}-{j:02}")
            plants.append(dict(id=ids[-1], book="h277", title="Montpellier, BU Historique de Médecine H 277",
                               date="15th century", location=f"f. {folio}, {position} (scan {n:03})",
                               status="named", label=label, common=gloss, taxon="", image=str(path),
                               box=",".join(map(str, box)), original=str(path), url=record["original_url"],
                               register=reference, note=f"Calames D01041393, Description physique. {note}"))
        audit.append(dict(scan=f"{n:03}", folio=folio, register=reference, count=len(ids), ids="|".join(ids),
                          observation=AUDIT.get(n, "No plant drawing seen on sheet.")))
    assert len(plants) == len({row["id"] for row in plants}) == 3
    save(OUT.with_suffix(".tsv"), FIELDS, plants)
    save(OUT / "coverage.tsv", "scan folio register count ids observation", audit)
    print(f"H 277: {len(audit)} scans verified, {len(plants)} pictures on {len(PLANTS)} scans.")


if __name__ == "__main__":
    main()

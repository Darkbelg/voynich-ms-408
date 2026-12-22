"""Reconcile Purdue's saved HTML cards, image manifests and local reproductions."""
import csv
import hashlib
import html
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote, urljoin
from PIL import Image

HERE = Path("analysis/herbal-index/inputs/purdue")
VIENNA = Path("analysis/medieval-plant-calibration/monkshood")
MORGAN = Path("analysis/medieval-plant-calibration-independent")
BOOKS = {
    "jac": (VIENNA, "Vienna ÖNB Med. gr. 1 · Juliana Anicia Codex", "512", 404, 383),
    "nap": (VIENNA, "Naples BNN Suppl. gr. 28 · Codex Neapolitanus", "late 6th or early 7th century", 410, 405),
    "m652": (MORGAN, "Morgan Library & Museum · M.652", "927–985", 453, 453),
}
FIELDS = "id book title date location status label common taxon image box original url register note"
META = ["Current Binomial", "Source Binomial", "Family", "Common Name",
        "Greek Name", "Folio", "Page Position", "Comment"]
EXTRA_TAXA = {"jac-0073": "Humulus lupulus", "jac-0300": "Mandragora officinalis"}
NOTES = {
    "jac-0073": "Purdue’s comment cites Humulus lupulus for the illustration.",
    "jac-0300": "Janick et al. (2013), p. 1, call the sketch Mandragora officinalis.",
    "m652-0040": "Two branching stems with overlapping roots. The identity of each plant remains open.",
    "nap-0232": "A pair under one caption with overlapping leaves and roots. Janick et al. (2013), p. 2, count this as one double image.",
}
for number, page, names in [(275, 122, "Euphorbia pepius and Marrubium vulgare"),
                            (379, 161, "Sium latifolium and Apium graveoluns")]:
    for i in [number, number + 1]:
        NOTES[f"nap-{i:04d}"] = (f"Janick et al. (2013), p. 3, list {names} "
                                 f"for {page} without specifying sides.")


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields.split(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            assert all("\n" not in str(x) and "\t" not in str(x) and "\r" not in str(x)
                       for x in row.values())
            writer.writerow(row)


def clean(s):
    return " ".join(html.unescape(re.sub("<.*?>", "", s)).split())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def alternatives(*values):
    return "|".join(dict.fromkeys(x.strip() for x in values if x.strip(" ?,") != ""))


def taxa(current, source, key):
    return alternatives(*re.split(r", (?!nom\.)", current),
                        *re.split(r",\s*| or (?=Echinophora)", source),
                        EXTRA_TAXA.get(key, ""))


def names(common):
    if re.search(r", (Greater|fruit of|possibly|doesn)", common):
        return common
    return alternatives(*re.split(r",\s*| or (?!Silphium)", common))


def main():
    manifest = VIENNA / "purdue.csv"
    register = {r["item"]: (n, r) for n, r in enumerate(read(manifest), 2)}
    catalogs = {Path(r["file"]).stem: (n, r) for n, r in enumerate(read(VIENNA / "sources.csv"), 2)}
    mcat = read(MORGAN / "catalogue.csv")
    inventory, audit = [], []
    sets = defaultdict(list)
    for book, (folder, title, date, entries, images) in BOOKS.items():
        cat = folder / "originals" / (book + ".html")
        regline, reg = catalogs[book]
        assert digest(cat) == reg["sha256"]
        raw = cat.read_text(encoding="utf-8")
        cards = list(re.finditer(r"<article\b.*?</article>", raw, re.S))
        assert len(cards) == raw.count("<article") == entries
        found = set()
        for index, match in enumerate(cards):
            key = f"{book}-{index:04d}"
            line = raw.count("\n", 0, match.start()) + 1
            card = match.group()
            number = re.search(r">Set (\d+)<", card)[1]
            if number != "999":
                sets[number].append(key)
            assert [clean(x) for x in re.findall(r"<dt .*?>(.*?)</dt>", card, re.S)] == META
            vals = [clean(x) for x in re.findall(r"<dd .*?>(.*?)</dd>", card, re.S)]
            current, source, family, common, greek, folio, pos, comment = vals
            imgs = re.findall(r'<img src="([^"]+)"', card)
            assert len(imgs) == int("No image available" not in card)
            if book == "m652":
                assert list(mcat[index].values()) == [number, Path(imgs[0]).name, *vals]
            image = ""
            width = height = sha = src = ""
            url = reg["url"]
            link = f"{VIENNA}/sources.csv#L{regline}"
            ref = f"{cat}#L{line}"
            if key != "nap-0000":  # index only, absent from the image manifest
                rn, rec = register.pop(key)
                assert rec["location"] == folio + pos
                assert bool(rec["url"]) == bool(imgs)
            if imgs:
                src, = imgs
                assert f'href="{src}"' in card
                assert current.startswith(clean(re.search(r'<img.*?alt="(.*?)"', card, re.S)[1]))
                url = urljoin(reg["url"], unquote(src).rstrip())
                assert url == rec["url"] and rec["status"] == "ok"
                path = folder / "originals" / Path(url).name
                assert path.resolve() == (VIENNA / rec["file"]).resolve()
                sha = digest(path)
                assert sha == rec["sha256"] == rec["reference_sha256"]
                with Image.open(path) as im:
                    im.load()
                    width, height = im.size
                image = str(path)
                found.add(path)
                link = f"{manifest}#L{rn}"
            else:
                assert number == "999"
            place = ("f. " + folio if book != "nap" else folio) if folio else "Index only"
            if pos and pos not in ("multiple images???", "Not Chervil"):
                place += " " + pos
            place += f" · set {number}"
            detail = ["Purdue Herbal Images."]
            if family.strip("?"):
                detail.append(f"Family {family}.")
            if source.strip("?") and source != current:
                detail.append(f"Source binomial “{source}”.")
            if pos in ("multiple images???", "Not Chervil"):
                detail.append(f"Page position field reads “{pos}”.")
            if comment:
                detail.append(f"Purdue comment “{comment}”.")
            if key in NOTES:
                detail.append(NOTES[key])
            status = "missing" if not image else "group" if key in {"nap-0232", "m652-0040"} else "named"
            inventory.append(dict(id=key, book=book, title=title, location=place, status=status,
                                  date="13th century" if key == "jac-0300" else date,
                                  label=greek.strip() if greek.strip("?") else "",
                                  common=names(common), taxon=taxa(current, source, key), image=image,
                                  box="", original=image or str(cat), url=url, register=link,
                                  note=" ".join(detail)))
            audit.append(dict(id=key, catalogue=ref, set=number, folio=folio, position=pos,
                              current=current, source=source, family=family, common=common,
                              greek=greek, comment=comment, html_src=src, width=width, height=height,
                              sha256=sha, status=status))
        assert len(found) == images
        assert found == set((folder / "originals").glob(book + "_*.jpg"))
        print(book, Counter(row["status"] for row in inventory if row["book"] == book))
    assert not register and len({r["id"] for r in inventory}) == len(inventory) == 1267
    for row in audit:
        row["other_cards_in_set"] = "|".join(k for k in sets[row["set"]] if k != row["id"])
    assert len({r["sha256"] for r in audit if r["sha256"]}) == 1241
    assert all(r["label"] or r["common"] or r["taxon"] for r in inventory)
    write(HERE.parent / "purdue.tsv", FIELDS, inventory)
    write(HERE / "coverage.tsv", " ".join(audit[0]), audit)


if __name__ == "__main__":
    main()

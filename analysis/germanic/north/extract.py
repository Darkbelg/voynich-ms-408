"""Rebuild six North Germanic comparison texts from archived plain text and TEI."""
import csv
from hashlib import sha256
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
SW = "swedish-fornsvenska-txt.zip"
DK = "middelaldertekster.zip"
REV = "73083f0341a2f38b3058ead8eda18c5e8b55e02d"
ZEN = "https://zenodo.org/"
DSL = "Det Danske Sprog- og Litteraturselskab"
HIST = "Eva Pettersson, Uppsala University (HistCorp)"
ARCHIVES = {
    SW: (HIST, "10.5281/zenodo.10017247", ZEN + "records/10017247/files/" + SW + "?download=1", "56d7e84b003905928e3c56e90bdffe06c46f312fc9278095c7cee83dc0fad3f2"),
    "swedish-record.json": (HIST, "10.5281/zenodo.10017247", ZEN + "api/records/10017247", "5605caf132ff01d1eb024ec486266c79d2e6df2e00fcfa2f203aa16811dbbd8f"),
    DK: (DSL, REV, "https://codeload.github.com/dsldk/middelaldertekster/zip/" + REV, "c857570edffdf7d9f762c250c6fba80a1e1f1d8665d7085cf5092c13fdb08213"),
}
TEXTS = [
    (SW, "swe_med2", "14xx-medical2", "Läkebok 2", "medical", "late 15th c."),
    (SW, "swe_med3", "14xx-medical3", "Läkebok 3 (Codex Huss)", "medical", "early 15th c."),
    (SW, "swe_svm", "144x-SVM", "Sju vise mästare (Holm A 49)", "narrative", "1440s"),
    (DK, "dan_k48", "harpestreng-k48", "Harpestrengs skrifter (K 48)", "herbal", "c.1300"),
    (DK, "dan_d600", "laegebog-fra-top-til-taa", "Lægebog fra top til tå (D 600)", "medical", "1450–1500"),
    (DK, "dan_lov", "jyske-lov", "Jyske Lov (NKS 295 8vo)", "law", "c.1325"),
]


def swedish(text, name):
    for line, raw in enumerate(text.splitlines(), 1):
        s = raw.strip()
        if name == "swe_med2" and s == "Hästläkedom.":
            break
        if not s or s.startswith("#"):
            continue
        if name == "swe_med2":
            s = re.sub(r"^\d+\b\s*", "", s)
            s = s.replace(" 105 Sywdher", " Sywdher").replace(" 118 For qwerka", " For qwerka")
        if name == "swe_med3":
            s = re.sub(r"^\.?[ivxlcwj]+(?:\.(?=\s|$)|(?=\s*¶|$))", "", s, flags=re.I)
        yield line, s


def render(node, expand):
    if node.tag == "app":
        return render(node.find("lem"), expand).strip()
    if node.tag == "note":
        return ""
    if node.tag == "ex" and not expand:
        return re.sub(r"\S+", "", "".join(node.itertext()))
    assert node.tag in {"p", "lem", "hi", "ex", "lb", "pb", "q"}, node.tag
    return (node.text or "") + "".join(render(child, expand) + (child.tail or "") for child in node)


def danish(text, expand):
    root = ET.fromstring(text)
    for node in root.iter():
        node.tag = node.tag.split("}")[-1]
    for i, para in enumerate(root.find(".//body").iter("p"), 1):
        if para.find(".//list") is None and para.find(".//table") is None:
            yield i, re.sub(r"[.,:;/¶]+", " ", render(para, expand))


def table(file, header, rows):
    with (ROOT / file).open("w", encoding="utf-8", newline="") as out:
        w = csv.writer(out, delimiter="\t", lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def main():
    (ROOT / "data").mkdir(exist_ok=True)
    works, ledger, index = [], [], []
    for path, (institution, rev, url, checksum) in ARCHIVES.items():
        local = "originals/" + path
        assert sha256((ROOT / local).read_bytes()).hexdigest() == checksum
        ledger.append((local, "", "", "", institution, rev, url, "2026-12-23", checksum))
    for archive, name, stem, title, genre, date in TEXTS:
        member = ("swedish/fornsvenska/txt/" + stem + ".txt" if archive == SW
                  else f"middelaldertekster-{REV}/data/{stem}.xml")
        local = "originals/" + archive
        with ZipFile(ROOT / local) as z:
            raw = z.read(member)
        institution, rev, url, _ = ARCHIVES[archive]
        ledger.append((local, member, title, date, institution, rev, url, "2026-12-23", sha256(raw).hexdigest()))
        text = raw.decode("utf-8")
        language = "Old Swedish" if archive == SW else "Old Danish"
        for layer in (["HistCorp"] if archive == SW else ["expanded", "without_ex"]):
            uid = name + "_" + layer
            source = "data/" + uid + ".txt"
            rows = swedish(text, name) if archive == SW else danish(text, layer == "expanded")
            output = []
            for location, s in rows:
                tokens = [x.strip(".,:;¶") for x in s.split() if any(c.isalnum() for c in x)]
                if tokens:
                    output.append(" ".join(tokens))
                    index.append((uid, len(output), location, len(tokens)))
            content = "\n".join(output) + "\n"
            (ROOT / source).write_text(content, encoding="utf-8")
            works.append((uid, language, title, genre, layer, source))
            print(uid, len(output), len(content.split()), content[:85])
    table("works.tsv", "id language work genre layer source", works)
    table("sources.tsv", "archive member work period institution version url retrieved sha256", ledger)
    table("locations.tsv", "id output_line source_line_or_p tokens", index)


if __name__ == "__main__":
    main()

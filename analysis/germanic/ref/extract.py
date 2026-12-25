"""Reproduce the four aligned readings from the original CorA XML."""
from pathlib import Path
import csv
import hashlib
import re
import tarfile
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent
ARCHIVE = BASE / "originals/ReF-v1.0.2.tar.gz"
SHA = "288a478d02de5796d14faa0b669879dc6bf67c47e2d7ee261815e15120b99f0e"
WORKS = {
    "F001": "natural history", "F007": "arithmetic", "F073": "medical",
    "F088": "natural history", "F091": "religious", "F096": "drama",
    "F116": "medical", "F120": "medical", "F137": "magic", "F205": "herbal",
    "F219": "astrology", "F292": "medical",
}
LAYERS = ("diplomatic", "editorial", "marked", "expanded")
META = ("corpus","language-area","medium","text","text-author","date",
        "library","library-shelfmark","extent")
PUNCT = re.compile(r"[./·,:;!?()\-\uf1e1]+")


def in_range(value, ids, index):
    start, _, end = value.partition("..")
    return ids[index[start]:index[end or start] + 1]


def parse(raw):
    root = ET.fromstring(raw)
    meta = dict(re.findall(r"^([\w-]+): *(.*)$", root.findtext("header"), re.M))
    tokens = root.findall("token")
    ids = [t.get("id") for t in tokens]
    ix = {v: i for i,v in enumerate(ids)}
    omit = set()
    for tag in root.findall("shifttags/*"):
        if tag.tag in ("lat", "title"):
            omit.update(in_range(tag.get("range"),ids,ix))
    dids = [d.get("id") for t in tokens for d in t.findall("tok_dipl")]
    dx = {v: i for i,v in enumerate(dids)}
    layout = root.findall("layoutinfo/line")
    line = {v: i for i,l in enumerate(layout)
            for v in in_range(l.get("range"),dids,dx)}
    assert len(line) == len(dids)
    rows = {k:[[] for l in layout] for k in LAYERS}
    changed, diffs, split = 0, [], 0
    for t in tokens:
        if t.get("id") in omit:
            continue
        ds = t.findall("tok_dipl")
        n = line[ds[0].get("id")]
        words = []
        last = None
        for d in ds:
            u, loc = d.get("utf"), line[d.get("id")]
            if words and loc != last:
                words[-1] = re.sub(r"[=\-⸗¬]$", "", words[-1]) + u
            else:
                words.append(u)
            last = loc
        annotated = t.findall("tok_anno")
        # Strip only punctuation separated by ReF from a word, retaining
        # numeral dots, lacunae and punctuation internal to an annotation.
        original = "".join(words)
        if original == "".join(a.get("utf") for a in annotated):
            keep = [not PUNCT.fullmatch(a.get("utf")) for a in annotated
                    for _ in a.get("utf")]
            kept = iter(keep)
            words = ["".join(c for c in w if next(kept)) for w in words]
        words = [w for w in words if w and not PUNCT.fullmatch(w)]
        anno = [a for a in annotated if a.get("utf") and not PUNCT.fullmatch(a.get("utf"))]
        utf = [a.get("utf") for a in anno]
        ascii_ = [a.get("ascii") or a.get("utf") for a in anno]
        marked = [v if "̄" in u or "ˢ" in u else u for u,v in zip(utf,ascii_)]
        if "".join(words) != "".join(utf):
            diffs.append((root.get('id'), t.get('id'), n+1, " ".join(words), " ".join(utf)))
            utf = ascii_ = marked = words
        elif words != utf:
            split += 1
        changed += sum(u != v for u,v in zip(utf,marked))
        for key, seq in zip(LAYERS, (words, utf, marked, ascii_)):
            assert all(len(w.split()) == 1 for w in seq)
            rows[key][n].extend(seq)
    return meta, rows, [len(layout),len(tokens),len(omit),split,len(diffs),changed], diffs


def table(name, header, rows):
    with (BASE / name).open("w", encoding="utf-8") as f:
        out = csv.writer(f, delimiter="\t", lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)


def main():
    assert hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() == SHA
    (BASE / "data").mkdir(exist_ok=True)
    stats, works, diffs = [], [], []
    with tarfile.open(ARCHIVE, "r|gz") as archive:
        for member in archive:
            sig = Path(member.name).stem
            if sig not in WORKS or not re.fullmatch(
                    r"\./ReF-v1\.0\.2/ref-(?:mlu|rub)/F\d{3}\.xml",member.name):
                continue
            meta, rows, counts, residual = parse(archive.extractfile(member).read())
            for d,e,m,a in zip(*(rows[k] for k in LAYERS)):
                assert "".join(d) == "".join(e)
                assert len(e) == len(m) == len(a)
            diffs.extend(residual)
            for key, lines in rows.items():
                stem = f"ref_{sig}_{key}"
                path = f"data/{stem}.txt"
                text = "".join(" ".join(row) + "\n" for row in lines)
                (BASE / path).write_text(text, encoding="utf-8")
                counts.append(len(text.split()))
                works.append([stem,"Early New High German, " + meta["language-area"],
                              sig + " " + meta["text"],WORKS[sig],key,path])
            stats.append([sig,member.name,*counts,*(meta.get(k, "") for k in META)])
            print(sig,counts,flush=True)
            if len(stats) == len(WORKS):
                break
    assert sorted(row[0] for row in stats) == sorted(WORKS)
    table("works.tsv",["id","language","work","genre","layer","source"],sorted(works))
    table("witnesses.tsv",["sig","archive_member","lines","tokens","omitted","redivided",
                           "other_differences","marked_changes",*LAYERS,*META],sorted(stats))
    table("residual.tsv",["sig","token","line","diplomatic","editorial"],sorted(diffs))


if __name__ == "__main__":
    main()

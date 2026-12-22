"""Rebuild the Marciana inventory and per-image audit from the local ICCU register."""
import csv
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = Path("analysis/north-italy/herbals")
REGISTER = BASE / "sources.tsv"
FIELDS = "id book title date location status label common taxon image box original url register note".split()

# Decisions from contact sheets, in scan order. Index by first scan of each leaf.
ON_VERSO = set([47,49,51,63,65,121,123,143,147,149,161,165,187,207,219,223,231,245,337,339,341,349,351,367,555,621,631,643,647,655,699,747,843])
NO_PLATE = set([171,291,353,491,535,541,627,791,801,803,831,913,919,921,927,929,931,941,945,947,949,959,961,963,965])
PAIRS = {i + (i in ON_VERSO): i + (i not in ON_VERSO)
         for i in range(45, 976, 2) if i not in NO_PLATE}
# The added leaf has a drawing on both sides, with the text on separate leaves.
PAIRS[629] = 0
PAIRS[630] = 627
# The adjacent text sometimes belongs to an earlier or abandoned entry.
PAIRS.update({289: 292, 533: 536, 539: 542, 789: 792, 939: 942})

# At page scale some of the plants occupy only a third of the frame.
# Preserve the original orientation and allow space for roots and pale outlines.
BOXES = {
    45: (230, 90, 1120, 1740), 52: (320, 190, 910, 1780),
    66: (250, 350, 1240, 1290), 85: (30, 305, 1250, 1560),
    101: (205, 395, 1000, 1650), 103: (270, 180, 1080, 1770),
    105: (320, 165, 1040, 1770), 107: (200, 125, 1190, 1440),
    113: (150, 305, 985, 1420), 117: (50, 210, 1220, 1440),
    179: (140, 280, 1160, 1520), 303: (200, 375, 1200, 1710),
    305: (310, 285, 990, 1740), 307: (120, 375, 1200, 1610),
    309: (160, 315, 1080, 1760), 340: (330, 260, 1100, 1410),
    342: (285, 115, 1130, 1470), 347: (200, 570, 890, 1650),
    352: (120, 420, 1250, 1650), 365: (70, 525, 1310, 1640),
    371: (65, 665, 1290, 1710), 479: (155, 475, 1160, 1660),
    533: (130, 365, 1230, 1760), 545: (150, 330, 1280, 1510),
    569: (150, 490, 1170, 1450), 571: (60, 390, 1250, 1510),
    573: (325, 460, 1100, 1230), 575: (165, 75, 1100, 1430),
    629: (170, 415, 1200, 1510), 673: (90, 615, 1175, 1760),
    675: (110, 340, 1190, 1480), 715: (55, 330, 1230, 1660),
    733: (65, 150, 1280, 1550), 741: (160, 435, 1110, 1260),
    755: (145, 245, 1200, 1680), 771: (130, 385, 1110, 1570),
    779: (195, 370, 1110, 1400), 809: (70, 395, 1270, 1760),
    817: (160, 425, 1110, 1750), 835: (260, 300, 1130, 1380),
    917: (65, 420, 1240, 1260), 925: (120, 115, 1070, 1630),
    935: (115, 550, 1200, 1380), 939: (410, 865, 1265, 1675),
    975: (90, 325, 1185, 1580),
}
assert BOXES.keys() <= PAIRS.keys()

DETAILS = {
    127: "A taxon is struck through in the later index.",
    145: "Two flowering plants under one heading.",
    209: "Epithet amended in the later index.",
    273: "The later index adds male, apparently questioning the identification.",
    289: "Scan 290 reads de sanguine draconis, listed as lacking a picture at index 122. The pairing is tentative.",
    303: "Two pieces of material under one heading.",
    305: "Piece of material, no whole plant.",
    439: "The later index qualifies this identification as false.",
    451: "The index also notes Boletus laricis.",
    523: "Also the Latin name in the list below.",
    525: "Also cici and Catapucia maior in the name list below.",
    533: "Tentative match to the inserted text. Scan 534 lists other names including far.",
    539: "Name from the Latin list on scan 542. Scan 540 has a cancelled list.",
    629: "Inverted drawing on inserted leaf. Pairing to a heading unresolved.",
    630: "Picture on the verso of the inserted leaf. Pairing tentative.",
    769: "See the red heading below the cancelled list, around y=700.",
    789: "The earlier list on scan 790 also includes Bruscus.",
    813: "Row of flowering stems in one composition.",
    817: "Three mushroom views in one plate.",
    917: "Two small plants on the same plate.",
    909: "Also the Latin name in the list below.",
    951: "Red heading partly effaced. Saponaria in the name list below.",
    935: "Marine sponge included as a historical simple.",
    939: "Tentative match to the nut on the inserted page. Scan 940 lists Iris agrestis.",
    925: "Faint uncoloured drawing, branching stem with narrow leaves.",
}
ELENCHUS = (HERE / 'elenchus.txt').read_text(encoding="utf-8").splitlines()
assert len(ELENCHUS) == 216
RUBRICS = {}
for line in ((HERE / 'early.txt').read_text(encoding='utf-8') +
             (HERE / 'rubrics.txt').read_text(encoding='utf-8')).splitlines():
    scan, name = line.split(' ', 1)
    assert int(scan) in PAIRS and int(scan) not in RUBRICS
    RUBRICS[int(scan)] = name

def export(path, columns, rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=columns, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def main():
    rows, audit, sources = [], [], {}
    with REGISTER.open(encoding='utf-8') as f:
        for line, item in enumerate(csv.DictReader(f, delimiter='\t'), 2):
            if item['path'].startswith('originals/marciana/') and not item['error']:
                sources[int(Path(item['path']).stem)] = (line, item)
    assert set(sources) == set(range(1,992))
    for scan, (line, item) in sorted(sources.items()):
        path = BASE / item['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256']
        folio = item['version_or_scope'].split('XML, ')[-1].replace('Carta: ', '')
        reg = f"{REGISTER}#L{line}"
        ident = ""
        if scan in PAIRS:
            ident = f"marciana-{scan:04}"
            other = PAIRS[scan]
            label = taxon = ""
            note = []
            if scan <= 475:
                idx = (scan-43)//2 if scan != 289 else 124
                later, _, taxon = ELENCHUS[idx-1].partition('=')
                side = 979 if idx <= 107 else 980
                no = idx if idx <= 35 else idx - 1
                entry = str(no) + {35:'a',36:'b'}.get(idx,'')
                label = RUBRICS[scan] + "|" + later
                note.append(f"First name from scan {other}, upper left. Second name and any taxon from the 19th-century Elenchus, scan {side}, entry {entry}.")
            elif scan in RUBRICS:
                label = RUBRICS[scan]
                where = "left column" if scan == 769 else "upper left"
                note.append(f"Working reading from scan {other}, {where}.")
            elif other:
                note.append(f"See scan {other} for the associated text.")
            if scan in DETAILS:
                note.append(DETAILS[scan])
            status = 'named' if label else 'unnamed'
            rows.append(dict(id=ident, book="marciana", title="Venice, Biblioteca Nazionale Marciana, Lat. VI, 59 (=2548)",
                date="1445–1448", location=f"f. {folio} · scan {scan:04}", status=status, label=label, common='',
                taxon=taxon, image=str(path), box=','.join(map(str, BOXES.get(scan, ()))), original=str(path), url=item['url'], register=reg, note=' '.join(note)))
            outcome = 'illustration'
        elif scan < 45 or scan > 976:
            outcome = 'front or back matter, no botanical plate'
        elif scan in NO_PLATE or scan-1 in NO_PLATE:
            outcome = 'no distinct plant picture seen'
        else:
            outcome = "text side, no separate plant picture seen"
        audit.append(dict(scan=scan, location=folio, result=outcome, id=ident, text_scan=PAIRS.get(scan) or '',
                          image=str(path), register=reg))
    assert len(rows) == len(PAIRS)
    export(HERE.parent/'marciana.tsv', FIELDS, rows)
    export(HERE/'coverage.tsv', list(audit[0]), audit)
    print(len(audit),len(rows),sum(bool(r['label']) for r in rows),sum(bool(r['taxon']) for r in rows))

if __name__ == '__main__':
    main()

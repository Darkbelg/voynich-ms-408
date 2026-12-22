"""Generate figure positions and the list entries independently from Poppler."""
import re
import csv
import subprocess
import tempfile
from pathlib import Path
import xml.etree.ElementTree as ET

BASE = Path("analysis/north-italy/herbals")
PDF = BASE / "originals/wagner-study.pdf"
HERE = Path("analysis/herbal-index/inputs/wagner")
TEXT = (BASE / "derived/wagner.txt").read_text().split("\f")


def rects():
    with tempfile.TemporaryDirectory() as temp:
        dest = Path(temp, "cards.xml")
        subprocess.run(["pdftohtml", "-f", "32", "-l", "178", "-zoom", "1.7", "-xml",
                        "-q", PDF, dest], check=True)
        return parse(dest)


def parse(dest):
    positions = {}
    for page in ET.parse(dest).findall("page"):
        number = int(page.get("number"))
        boxes = []
        for image in page.findall("image"):
            l,t,w,h = [int(image.get(k)) for k in ("left","top","width","height")]
            if boxes and abs(boxes[-1][0]-l)<2 and abs(boxes[-1][3]-t)<3:
                boxes[-1][3]=t+h
            else:
                boxes.append([l,t,l+w,t+h])
        for box in boxes:
            ids = []
            for entry in page.findall("text"):
                title = "".join(entry.itertext())
                m = re.match(r"Abb\.\s*(\d\.\d+)", title)
                if (m and abs(int(entry.get("left"))-box[0])<50 and
                        5 < int(entry.get("top"))-box[3] < 250):
                    ids.append(m[1])
            assert len(ids)==1 and ids[0] not in positions, (number, box, ids)
            positions[ids[0]] = (number, ",".join(map(str,box)))
    return positions


def entries(positions):
    for index in (216,217,218):
        for part in re.split("^Abb\\. ",TEXT[index-1],flags=re.M)[1:]:
            first = part.splitlines()[0]
            fig = first.split()[0]
            n,box = positions[fig]
            if fig=="2.1":
                yield fig,n,box,index,"diagram","",""
                continue
            row = first.split(None,1)[1].strip()
            if fig=="3.44":row+=" emeros kephaios' 73"
            source,place,name,page = re.match(
                r"(.+?)\s{2,}((?:fol\.|p\.|Kap\.)\s*\d+[rv°]*|1\d{3})?\s*(.+?)\s+(\d+)$",row).groups()
            if "'" in name:
                name=name[name.find("'")+1:] if not fig=="3.49" else name
            assert int(page)+10==n,(fig,n,page)
            yield fig,n,box,index,source.strip(),place or "",name.strip("'").replace("', '","|")


def save(positions):
    rows=list(entries(positions))
    assert len(rows)==len(positions)==157
    with (HERE/"figures.tsv").open("w") as stream:
        writer=csv.writer(stream,delimiter="\t",lineterminator="\n")
        writer.writerow("figure pdf_page box list_page source place label".split())
        writer.writerows(rows)


if __name__=="__main__":
    save(rects())

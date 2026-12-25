"""List CorA witnesses with their ReF place and writing language."""
from pathlib import Path
import sys
import re
import tarfile
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0,str(BASE.parents[1] / "ref"))
import extract as ref

KEYS = ("language-area","medium","time","date","text","place","text-place",
        "assignment_quality","text-author","genre","text-type","extent","language-region","language-type","corpus-sigle")
if __name__ == "__main__":
    ref.BASE = BASE
    rows = []
    with tarfile.open(ref.ARCHIVE,'r|gz') as archive:
        for member in archive:
            if not re.fullmatch(r"\./ReF-v1\.0\.2/ref-(?:mlu|rub)/.*\.xml",member.name):
                continue
            with archive.extractfile(member) as f:
                h = next(e.text for _,e in ET.iterparse(f) if e.tag == 'header')
            m = dict(re.findall(r"^([\w-]+): *(.*)$", h, re.M))
            rows.append([Path(member.name).stem,*[m.get(k,'') for k in KEYS],member.name])
    ref.table("census.tsv",['sig',*KEYS,'archive_member'],sorted(rows))

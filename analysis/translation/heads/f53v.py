"""Verify the offline sources and rebuild the three f53v reference images."""
from pathlib import Path
import csv
import hashlib

from PIL import Image


def main():
    directory = Path(__file__).resolve().parent
    with (directory / "f53v-sources.tsv").open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    for row in rows:
        path = directory / row["local_path"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"Different source file at {path}")
    with Image.open(directory / rows[0]["local_path"]) as scan:
        scan.crop((2020, 610, 2670, 1120)).save(directory / "f53v-heads.png")
        scan.crop((1480, 1490, 2840, 2410)).save(directory / "f53v-junction.png")
        scan.thumbnail((1470, 1900))
        scan.save(directory / "f53v.jpg", quality=95)


if __name__ == "__main__":
    main()

"""Rebuild local comparison crops from the verified Yale TIFFs."""
import csv
import hashlib
from pathlib import Path

from PIL import Image


def main():
    folder = Path(__file__).resolve().parent
    with (folder / "sources.tsv").open() as sources:
        for record in csv.DictReader(sources, delimiter="\t"):
            source = folder / record["local_path"]
            with source.open("rb") as photo:
                if hashlib.file_digest(photo, "sha256").hexdigest() != record["sha256"]:
                    raise ValueError(f"Different source {source}")
            with Image.open(source) as image:
                cropped = image.crop(tuple(map(int, record["box"].split(","))))
            cropped.thumbnail((1400, 1450))
            target = folder / record["crop"]
            cropped.save(target, quality=95, subsampling=0)
            if hashlib.sha256(target.read_bytes()).hexdigest() != record["crop_sha256"]:
                print(f"JPEG encoding differs for {target.name}")


if __name__ == "__main__":
    main()

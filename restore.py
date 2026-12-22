"""Recreate optional local data for the MS 408 viewers from the public checkout."""
import argparse
import csv
import gzip
import hashlib
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
FAMILIES = ROOT / "analysis/dictionary/04-families"


def verify(path, expected):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    if digest.hexdigest() != expected:
        raise ValueError(f"Checksum mismatch for {path}")


def install(stream, path, expected):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as temp:
        draft = Path(temp) / path.name
        with draft.open("wb") as target:
            shutil.copyfileobj(stream, target)
        verify(draft, expected)
        if path.exists():
            verify(path, expected)
        else:
            draft.replace(path)


def plates(scans, local):
    from analysis.parallel.build import SCANS, plate

    rows = {int(row["order"]): row for row in SCANS}
    invalid = set(scans) - rows.keys()
    if invalid:
        raise ValueError(f"Unknown scan numbers: {sorted(invalid)}")
    (ROOT / "analysis/parallel/plates").mkdir(exist_ok=True)
    for scan in scans:
        row = rows[scan]
        path = ROOT / row["file"]
        print(f'{scan:03} · {row["yale_label"]}', flush=True)
        if path.exists() or local:
            verify(path, row["sha256"])
        else:
            url = row["yale_original_url"]
            if url != "https://collections.library.yale.edu/download/tiff/" + row["image_id"]:
                raise ValueError(f"Unexpected Yale URL for scan {scan}")
            with urlopen(url, timeout=120) as source:
                install(source, path, row["sha256"])
        plate(row)


def dictionary():
    # The development grid is an exact prefix of the complete grid.
    for edition in ("all", "development"):
        checks = {}
        for line in (FAMILIES / (edition + ".sha256")).read_text().splitlines():
            if line.strip() and not line.startswith("#"):
                checksum, filename = line.split(maxsplit=1)
                checks[filename] = checksum
        for name in ("catalogue.tsv", "grid.u8"):
            relative = edition + "/" + name
            path = FAMILIES / relative
            expected = checks[relative]
            if path.exists():
                verify(path, expected)
            elif name == "catalogue.tsv":
                with gzip.open(str(path) + ".gz", "rb") as source:
                    install(source, path, expected)
            elif edition == "all":
                with tempfile.TemporaryFile() as joined:
                    for part in sorted(path.parent.glob("grid.u8.zst.?")):
                        with part.open("rb") as stream:
                            shutil.copyfileobj(stream, joined)
                    joined.seek(0)
                    with subprocess.Popen(["zstd", "-dc"], stdin=joined, stdout=subprocess.PIPE) as proc:
                        install(proc.stdout, path, expected)
                        if proc.wait():
                            raise RuntimeError("Grid decompression failed")
            else:
                with (FAMILIES / "all/grid.u8").open("rb") as source, tempfile.TemporaryFile() as prefix:
                    remaining = 234579712
                    while remaining:
                        block = source.read(min(remaining, 1024 * 1024))
                        if not block:
                            raise ValueError("Incomplete grid")
                        prefix.write(block)
                        remaining -= len(block)
                    prefix.seek(0)
                    install(prefix, path, expected)
            print("Verified", relative)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    choices = parser.add_mutually_exclusive_group(required=True)
    choices.add_argument("--scans", nargs="+", type=int, help="Yale scan numbers from index.csv")
    choices.add_argument("--all", action="store_true", help="Restore all ordinary Yale photographs")
    choices.add_argument("--dictionary", action="store_true", help="Unpack the 04-families tables locally")
    parser.add_argument("--local", action="store_true", help="Only use TIFFs already present")
    args = parser.parse_args()
    if args.dictionary:
        dictionary()
    else:
        with (ROOT / "index.csv").open(newline="") as f:
            numbers = [int(row["order"]) for row in csv.DictReader(f)]
        plates(numbers if args.all else args.scans, args.local)

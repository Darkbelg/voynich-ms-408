"""Attach the frozen 04 catalogue and geometric intersections."""
import csv
import hashlib
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path


RELEASE = Path(__file__).resolve().parent.parent / "04-families"
MANIFEST_SHA256 = "49a2f5310ac016110753ce125e281492c46fb23220739d54fffe537633df1b69"


ALL_SHA256 = "f0afd01b5201e62e8fe014e794ee6053dfb9a488d34da2ae816c3b8eaa392803"


def checked04(name,combined=False):
    """Return a checked file inside the requested release."""
    release = "all" if combined else "development"
    gate = "all-ready.md" if combined else "locked.md"
    manifest = (RELEASE / (release+".sha256")).read_bytes()
    if not (RELEASE / gate).is_file() or hashlib.sha256(manifest).hexdigest() != (ALL_SHA256 if combined else MANIFEST_SHA256):
        raise ValueError("Check 04 release manifest")
    hashes = {p: h for h, p in (line.split(maxsplit=1) for line in manifest.decode().splitlines())}
    relative = release + "/" + name
    expected = hashes[relative]
    path = RELEASE / relative
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    if digest.hexdigest() != expected:
        raise ValueError(f"04 checksum mismatch {relative}")
    return path


def _rows(name,combined):
    with checked04(name + ".jsonl",combined).open(encoding="utf-8") as stream:
        yield from map(json.loads, stream)


def catalogue04(data, chunks, combined=False):
    """Call after 02 and 03. Keep dense measurements in the per-scan payloads."""
    scans = {s["scan"]: s for s in data["scans"] if combined or s["split"] == "development"}
    if len(scans) != (213 if combined else 181) or scans.keys() != chunks.keys():
        raise ValueError("Check 04 scans")
    for n, s in scans.items():
        s["retrieval"] = {}
        chunks[n].update(index={}, joins={})
    for name in ("coverage", "losses"):
        for row in _rows(name,combined):
            s = scans[row["scan"]]
            if name in s["retrieval"] or (name == "coverage" and row["image_id"] != s["image_id"]):
                raise ValueError(f"04 {name} mismatch on scan {s['scan']}")
            s["retrieval"][name] = row

    sites = {o["id"]: o["site"] for o in data["occurrences"] if "site" in o}
    intervals = {r["id"]: r for o in data["occurrences"] for r in o.get("intervals", [])}
    _index(scans, chunks, sites, combined)
    _joins(chunks, sites, intervals, combined)


def _index(scans, chunks, sites, combined):
    cells = {w["id"]: (n, parent, w) for n, chunk in chunks.items()
             for parent, windows in chunk["traces"].items() for w in windows}
    guides = {g["id"]: (n, r["parent_ids"][0]) for n, chunk in chunks.items()
              for r in chunk.get("boundaries", {}).values() for g in r["lines"]}
    with checked04("padding.tsv",combined).open(encoding="utf-8") as stream:
        padding = {key: int(count) for key, count in csv.reader(stream, delimiter="\t")}

    # Share repeated flags, coordinates and parent IDs across overlapping windows.
    @lru_cache(None)
    def flags(raw):
        return raw.split(",") if raw else []

    @lru_cache(None)
    def number(raw):
        return int(raw)

    totals = {n: Counter() for n in scans}
    margins = {n: Counter() for n in scans}
    with checked04("catalogue.tsv",combined).open(encoding="utf-8", newline="") as stream:
        for r in csv.DictReader(stream, delimiter="\t"):
            uid, n, scale = r["id"], int(r["scan"]), r["scale"]
            index = chunks[n]["index"]
            if uid in index or r["image_id"] != scans[n]["image_id"]:
                raise ValueError(f"04 duplicate or wrong image {uid}")
            box = [number(r[k]) for k in ("x0", "y0", "x1", "y1")]
            rect = [number(r[k]) for k in ("u0", "v0", "u1", "v1")]
            ccw = float(r["ccw"]) if r["ccw"] else None
            if scale == "cell":
                owner, parent, trace = cells.pop(uid)
                if (box, rect, ccw) != (trace["box"], trace["view"], trace["ccw"]):
                    raise ValueError(f"04 trace mismatch {uid}")
                uid, box, rect = trace["id"], trace["box"], trace["view"]
            elif scale == "site":
                site = sites[uid]
                owner, parent = site["scan"], site["parent_id"]
                if box != site["box"] or ccw != site["ccw"]:
                    raise ValueError(f"04 site mismatch {uid}")
            else:
                guide, start = uid.split("@")
                owner, parent = guides[guide]
                if scale not in ("1", "2", "3") or not start.endswith("+" + scale):
                    raise ValueError(f"04 span mismatch {uid}")
            if owner != n or parent != r["parent"]:
                raise ValueError(f"04 parent mismatch {uid}")

            reason = r["block"]
            totals[n][reason or "available"] += 1
            totals[n]["scale_" + scale] += 1
            white = padding.pop(uid, None)
            if white is not None:  # Zero is possible when a window exceeds a stored flank.
                if reason:
                    raise ValueError(f"04 repeated exclusion {uid}")
                margins[n][scale] += 1
                reason = "white-margin"
            index[uid] = dict(parent=parent, scale=scale, box=box, rect=rect, ccw=ccw,
                              flags=flags(r["flags"]), block=reason, padding=white, offset=int(r["offset"]))
    if cells or padding:
        raise ValueError("Unlinked 04 trace or white-margin entries")
    for n, s in scans.items():
        coverage, losses = s["retrieval"]["coverage"], s["retrieval"]["losses"]
        if (coverage["total"] != len(chunks[n]["index"])
                or any(coverage.get(k, 0) != v for k, v in totals[n].items())
                or margins[n] != losses["padding"]
                or totals[n]["available"] - sum(margins[n].values()) != losses["ranked_pool"]):
            raise ValueError(f"04 retrieval totals mismatch on scan {n}")


def _joins(chunks, sites, intervals, combined):
    # Cell intersections require the same parent. Evidence can cover competing fits.
    cells = {w["id"]: n for n, chunk in chunks.items()
             for windows in chunk["traces"].values() for w in windows}

    def links(chunk, uid):
        if uid not in chunk["joins"]:
            chunk["joins"][uid] = dict(cells=[], runs=[], evidence=[])
        return chunk["joins"][uid]

    for row in _rows("cells",combined):
        uid = row["id"]
        chunk = chunks[cells.pop(uid)]
        index = chunk["index"]
        cell = index[uid]
        if cell["box"] != row["box"]:
            raise ValueError(f"04 intersection box mismatch {uid}")
        if row["runs"]:
            links(chunk, uid)["runs"] = row["runs"]
            for key in row["runs"]:
                if index[key]["scale"] != "1" or index[key]["parent"] != cell["parent"]:
                    raise ValueError(f"04 intersection mismatch {uid} to {key}")
                links(chunk, key)["cells"].append(uid)
    if cells:
        raise ValueError("Missing 04 cell intersections")

    evidence = {**sites, **intervals}
    for row in _rows("evidence",combined):
        uid = row["id"]
        ref = evidence.pop(uid)
        chunk = chunks[row["scan"]]
        if row["scan"] != ref["scan"] or row["box"] != ref["box"]:
            raise ValueError(f"04 evidence mismatch {uid}")
        for field, scale in (("cells", "cell"), ("runs", "1")):
            links(chunk, uid)[field] = row[field]
            for key in row[field]:
                if chunk["index"][key]["scale"] != scale:
                    raise ValueError(f"04 evidence mismatch {uid} to {key}")
                links(chunk, key)["evidence"].append(uid)
    if evidence:
        raise ValueError("Missing 04 evidence intersections")

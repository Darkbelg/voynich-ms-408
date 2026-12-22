"""Offline coordinate retrieval prototype. Each extent and turn is a hypothesis."""
import argparse
import json
import math
import os
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

GRID = 32


def write_rows(path, rows):
    with path.open("x", encoding="utf-8") as out:
        for row in rows:
            print(json.dumps(row, sort_keys=True, allow_nan=False), file=out)


def read_rows(path):
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError(f"duplicate extent ID in {path}")
    return sorted(rows, key=lambda r: r["id"])


def inside(inner, outer):
    x, y, X, Y = inner
    a, b, A, B = outer
    return a <= x < X <= A and b <= y < Y <= B


def check(row, size):
    if not all(type(v) is int for v in row["box"] + row["context"]):
        return "noninteger_coordinates"
    if not inside(row["context"], (0, 0, *size)) or not inside(row["box"], row["context"]):
        return "outside_context_or_frame"
    angles = row["angles"]
    if not angles or len(set(angles)) != len(angles) or not all(
        math.isfinite(a) and 0 <= a < 360 for a in angles
    ):
        return "invalid_angles"
    if not row["group"]:
        return "missing_exposure_group"


def describe(crop, angle):
    # Estimate the paper before expanding the rotation. Keep the supplied margins.
    gray = crop.convert("L")
    paper = int(np.percentile(np.asarray(gray), 90))
    turned = gray.rotate(angle, Image.Resampling.BILINEAR, expand=True, fillcolor=paper)
    width, height = turned.size
    ratio = GRID / max(width, height)
    w, h = max(1, round(width * ratio)), max(1, round(height * ratio))
    dark = np.maximum(0, paper - np.asarray(turned, dtype=np.float32))
    peak = float(dark.max())
    if peak == 0:
        return None
    small = Image.fromarray(dark).resize((w, h), Image.Resampling.BILINEAR)
    canvas = np.zeros((GRID, GRID), dtype=np.float32)
    x, y = (GRID - w) // 2, (GRID - h) // 2
    canvas[y:y+h, x:x+w] = np.asarray(small)
    norm = np.linalg.norm(canvas)
    if not norm:
        return None
    return (canvas / norm).flatten(), {
        "angle": angle, "turned_size": [width, height], "grid_box": [x, y, x+w, y+h],
        "paper": paper, "peak_darkness": peak,
    }


def extract(manifest):
    rows = read_rows(manifest)
    rows.sort(key=lambda r: r["source"])
    image = None
    previous = None
    try:
        for row in rows:
            path = manifest.parent / row["source"]
            if path != previous:
                if image is not None:
                    image.close()
                image = Image.open(path)
                previous = path
            reason = check(row, image.size)
            if reason:
                yield row, None, None, reason
                continue
            crop = image.crop(row["box"])
            for angle in row["angles"]:
                result = describe(crop, angle)
                if result is None:
                    yield row, {"angle": angle}, None, "no_dark_contrast"
                else:
                    vector, view = result
                    yield row, view, vector, None
    finally:
        if image is not None:
            image.close()


def build(manifest, directory):
    rows, losses, vectors = {}, [], []
    for row, view, vector, reason in extract(manifest):
        key = row["id"]
        if key not in rows:
            src = os.path.relpath(manifest.parent / row["source"], directory)
            rows[key] = dict(row, source=src, views=[])
        if reason:
            losses.append({"id": key, "angle": view and view["angle"], "reason": reason})
        else:
            rows[key]["views"].append(dict(view, offset=len(vectors)))
            vectors.append(vector)
    matrix = np.stack(vectors) if vectors else np.zeros((0, GRID**2), dtype=np.float32)
    directory.mkdir()
    write_rows(directory / "occurrences.jsonl", rows.values())
    write_rows(directory / "losses.jsonl", losses)
    np.save(directory / "vectors.npy", matrix, allow_pickle=False)


def conflict(a, b):
    if a["id"] == b["id"]:
        return "same_extent"
    if a["id"] in b["alternatives"] or b["id"] in a["alternatives"]:
        return "rival_extent"
    if set(a["support"]).intersection(b["support"]):
        return "shared_ink"
    if a["scan"] == b["scan"] or a["image_id"] == b["image_id"]:
        x, y, X, Y = a["box"]
        u, v, U, V = b["box"]
        if x < U and u < X and y < V and v < Y:
            return "box_overlap"
    elif a["group"] == b["group"] and not (a["support"] and b["support"]):
        return "unresolved_link"
    return None


def residual(delta):
    """Where the first normalized view is darker, in display grid coordinates."""
    i = int(np.argmax(delta))
    if delta[i] <= 0:
        return None
    return {"xy": [i % GRID, i // GRID], "excess": round(float(delta[i]), 7)}


def rank(row, vector, lookup, matrix, k):
    # Accumulate row products in float64 without dispatching to the platform BLAS.
    raw = np.einsum("ij,j->i", matrix, vector, dtype=np.float64)
    if not np.isfinite(raw).all():
        raise ValueError("nonfinite similarity")
    scores = np.round(np.clip(raw, 0, 1), 6)
    # lookup is in ID, angle order so ties do not depend on file ordering.
    order = np.argsort(-scores[lookup["offsets"]], kind="stable")
    accepted, hits, suppressed, exclusions = [], [], Counter(), []
    for i in order:
        candidate, view = lookup["views"][i]
        for other in [row, *accepted]:
            reason = conflict(candidate, other)
            if reason:
                suppressed[reason] += 1
                exclusions.append({"id": candidate["id"], "angle": view["angle"],
                                   "reason": reason, "against": other["id"]})
                break
        else:
            accepted.append(candidate)
            offset = view["offset"]
            delta = vector - matrix[offset]
            hits.append({"id": candidate["id"], "angle": view["angle"],
                         "score": round(float(scores[offset]), 6),
                         "query_excess": residual(delta), "hit_excess": residual(-delta),
                         "turn_scores": [[v["angle"], round(float(scores[v["offset"]]), 6)]
                                         for v in candidate["views"]]})
            if len(hits) == k:
                break
    return {"hits": hits, "exclusions": exclusions, "suppressed": dict(suppressed),
            "status": "ranked" if hits else "no_eligible_hit"}


def query(directory, manifest, k):
    if k < 1:
        raise ValueError("k must be positive")
    matrix = np.load(directory / "vectors.npy", mmap_mode="r", allow_pickle=False)
    rows = read_rows(directory / "occurrences.jsonl")
    views = [(r, v) for r in rows for v in sorted(r["views"], key=lambda v: v["angle"])]
    offsets = [v["offset"] for _, v in views]
    if sorted(offsets) != list(range(len(matrix))) or matrix.shape[1] != GRID**2:
        raise ValueError("index and view table disagree")
    lookup = {"views": views, "offsets": np.asarray(offsets, dtype=np.int64)}
    for row, view, vector, reason in extract(manifest):
        result = {"query_id": row["id"], "query_angle": view and view["angle"], "view": view}
        if reason:
            result.update(status=reason, hits=[], exclusions=[], suppressed={})
        else:
            result.update(rank(row, vector, lookup, matrix, k))
        yield result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="action", required=True)
    indexer = modes.add_parser("build")
    indexer.add_argument("manifest", type=Path)
    indexer.add_argument("directory", type=Path)
    search = modes.add_parser("query")
    search.add_argument("directory", type=Path)
    search.add_argument("manifest", type=Path)
    search.add_argument("output", type=Path)
    search.add_argument("--k", type=int, default=5)
    args = parser.parse_args()
    if args.action == "build":
        build(args.manifest, args.directory)
    else:
        write_rows(args.output, query(args.directory, args.manifest, args.k))

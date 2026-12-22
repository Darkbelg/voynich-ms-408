"""Generate offline plant views and rank coarse visual similarities. See pictures.md."""
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from pathlib import Path
import os
import re
from tempfile import NamedTemporaryFile
from zipfile import BadZipFile

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = HERE / ".cache"
VIEWS = HERE / "views"
THUMBS = HERE / "thumbs"
VERSION = "1"
SIZE = 128

# Reduce the influence of page edges, dark gutters, and the scanning background.
axis = (np.arange(SIZE, dtype=np.float32) + .5) / SIZE
margin = np.minimum(axis, 1 - axis)
margin = np.minimum(margin[:, None], margin[None, :])
falloff = np.clip(margin / .10, 0, 1) ** 1.4


def unit(a):
    a = np.asarray(a, dtype=np.float32).reshape(-1)
    return a / max(float(np.linalg.norm(a)), 1.e-7)


def extent(total):
    """Truncate the two most peripheral percent of estimated ink on each side."""
    if total.sum() <= 0:
        return 0, len(total)
    lo, hi = np.searchsorted(np.cumsum(total), total.sum() * np.array([.02, .98]))
    return max(0, int(lo) - 2), min(len(total), int(hi) + 3)


def pooled(a, n):
    return a.reshape(n, SIZE // n, n, SIZE // n).mean((1, 3))


def zoom(a, box):
    return np.asarray(Image.fromarray(a.astype('f')).crop(box).resize(
        (SIZE, SIZE), Image.Resampling.BILINEAR))


def bump(value, bins, width):
    return np.exp(-.5 * ((value - bins) / width)**2)


def describe(im):
    """Estimate a paper colour and a soft, location-dependent foreground mask."""
    rgb = np.asarray(im.resize((SIZE, SIZE), Image.Resampling.LANCZOS), dtype='f')
    red, green, blue = rgb.transpose(2, 0, 1)
    light = .3 * red + .55 * green + .15 * blue
    paper = np.percentile(light, 80)
    background = light >= paper
    r = red - green
    b = blue - green
    r = r - np.median(r[background])
    b = b - np.median(b[background])
    chroma = np.hypot(r, b)
    dy, dx = np.gradient(light)
    edges = np.clip(np.hypot(dx, dy) / 35, 0, 1)
    paint = np.clip((chroma - 11) / 29, 0, 1)
    dark = np.clip((paper - light - 28) / 75, 0, 1)
    mask = np.maximum(dark * (.42 + .58 * edges), paint)
    mask *= falloff
    mask[(light < 60) & (margin < .09)] *= .04
    y0, y1 = extent(mask.sum(1))
    x0, x1 = extent(mask.sum(0))
    box = x0, y0, x1, y1
    shape = zoom(mask, box)
    detail = zoom(edges * np.sqrt(mask), box)
    grid = pooled(shape, 16)
    row = grid.sum(1)
    col = grid.sum(0)
    # Horizontal span at successive heights, independent of total ink mass.
    s = np.linspace(-1, 1, 16, dtype='f')
    spread = np.sqrt((grid * s**2).sum(1) / (row + .001))
    ratio = (x1 - x0) * im.width / ((y1 - y0) * im.height)
    density = np.sqrt(shape.mean())
    texture = detail.mean() / (shape.mean() + .001)
    # Soft pigment counts by quadrant of the paper-relative colour plane.
    colour = np.stack([np.maximum(-r, 0), np.maximum(r, 0),
                       np.maximum(-b, 0), np.maximum(b, 0),
                       np.maximum(32 - chroma, 0)]) * mask
    parts = [
        (.25, pooled(shape, 8)), (.11, grid), (.12, row), (.07, col),
        (.08, spread), (.10, pooled(detail, 8)),
        (.09, bump(np.log(ratio), np.linspace(-2, 2, 15), .33)),
        (.06, bump(density, np.linspace(0, 1, 12), .11)),
        (.05, bump(texture, np.linspace(0, 2, 14), .19)),
        (.07, colour.reshape(5, 4, SIZE // 4, SIZE).sum((2, 3))),
    ]
    return unit(np.concatenate([w**.5 * unit(a) for w, a in parts]))


def atomic(path, save):
    with NamedTemporaryFile(dir=path.parent, delete=False) as out:
        tmp = Path(out.name)
        try:
            save(out)
            out.flush()
            tmp.chmod(0o644)
            tmp.replace(path)
        finally:
            tmp.unlink(missing_ok=True)


def process(task):
    path, records = task
    out = {}
    stamp = path.stat()
    todo = []
    for key, raw in records:
        box = tuple(map(int, raw.split(','))) if raw else None
        tag = sha256(repr((VERSION, path.relative_to(ROOT), stamp.st_mtime_ns,
                           stamp.st_size, box)).encode()).hexdigest()
        cache = CACHE / (key + ".npz")
        view = VIEWS / (key + ".jpg")
        thumb = THUMBS / (key + ".jpg")
        if cache.exists() and view.is_file() and thumb.is_file():
            try:
                with np.load(cache, allow_pickle=False) as f:
                    if f['tag'].item() == tag:
                        out[key] = f['vector']
                        continue
            except (ValueError, KeyError, BadZipFile, OSError, EOFError):
                pass
        todo.append((key, box, tag, cache, view, thumb))
    if todo:
        with Image.open(path) as source:
            for key, box, tag, cache, view, thumb in todo:
                if box is not None:
                    if not (len(box) == 4 and 0 <= box[0] < box[2] <= source.width
                            and 0 <= box[1] < box[3] <= source.height):
                        raise ValueError(f"{key}: {box} outside {path} {source.size}")
                    im = source.crop(box).convert("RGB")
                else:
                    im = source.convert("RGB")
                im.thumbnail((1120, 1390), Image.Resampling.LANCZOS)
                atomic(view, lambda f: im.save(f, "JPEG", quality=89))
                vec = describe(im)
                im.thumbnail((216, 244), Image.Resampling.LANCZOS)
                atomic(thumb, lambda f: im.save(f, "JPEG", quality=84))
                atomic(cache, lambda f: np.savez(f, tag=tag, vector=vec))
                out[key] = vec
    return out


def prepare(rows):
    for directory in (VIEWS, THUMBS, CACHE):
        directory.mkdir(exist_ok=True)
    by_source = defaultdict(list)
    ids = set()
    for row in rows:
        key = row["id"]
        if not re.fullmatch("[a-zA-Z0-9-]+", key) or key in ids:
            raise ValueError(f"Bad or repeated picture ID {key!r}")
        ids.add(key)
        if row["image"]:
            by_source[ROOT / row["image"]].append((key, row["box"]))
    features = {}
    with ProcessPoolExecutor(max_workers=min(6, os.cpu_count() or 1)) as workers:
        for batch in workers.map(process, by_source.items(), chunksize=4):
            features.update(batch)
    return features


def ranks(voy, refs, vs):
    """Keep global and per-manuscript neighbours in both directions."""
    voy = [r for r in voy if r["image"]]
    refs = [r for r in refs if r["image"]]
    if not voy or not refs:
        return {}

    def matrix(rows):
        a = np.stack([vs[r["id"]] for r in rows]).astype(np.float32)
        if not np.isfinite(a).all():
            raise ValueError("Non-finite visual feature")
        return a / np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1.e-7)

    scores = matrix(voy) @ matrix(refs).T
    # Invert the global reference ordering once, then use those same ranks
    # when selecting the first six examples within each book.
    order = np.argsort(-scores, axis=1, kind="stable")
    forward = np.empty_like(order)
    np.put_along_axis(forward, order, np.arange(len(refs))[None, :] + 1, axis=1)
    keep = forward <= 15
    groups = defaultdict(list)
    for j, r in enumerate(refs):
        groups[r["book"]].append(j)
    for js in groups.values():
        idx = np.array(js)
        local = np.argsort(forward[:, idx], axis=1)[:, :6]
        keep[np.arange(len(voy))[:, None], idx[local]] = True

    result = {}
    for i, v in enumerate(voy):
        for j in np.flatnonzero(keep[i]):
            result[v["id"], refs[j]["id"]] = {"v_rank": int(forward[i, j])}
    reverse = np.argsort(-scores, axis=0, kind="stable")[:5]
    for j, r in enumerate(refs):
        for place, i in enumerate(reverse[:, j], 1):
            result.setdefault((voy[i]["id"], r["id"]), {})["r_rank"] = place
    return result

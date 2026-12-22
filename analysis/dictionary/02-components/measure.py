"""Source-pixel diagnostics. No writing or character segmentation."""
import math

import numpy as np
from PIL import ImageFilter

CELL = 32
LEVELS = (6, 18, 36)
FIELDS = ("ge6", "ge18", "ge36", "h_starts", "v_starts", "h_gap1", "v_gap1")


def inside(box, bounds):
    x, y, r, b = box
    return (all(type(v) is int for v in box) and
            bounds[0] <= x < r <= bounds[2] and bounds[1] <= y < b <= bounds[3])


def original(region, u, v):
    """01 v1 view edge coordinates to original edge coordinates. None for padding."""
    w, h = int(region["width"]), int(region["height"])
    x, y, r, b = (int(region[k]) for k in ("x0", "y0", "x1", "y1"))
    angle = float(region["ccw"] or 0)
    if not (0 <= u < w and 0 <= v < h):
        return None
    if region["kind"] == "ring":
        extra = int(region["overlap"])
        if not (extra <= u < w - extra):
            return None  # do not assign seam copies
        if angle == 180:
            u, v = w - u, h - v
        elif angle != 0:
            raise ValueError("unexpected ring angle")
        t = 2 * math.pi * (u - extra) / (w - 2 * extra)
        d = float(region["radius"]) + h / 2 - v
        a = float(region["cx"]) + d * math.sin(t)
        c = float(region["cy"]) - d * math.cos(t)
    elif region["kind"] == "box":
        t = math.radians(angle)
        du, dv = u - w / 2, v - h / 2
        a = (x + r) / 2 + du * math.cos(t) - dv * math.sin(t)
        c = (y + b) / 2 + du * math.sin(t) + dv * math.cos(t)
    else:
        raise ValueError(region["kind"])
    return (a, c) if x <= a < r and y <= c < b else None


def contrast(image):
    gray = image.convert("L")
    base = gray.filter(ImageFilter.BoxBlur(12))
    return np.asarray(base, dtype=np.int16) - np.asarray(gray, dtype=np.int16)


def grid(image):
    """Count events at their first pixel, retaining neighbours over cell edges."""
    width, height = image.size
    out = np.zeros(((height + CELL - 1) // CELL, (width + CELL - 1) // CELL,
                    len(FIELDS)), dtype=np.uint16)
    # Bound temporary memory on wide foldouts. Halo covers blur plus one neighbour.
    for top in range(0, height, 512):
        end = min(height, top + 512)
        start = max(top - 13, 0)
        data = contrast(image.crop((0, start, width, min(height, end + 13))))
        m = data >= LEVELS[1]
        l, r = top - start, end - start
        main = m[l:r]
        padded = np.pad(m, 1)
        left = padded[l+1:r+1, :-2]
        right = padded[l+1:r+1, 2:]
        up = padded[l:r, 1:-1]
        down = padded[l+2:r+2, 1:-1]
        for j, event in enumerate((data[l:r] >= LEVELS[0], main,
                                   data[l:r] >= LEVELS[2], main & ~left,
                                   main & ~up, left & ~main & right,
                                   up & ~main & down)):
            a = np.pad(event, ((0, -(end-top) % CELL), (0, -width % CELL)))
            block = a.reshape(a.shape[0] // CELL, CELL, -1, CELL)
            k = top // CELL
            out[k:k + block.shape[0], :, j] = block.sum(axis=(1, 3))
    return out


def runs(mask):
    """Half-open runs on a specified cut. Not a count of written units."""
    edges = np.flatnonzero(np.diff(np.pad(mask, 1)))
    return edges.reshape(-1, 2).tolist()


def arms(mask, center, radius):
    """Dark intervals around a closed square, independent of starting corner."""
    x, y = center
    a, b, c, d = x-radius, y-radius, x+radius, y+radius
    if radius < 1 or not inside([a, b, c+1, d+1], [0, 0, *mask.shape[::-1]]):
        return None
    ring = np.concatenate((mask[b, a:c], mask[b:d, c], mask[d, a+1:c+1][::-1],
                           mask[b+1:d+1, a][::-1]))
    return int(np.count_nonzero(ring & ~np.roll(ring, 1))) if not ring.all() else None


def connected(mask, a, b, diagonal):
    """Local only. An absent anchor cannot establish separation."""
    def on(x, y):
        return 0 <= y < mask.shape[0] and 0 <= x < mask.shape[1] and mask[y, x]

    if not on(*a) or not on(*b):
        return None
    seen = {tuple(a)}
    todo = [tuple(a)]
    while todo:
        x, y = todo.pop()
        if (x, y) == tuple(b):
            return True
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                p = (x + dx, y + dy)
                if (diagonal or not dx * dy) and p not in seen and on(*p):
                    seen.add(p)
                    todo.append(p)
    return False


def profiles(data, box, probes):
    """Region-local probe inputs. Results can be traced through the original box."""
    x, y, r, b = box
    if not inside(box, [0, 0, *data.shape[::-1]]):
        raise ValueError(box)
    roi = data[y:b, x:r]
    results = {}
    for level in LEVELS:
        mask = roi >= level
        cuts = {}
        for axis, pos in probes.get("cuts", []):
            if axis not in ("x", "y") or pos < 0:
                raise ValueError((axis, pos))
            cuts[f"{axis}{pos}"] = runs(mask[pos] if axis == "y" else mask[:, pos])
        result = dict(cuts=cuts)
        if "meeting" in probes:
            p, radii = probes["meeting"]
            result["intervals"] = [arms(mask, p, k) for k in radii]
        if "bridge" in probes:
            win, p, q = probes["bridge"]
            if not inside(win, [0, 0, r-x, b-y]):
                raise ValueError(win)
            a, c, e, f = win
            result["connected4_8"] = [connected(mask[c:f, a:e], (p[0]-a, p[1]-c),
                                                (q[0]-a, q[1]-c), diag)
                                       for diag in (False, True)]
        results[str(level)] = result
    return results


def diagnose(image, site):
    """Compare local mean to an explicitly chosen background patch."""
    box = site["box"]
    x, y, r, b = box
    probes = site["probes"]
    paper = probes["paper"]
    if not inside(box, [0, 0, *image.size]) or not inside(paper, site["context_box"]):
        raise ValueError(site["id"])
    patch = np.asarray(image.crop(paper).convert("L"), dtype=np.int16)
    median = float(np.median(patch))
    raw = np.asarray(image.crop(box).convert("L"), dtype=np.int16)
    ax, ay = max(x - 12, 0), max(y - 12, 0)
    padded = image.crop((ax, ay, min(r+12, image.width), min(b+12, image.height)))
    return dict(site_id=site["id"], paper_median=median,
                paper_range=[int(patch.min()), int(patch.max())],
                local=profiles(contrast(padded), [x-ax, y-ay, r-ax, b-ay], probes),
                paper=profiles(median - raw, [0, 0, r-x, b-y], probes))

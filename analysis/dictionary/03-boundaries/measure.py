"""03. Derive directed distances from traced witnesses. No image or label lookup."""
import json
import math
from copy import deepcopy
from pathlib import Path


def source_point(region, u, v):
    """01 v1 display edges to source edges. Reject padding and repeated ring columns."""
    w, h = int(region["width"]), int(region["height"])
    theta = float(region["ccw"] or 0)
    if not (0 <= u <= w and 0 <= v <= h):
        raise ValueError("outside view")
    if region["kind"] == "ring":
        overlap = int(region["overlap"])
        if not (overlap <= u <= w - overlap and w > 2 * overlap):
            raise ValueError("repeated columns")
        if theta == 180:
            u, v = w - u, h - v
        elif theta != 0:
            raise ValueError("unknown ring turn")
        q = math.tau * (u - overlap) / (w - 2 * overlap)
        r = float(region["radius"]) + h / 2 - v
        if r <= 0:
            raise ValueError("undefined radial mapping")
        return [float(region["cx"]) + r * math.sin(q), float(region["cy"]) - r * math.cos(q)]
    if region["kind"] != "box":
        raise ValueError("unknown view")
    a, b = u - w / 2, v - h / 2
    x0, y0, x1, y1 = [int(region[k]) for k in ("x0", "y0", "x1", "y1")]
    c, s = math.cos(math.radians(theta)), math.sin(math.radians(theta))
    x, y = (x0 + x1) / 2 + a*c - b*s, (y0 + y1) / 2 + a*s + b*c
    if not (x0-1e-8 <= x <= x1+1e-8 and y0-1e-8 <= y <= y1+1e-8):
        raise ValueError("rotation padding")
    return [x, y]


class Trace:
    def __init__(self, line):
        self.closed = line["closed"]
        self.circle = line.get("circle")
        self.segments = []
        self.length = 0
        if self.circle:
            r = self.circle["radius"]
            if r <= 0 or not self.closed or self.circle["sense"] not in (1, -1):
                raise ValueError("invalid circle")
            self.length = math.tau * r
            return
        path = line["path"]
        if len(path) < 2 or self.closed != (path[0] == path[-1]):
            raise ValueError("invalid path or closure")
        for a, b in zip(path, path[1:]):
            length = math.dist(a, b)
            if not length:
                raise ValueError("repeated vertex")
            self.segments.append((a, (b[0]-a[0])/length, (b[1]-a[1])/length, length, self.length))
            self.length += length

    def project(self, point):
        if point is None:
            return {"s": None, "issue": "missing"}
        if self.circle:
            c = self.circle
            dx, dy = point[0]-c["cx"], point[1]-c["cy"]
            if dx == dy == 0:
                return {"s": None, "issue": "circle centre"}
            fraction = (c["sense"] * math.atan2(dx, -dy) / math.tau) % 1
            if math.isclose(fraction, 1, abs_tol=1e-12):
                fraction = 0
            return dict(s=fraction*self.length, v=c["sense"]*(c["radius"]-math.hypot(dx, dy)),
                        segment=0, fraction=fraction)
        candidates = []
        for i, ((x, y), ux, uy, length, start) in enumerate(self.segments):
            dx, dy = point[0]-x, point[1]-y
            along = dx*ux + dy*uy
            d = min(length, max(0, along))
            dist = math.hypot(dx-d*ux, dy-d*uy)
            s = (start+d) % self.length if self.closed else start+d
            candidates.append((dist, dict(s=s, v=dy*ux-dx*uy, segment=i, fraction=d/length),
                               abs(along-d) > 1e-8))
        nearest = min(item[0] for item in candidates)
        ties = [item for item in candidates if abs(item[0]-nearest) < 1e-8]
        if max(item[1]["s"] for item in ties) - min(item[1]["s"] for item in ties) > 1e-8:
            return {"s": None, "issue": "different nearest positions", "options": [t[1] for t in ties]}
        _, best, outside = min(ties, key=lambda t: t[2])
        if outside:
            return {"s": None, "issue": "beyond segment", "options": [best]}
        return best


def measure_line(line):
    trace = Trace(line)
    length = line["length"] = trace.length
    body = line["body"]
    if not body or len(line["between"]) != len(body)-1+int(trace.closed):
        raise ValueError("expected one relation per adjacency")
    for item in body + line["spans"]:
        if len(item["edges"]) != 2 or len(item["error"]) != 2:
            raise ValueError("need two edge slots")
        item["projection"] = [trace.project(p) for p in item["edges"]]
        for p, err in zip(item["projection"], item["error"]):
            if p["s"] is not None and (err is None or err < 0 or not math.isfinite(err)):
                raise ValueError("missing or invalid uncertainty")
        a, b = (p["s"] for p in item["projection"])
        if item.get("wrap") and not trace.closed:
            raise ValueError("open path cannot wrap")
        if a is not None and b is not None and (b < a) != bool(item.get("wrap")):
            raise ValueError("check edge order or seam")
    for i, rel in enumerate(line["between"]):
        left, right = body[i], body[(i+1) % len(body)]
        if not set(rel["choices"]) <= {"split", "join"}:
            raise ValueError("unknown division")
        rel.update(pair=[left["id"], right["id"]], gap=None, bounds=None, overlays=None)
        a = left["projection"][1]["s"]
        b = right["projection"][0]["s"]
        if a is None or b is None:
            continue
        if i+1 == len(body):
            b += length
        if left.get("wrap"):
            a += length
        gap = b-a
        err = left["error"][1]+right["error"][0]
        rel.update(gap=gap, bounds=[gap-err, gap+err], overlays=[])
        if gap <= 0:
            continue
        for span in line["spans"]:
            u, v = (p["s"] for p in span["projection"])
            if u is None or v is None:
                rel["overlays"].append(dict(id=span["id"], length=None))
                continue
            if span.get("wrap"):
                v += length
            shifts = (-length, 0, length) if trace.closed else (0,)
            overlap = sum(max(0, min(b,v+k)-max(a,u+k)) for k in shifts)
            if overlap:
                rel["overlays"].append(dict(id=span["id"], length=overlap))


def measure(record):
    out = deepcopy(record)
    bodies, spans = set(), set()
    for line in out["lines"]:
        if line["parent_id"] not in out["parent_ids"]:
            raise ValueError("unknown parent")
        for p in line["body"]:
            if p["id"] in bodies:
                raise ValueError("repeated body anchor")
            bodies.add(p["id"])
        spans.update(p["id"] for p in line["spans"])
        measure_line(line)
    linked = {k for rel in out["relations"] for k in rel["ids"]}
    if not (bodies | spans | linked) <= out["patches"].keys():
        raise ValueError("unknown patch")
    if not out["cases"] or len({c["id"] for c in out["cases"]}) != len(out["cases"]):
        raise ValueError("need distinct cases")
    for case in out["cases"]:
        if case["attach"].keys() != spans - bodies:
            raise ValueError("need explicit assignment for each disputed span")
        if any(not set(ids) <= bodies for ids in case["attach"].values()):
            raise ValueError("unknown body")
    return out


def matching_cases(record, groups, claims=()):
    """Groups list exact consecutive body groups. Claims are (span, owner) pairs."""
    wanted = {p for group in groups for p in group}
    if not wanted or len(wanted) != sum(map(len, groups)) or not all(groups):
        return []
    locations = {p["id"]: (line, i) for line in record["lines"] for i, p in enumerate(line["body"])}
    if not wanted <= locations.keys():
        return []
    for group in groups:
        line, start = locations[group[0]]
        n = len(line["body"])
        if not line["closed"] and start + len(group) > n:
            return []
        for k, patch in enumerate(group):
            if line["body"][(start+k) % n]["id"] != patch:
                return []
            if k and "join" not in line["between"][(start+k-1) % n]["choices"]:
                return []
        # An interruption terminates a search without implying a visible split.
        for j in (start-1, start+len(group)-1):
            if line["closed"] and len(group) == n:
                continue
            if line["closed"] or 0 <= j < n-1:
                choices = line["between"][j % n]["choices"]
                if choices and "split" not in choices:
                    return []
    return [c["id"] for c in record["cases"]
            if all(owner in wanted and owner in c["attach"].get(span, []) for span, owner in claims)]


if __name__ == "__main__":
    demo = json.loads(Path(__file__).with_name("synthetic.json").read_text())
    print(json.dumps(measure(demo), allow_nan=False, separators=(",", ":")))

"""Join the 02 development or extension release to the viewer's 01 layout."""
import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path


HERE = Path(__file__).resolve().parent
RELEASE = HERE.parent / "02-components"
MANIFEST_SHA256 = "0445ee5e0234d0a4ac5ec3b0c0de1bae4626209c4adc28d49697e7d1d8ac772c"


EXTENSION_SHA256 = "7591682a0e2f2374d1683fbb3b4cec21f4f11458c2e7231ad94fa5c9e21dd9de"


def components(data, chunks, extension=False):
    """Attach paired observations and close coverage, keeping dense windows per scan."""
    phase = "extension" if extension else "development"
    gate = "all-ready.md" if extension else "development-ready.md"
    digest = EXTENSION_SHA256 if extension else MANIFEST_SHA256
    manifest = (RELEASE / (phase+".sha256")).read_bytes()
    if not (RELEASE / gate).is_file() or hashlib.sha256(manifest).hexdigest() != digest:
        raise ValueError("Check 02 release freeze")
    hashes = {p: h for h, p in (line.split(maxsplit=1) for line in manifest.decode().splitlines())}

    @lru_cache(None)
    def checked(name):
        relative = phase + "/" + name
        path = RELEASE / relative
        if hashlib.sha256(path.read_bytes()).hexdigest() != hashes[relative]:
            raise ValueError(f"02 checksum mismatch {relative}")
        return path

    def rows(name):
        with checked(name + ".jsonl").open(encoding="utf-8") as stream:
            yield from map(json.loads, stream)

    scans = {s["scan"]: s for s in data["scans"] if s["split"] == ("reserve" if extension else "development")}
    parents = {p["id"]: p for p in data["occurrences"] if "stored" in p and p["scan"] in scans}
    if (len(scans),len(parents)) != ((32,329) if extension else (181,2071)) or scans.keys() != chunks.keys():
        raise ValueError("Expected complete layout before importing 02")

    def source(row):
        s = scans[row["scan"]]
        if s["image_id"] != row["yale_id"] or s["original"] != "../../../" + row["source"]:
            raise ValueError(f"02 source mismatch on scan {s['scan']}")
        return s

    sources = list(rows("sources"))
    if len(sources) != len(scans) or {r["scan"] for r in sources} != scans.keys():
        raise ValueError("Incomplete 02 source list")
    for r in sources:
        if any(source(r)[k] != r[k] for k in ("width", "height", "sha256")):
            raise ValueError(f"02 source metadata mismatch on scan {r['scan']}")

    _coverage(scans, rows, source)
    _windows(parents, chunks, rows("regions"), source, checked("traces.tsv.gz"), 27895 if extension else 176338)
    _sites(data, parents, rows, source, checked, extension)
    if extension:
        _visibility(data, parents, chunks, rows, checked)


def _box(coords, scan):
    l, t, r, b = coords
    if not (0 <= l < r <= scan["width"] and 0 <= t < b <= scan["height"]):
        raise ValueError(f"Outside scan {scan['scan']} {coords}")
    return coords


def _coverage(scans, rows, source):
    # Check the whole partition before dropping the implicit unexamined background.
    patches = defaultdict(list)
    totals = defaultdict(Counter)
    for row in rows("coverage"):
        s = source(row)
        n, state = s["scan"], row["state"]
        l, t, r, b = _box(row["box"], s)
        if any(x < r and l < u and y < b and t < v for x, y, u, v in patches[n]):
            raise ValueError(f"Overlapping 02 coverage on {n}")
        patches[n].append(row["box"])
        totals[n][state] += (r-l)*(b-t)
        if state != "unexamined":
            basis = "Paired close inspection by " + ", ".join(row["reader"])
            s.setdefault("closeCoverage", []).append(dict(box=row["box"], state=state, basis=basis))
    for row in rows("areas"):
        n = row["scan"]
        s = scans[n]
        areas = totals.pop(n)
        if areas != row["area_px"] or sum(areas.values()) != s["width"] * s["height"]:
            raise ValueError(f"Check 02 coverage areas on {n}")
        s.setdefault("closeCoverage", [])
    if totals or patches.keys() != scans.keys():
        raise ValueError("Missing 02 coverage")


def _windows(parents, chunks, ledger, source, path, expected_count):
    for chunk in chunks.values():
        chunk["traces"] = {}
    views = {}
    for row in ledger:
        key = row["parent_id"]
        parent = parents[key]
        s = source(row)
        view = parent["stored"].get("arc", parent["stored"])
        if (key in views or parent["scan"] != s["scan"] or parent["panel"] != row["panel"]
                or parent["duplicate"] != row["duplicate"] or view["path"] != row["view"]
                or view.get("u_offset", 0) != row["offset"]
                or row["repeat_of"] and row["repeat_of"] not in {r["id"] for r in parent["repeats"]}):
            raise ValueError(f"02 region mismatch {key}")
        parent["trace"] = row
        windows = chunks[s["scan"]]["traces"][key] = []
        views[key] = s, view, windows
    if views.keys() != parents.keys():
        raise ValueError("Incomplete 02 region ledger")

    seen = set()
    with gzip.open(path, "rt", encoding="utf-8", newline="") as stream:
        table = csv.DictReader(stream, delimiter="\t")
        fields = table.fieldnames[table.fieldnames.index("weak"):]
        for r in table:
            key = r["parent_id"]
            s, view, windows = views[key]
            row = parents[key]["trace"]
            uid = r["id"]
            u, v, right, bottom = (int(r[k]) for k in ("u0", "v0", "u1", "v1"))
            if (int(r["scan"]) != s["scan"] or r["yale_id"] != s["image_id"] or r["panel"] != row["panel"]
                    or uid in seen or uid != f"t02-{key}-{u}-{v}"):
                raise ValueError(f"02 window mismatch {uid}")
            seen.add(uid)
            u -= row["offset"]
            right -= row["offset"]
            if not (row["trim"] <= u < right <= view["width"] - row["trim"] and 0 <= v < bottom <= view["height"]):
                raise ValueError(f"Outside 01 view {uid}")
            box = _box([int(r[k]) for k in ("x0", "y0", "x1", "y1")], s)
            windows.append(dict(id=uid, box=box, view=[u, v, right, bottom], status=r["status"],
                                ccw=float(r["ccw"]) if r["ccw"] else None,
                                counts={k: int(r[k]) for k in fields}))
    if len(seen) != expected_count:
        raise ValueError("Incomplete 02 window table")
    for key, (_, _, windows) in views.items():
        counts = parents[key]["trace"]["counts"]
        expected = {k: v for k, v in counts.items() if k not in ("padding", "no_middle")}
        if Counter(w["status"] for w in windows) != expected:
            raise ValueError(f"02 window status mismatch {key}")


def _sites(data, parents, rows, source, checked, extension):
    layout = "all" if extension else "development"
    sites = {r["id"]: r for r in rows("sites")}
    if len(sites) != (52 if extension else 229) or sites.keys() & parents.keys():
        raise ValueError("Check 02 site IDs")
    for name, field in (("comparisons", "comparison"), ("measurements", "measurements"),
                        ("diagnostics", "diagnostics")):
        for row in rows(name):
            site = sites[row["site_id"]]
            if field in site:
                raise ValueError(f"Repeated {name} row for {site['id']}")
            site[field] = row
    notes = defaultdict(dict)
    for row in rows("observations"):
        site = sites[row["site_id"]]
        readers = notes[site["id"]]
        if row["reader"] in readers or any(row[k] != site[k] for k in ("sheet", "slot")):
            raise ValueError(f"02 observation mismatch {site['id']}")
        readers[row["reader"]] = row

    for uid, site in sites.items():
        s = source(site)
        key = site["parent_id"]
        frame = key == s["id"]
        parent = s if frame else parents[key]
        panels = [p["panel"] for p in s["panels"]] if frame else parent["panel"].split("|")
        table = "scans" if frame else "regions"
        if (parent["scan"] != s["scan"] or site["panel"] not in panels
                or site["orientation_ref"] != f"../01-orientation/{layout}/{table}.csv#{key}"):
            raise ValueError(f"02 site parent mismatch {uid}")
        comparison = site["comparison"]
        if len(notes[uid]) != 2 or set(comparison["readers"]) != notes[uid].keys():
            raise ValueError(f"Check 02 reader pair {uid}")
        site["observations"] = [notes[uid][reader] for reader in comparison["readers"]]
        for other in comparison["negative_ids"]:
            ref = sites[other]
            if (ref["pool"] != site["pool"] or ref["feature"] != site["feature"]
                    or ref["comparison"]["states"] != ["absent", "absent"]):
                raise ValueError(f"02 comparison mismatch {uid} to {other}")
        sheet = site["sheet"]
        detail = uid.startswith("d")
        if detail:
            name = f"details{sheet}.png"
        elif sheet in (157, 178):
            name = f"extra{sheet}.png"
        else:
            name = f"fields/{sheet:02d}.png"
        site["sheetPath"] = "../02-components/" + str(checked(name).relative_to(RELEASE))
        flags = list(comparison["flags"])
        if site["ccw"] is None or parent.get("state") == "unresolved":
            flags.append("Unresolved layout")
        data["occurrences"].append(dict(
            id=uid, scan=s["scan"], image_id=s["image_id"], panel=site["panel"],
            box=_box(site["box"], s), context=_box(site["context_box"], s),
            angles=[] if site["ccw"] is None else [site["ccw"]], basis=site["opportunity"],
            scale="Close detail" if detail else "Close field", parents=[] if frame else [key],
            alternatives=[], uncertainty=flags, duplicate=parent["duplicate"], group=s["group"],
            support=[], site=site))


def _visibility(data, parents, chunks, rows, checked):
    def asset(name):
        return '../02-components/'+checked(name).relative_to(RELEASE).as_posix()

    seen = set()
    for v in rows('visibility'):
        key = v['parent_id']
        o = parents[key]
        if (key in seen or any(v[k]!=o[k] for k in ('scan','box','panel','state','basis','duplicate'))
                or v['alternative']!=o['notes'] or v['ccw']!=o['stored']['ccw']
                or v['repeat_of']!=o['trace']['repeat_of'] or v['yale_id']!=o['image_id']
                or bool(v['clipped_alternative'])!=bool(o.get('companion'))
                or bool(v['ring'])!=(o['stored']['kind']=='ring')):
            raise ValueError('Visibility mismatch '+key)
        seen.add(key)
    if seen!=parents.keys():
        raise ValueError('Visibility ledger incomplete')

    notes = {}
    for c in rows('context'):
        key = c['parent_id']
        if parents[key]['box']!=c['box'] or parents[key]['state']!=c['state']:
            raise ValueError(key)
        notes[key] = parents[key]['visibilityNotes'] = dict(path=asset(c['context']),box=c['context_box'],readers=[])
    for reader in ['edgesC','edgesD']:
        with checked(reader+'.tsv').open() as f:
            for key,description,limit in csv.reader(f,delimiter='\t'):
                notes[key]['readers'].append(dict(reader=reader,description=description,limit=limit))
    if len(notes)!=9 or any(len(n['readers'])!=2 for n in notes.values()):
        raise ValueError('Check context notes')

    def check_overlap(key,box,overlap):
        o = parents[key]
        l,t,r,b = o['box']
        x,y,u,v = box
        if o['state']!='obscured' or [max(x,l),max(y,t),min(u,r),min(v,b)]!=overlap:
            raise ValueError('Check overlap '+key)

    windows = {t['id']:t for c in chunks.values() for group in c['traces'].values() for t in group}
    data['visibilityWarnings'] = {}
    for r in rows('trace-warnings'):
        key = r['id']
        t = windows[key]
        check_overlap(r['obscured'],t['box'],r['overlap'])
        data['visibilityWarnings'].setdefault(key,[]).append(r)
    sites = {o['id']:o for o in data['occurrences'] if 'site' in o}
    for r in rows('site-warnings'):
        key = r['site_id']
        check_overlap(r['basis'],sites[key]['box'],r['box'])
        data['visibilityWarnings'].setdefault(key,[]).append(dict(obscured=r['basis'],overlap=r['box']))
    if sum(map(len,data['visibilityWarnings'].values()))!=420:
        raise ValueError('Missing visibility warnings')
    physical = {(r['repeat'],int(r['scan'])):r for r in data['physical']}
    data['exposures'] = list(rows('exposures'))
    for r in data['exposures']:
        f = physical.pop((r['physical_context'],r['scan']))
        if (f['image_id']!=r['yale_id'] or f['role']!=r['local_role'] or int(f['ccw'])!=r['ccw']
                or r['box']!=[int(f[k]) for k in ('x0','y0','x1','y1')]):
            raise ValueError('Invalid exposure '+str(f))
        r['plate'] = asset(r['physical_context']+'.png')
    if physical:
        raise ValueError('Missing exposure')

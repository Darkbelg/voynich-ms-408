"""Read only archived data. Run with python3 test_names.py."""
import json
from itertools import combinations, permutations, product
from pathlib import Path

here = Path(__file__).resolve().parent
archive = here.parents[2] / "bouchard-overlap/originals"
anchors = json.loads((archive / "voynich_phase40/ANCHORS.json").read_text())["anchors"]
table = json.loads((archive / "voynich_phase38/KEY.json").read_text())
panels = "ABCDE"
names = ("POLAR", "EXPE", "TOARE", "O’CETE", "O’COR")  # Figure 1, p. 4
targets = tuple(name.lower().replace("’", "") for name in names)


def forms(panel, anchor):
    # Derive variants anew from the lines quoted in ANCHORS. Keep source labels.
    readings = {}
    for entry in anchor["witnesses"]:
        token = entry["line"].split()[1].split("=")[0]
        if panel == "B":
            token = token.split("{star}" if "{star}" in token else "<->")[1]
        token = token.replace("!", "")
        assert token == entry["normalized"] and token.isalpha()
        readings.setdefault(token, []).append(entry.get("transcriber_code", entry["source"]))
    return readings


variants = [forms(panel, anchor) for panel, anchor in zip(panels, anchors)]


def extend(word, plain, key):
    # Enumerate all cuts, checking the same letter always has the same code.
    for cuts in combinations(range(1, len(word)), len(plain) - 1):
        next_key = key.copy()
        for letter, left, right in zip(plain, (0,) + cuts, cuts + (len(word),)):
            chunk = word[left:right]
            if len(chunk) > 3 or next_key.setdefault(letter, chunk) != chunk:
                break
        else:
            if all(not x.startswith(y) for x, y in permutations(next_key.values(), 2)):
                yield next_key


def models(inputs, outputs, omit=""):
    pairs = [(s, t) for i, s, t in zip(panels, inputs, outputs) if i not in omit]
    pairs.sort(key=lambda pair: len(pair[0]) - len(pair[1]))
    for step in (1, -1):
        for size in range(3):
            suffix = pairs[0][0][::step][-size:] if size else ""
            keys = [{}]
            for s, t in pairs:
                raw = s[::step]
                if not raw.endswith(suffix) or len(raw) - size < len(t):
                    keys = []
                    break
                keys = [k2 for k in keys for k2 in extend(raw.removesuffix(suffix), t, k)]
                if not keys:
                    break
            for key in keys:
                yield step, suffix, key


def decode(token, model):
    step, suffix, key = model
    raw = token[::step]
    if not raw.endswith(suffix):
        return {"suffix_mismatch": True}
    raw = raw.removesuffix(suffix)
    out = ""
    while raw:
        for letter, code in key.items():
            if raw.startswith(code):
                raw = raw[len(code):]
                out += letter
                break
        else:
            break
    return {"read": out, "unread": raw}


def withhold(inputs, omit):
    return [{"model": model, "prediction": {i: decode(s, model)
             for i, s in zip(panels, inputs) if i in omit}}
            for model in models(inputs, targets, omit)]


def alternatives(token):
    if not token:
        yield ""
        return
    for code, values in table["rules"].items():
        if token.startswith(code) and (token == code or code not in table["word_final_only"]):
            for value, rest in product(values, alternatives(token[len(code):])):
                yield value + rest


results = []
for inputs in product(*variants):
    common = set.intersection(*(set(v[s]) for v, s in zip(variants, inputs)))
    fits = [{"assignment": seq, "models": found} for seq in permutations(targets)
            if (found := list(models(inputs, seq)))]
    omissions = {i: withhold(inputs, i) for i in panels}
    if list(models(inputs, targets)):
        omissions.update({group: withhold(inputs, group) for group in ("CD", "DE", "CDE")})
    outputs = [sorted(set(alternatives(s))) for s in inputs]
    tuples = list(product(*outputs))
    strict = [seq for seq in tuples if list(models(inputs, seq))]
    results.append(dict(inputs=inputs, shared_witness_codes=sorted(common),
                        compatible_permutations=fits, omissions=omissions,
                        table_outputs=outputs, table_tuples=len(tuples),
                        table_includes_figure=targets in tuples,
                        table_tuples_also_fitting_strict_rule=strict))
    print(*inputs, sorted(common), "permutations", len(fits), "table", len(tuples),
          "also strict", strict, "models after omissions", {i: len(o) for i, o in omissions.items()})
(here / "results.json").write_text(json.dumps(
    dict(figure=names, witnesses=variants, scenarios=results), indent=2) + "\n")

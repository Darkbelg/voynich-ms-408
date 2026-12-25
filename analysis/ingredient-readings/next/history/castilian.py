"""Screen GOR for places to inspect. Never generate packets or a role key."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re
import runpy
import sys


edition = runpy.run_path(str(Path(__file__).resolve().parents[2] / "3/source.py"))
text = edition["text"]  # one-based, HTML layout removed and entities decoded
assert sha256(edition["src"].read_bytes()).hexdigest() == (
    "faeb375401740473e53df38b120fae4d62b45041988a3ca46a92d7fff6d0b035"
)
if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        a, b = map(int, arg.split("-"))
        if not 1 <= a <= b < len(text):
            raise SystemExit("Supply inclusive ranges, e.g. 22745-22772")
        for n in range(a, b + 1):
            print(n, text[n])
    raise SystemExit


heads = [n for n, line in enumerate(text)
         if re.match(r"^\{RUB\. .*Capitulo ", re.sub(r"[<>-]", "", line), re.I)]
assert text[40300].startswith("{RUB. Gracias")
worked = {18344, 19821, 28485, 28743, 32118}
# One earlier source line per chapter hit. Includes headings and single search
# results. See castilian.md for scope. Keep private session records out of the repo.
prior = {
    1775, 2067, 4261, 7911, 8328, 9030, 10218, 11107, 11826, 12093, 12954,
    13890, 15270, 15599, 16899, 17553, 17705, 17925, 18008, 18047, 18093,
    18154, 18184, 18466, 18964, 18969, 19243, 19257, 19479, 19663, 19904,
    23175, 24898, 25284, 25407, 25650, 26693, 27864, 28027, 28485, 28969,
    29788, 31179, 32016, 32178, 32510, 32989, 33487, 33842, 34144, 35493,
    35548, 35884, 36449, 37385, 37847, 38120, 39318, 39547, 40141,
}
parts = {"foja", "flor", "simiente", "corteza", "rayz", "grano", "rama", "nuez"}
products = {"agua", "azeyte", "çumo", "leche", "vino", "farina"}
forms = {word: word for word in products}
for part in parts:
    plural = {"flor": "flores", "rayz": "rayzes", "nuez": "nuezes"}.get(part, part + "s")
    forms[part] = forms[plural] = part
material = re.compile(
    r"\b(" + "|".join(sorted(forms)) + r") del? (?:la |las |los )?([a-zñç]+)\b"
)
action = re.compile(
    r"\b(?:sea todo (?:buelto|molido|confacionado|cozido|fecho poluos)"
    r"|sea (?:confacionado|colado)|sean (?:molidos|cozidas|majadas)|fagase decocion|cuezan)\b"
)


def screen(a, b):
    chars = []
    loc = []
    for i in range(a, b):
        phrase = re.sub(r"[<>-]", "", text[i].lower()) + ("" if text[i].endswith("-") else " ")
        chars.append(phrase)
        loc.extend([i] * len(phrase))
    span = "".join(chars)
    names = defaultdict(set)
    for m in material.finditer(span):
        names[m[2]].add(forms[m[1]])
    actions = defaultdict(list)
    for m in action.finditer(span):
        actions[m[0]].append(loc[m.start()])
    return (
        [k for k, v in names.items() if len(v & parts) >= 2],
        [k for k, v in names.items() if len(v) >= 2 and v & parts],
        [k for k, v in actions.items() if v[-1] - v[0] >= 3],
    )


hits = {}
seen = set()
for start, stop in zip(heads, heads[1:] + [40301]):
    hits[start] = screen(start, stop)
    if any(start <= n < stop for n in prior):
        seen.add(start)
assert worked <= seen and len(seen) == len(prior)
print("omission\tchapters\ttwo parts\tpart + other head\toperation\tboth last two\teither")
for tag, omit in [("none", set()), ("worked", worked), ("earlier hits", seen)]:
    rows = [v for k, v in hits.items() if k not in omit]
    print(tag, len(rows), *(sum(bool(r[i]) for r in rows) for i in range(3)),
          sum(bool(m and o) for _, m, o in rows), sum(bool(m or o) for _, m, o in rows), sep="\t")
print("first line\tearlier hit\ttwo parts\tpart + other head\toperation")
for k, values in hits.items():
    if any(values):
        print(k, int(k in seen), *(", ".join(v) for v in values), sep="\t")

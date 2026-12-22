"""One dossier per claim with everything this review found about it. dossiers/<id>.md. Usage: dossier.py [ids...]"""
import csv, glob, re, sys, collections
from pathlib import Path
A = Path(__file__).resolve().parents[1]; rd = lambda p: list(csv.DictReader(open(A / p), delimiter='\t', quoting=csv.QUOTE_NONE))
C = {r['id']: r for r in rd('design/claims.tsv')}; D = A / 'dossiers'; D.mkdir(exist_ok=True); out = collections.defaultdict(list)
def ids(s): return set(re.findall(r'\b(?:[A-Z]\d{3}|P\d\d-[HF]\d{3}|P-[A-Z]+\d+|[A-Z]-[A-Z]?\d+)\b', s or '')) & set(C)
def add(i, head, text): out[i].append(f'**{head}**\n{text}')
def tsv(r, skip=()): return '\n'.join(f'- {k}: {v}' for k, v in r.items() if v and k not in skip)
for r in rd('results/plant-verdicts.tsv'): add(r['claim'], 'Line-up of labelled pictures (points both readers gave the claimed panel out of 100; rank of the claimed name among about 136 plants by coded features)', tsv(r))
for r in rd('results/plant-necessary.tsv'): add(r['claim'], 'Necessary feature that both describers saw contradicted', tsv(r))
for r in rd('results/pair-verdicts.tsv'):
    for i in ids(r['claim']) | ({r['claim']} & set(C)): add(i, 'Matching trial', tsv(r))
for f in ('answers', 'catches'):
    for r in rd(f'results/{f}.tsv'):
        if f == 'catches': continue
        for i in ids(r['claims']): add(i, f'Question {r["qid"]} (set {r["set"]}, scan {r["scan"]}, view {r["view"]}, marks {r["marks"]})', '\n'.join([f'- question: {r["question"]}', f'- speaks for the claim: {r["answer_if_claim"]}', f'- speaks for the rival: {r["answer_if_rival"]}', f'- reader a ({r["a_sure"]}): {r["a"]} — {r["a_note"]}', f'- reader b ({r["b_sure"]}): {r["b"]} — {r["b_note"]}', f'- key note: {r["comment"]}']))
for s in ('objects', 'place1', 'place2', 'counts', 'extra', 'pairs'):
    for r in rd(f'design/questions/{s}-final.tsv'):
        if s == 'pairs' and 'claims' not in r: continue
        if r.get('kind') in ('none', 'rule') or (r.get('question') or '').strip() in ('', '-', 'none'):
            for i in ids(r.get('claim')) | ids(r.get('claims')): add(i, f'Note of the question writer ({s} {r.get("qid")})', '- ' + (r.get('comment') or r.get('question') or ''))
fn = rd('design/questions/functions-final.tsv')
for r in fn:
    for i in ids(' '.join(v for v in r.values() if v)): add(i, 'Function rule written before the readings', tsv(r))
for r in rd('results/vq.tsv'):
    for i in ids(r['claim_or_kind']): add(i, f'Object sheet {r["id"]} (design/VQ.md explains the codes; reader a / reader b)', tsv(r, ('set', 'claim_or_kind')))
for r in rd('results/plant-b.tsv'): add(r['claim'], 'Rank of the name by coded features and contradicted necessary features (no picture line-up was run for this claim)', tsv(r))
for w in 'ab':
    for p in sorted(glob.glob(str(A / f'results/names/{w}-*.tsv'))):
        for r in csv.DictReader(open(p), delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['id'] in C: add(r['id'], f'Name worker {w}', tsv(r, ('id',)))
for p in sorted(glob.glob(str(A / 'results/passages/*.md'))):
    t = open(p).read(); parts = re.split(r'(?m)^(?=#{1,4} )', t)
    for x in parts:
        for i in ids(x.split('\n', 1)[0]): add(i, f'Passage worker {Path(p).stem}', x.strip())
for p in sorted(glob.glob(str(A / 'results/passages/*.md')) + glob.glob(str(A / 'results/commonness/*.md')) + [str(A / 'results/dating.md'), str(A / 'results/own-look/plants.md')]):
    for i in ids(open(p).read()): add(i, 'Also mentioned in', '- ' + str(Path(p).relative_to(A)))
for i in ('S026', 'S034', 'S037'): add(i, 'Order test', '- results/order.tsv; no book reaches p .0025, lowest .067 (clm28531); expected shared pairs 0 to 0.3, so little power')
want = sys.argv[1:] or [i for i in C if C[i]['tier'] in 'AB']; n = collections.Counter()
for i in want:
    r = C[i]; b = out.get(i, []); n[r['type'], r['tier'], 'with findings' if b else 'without']+= 1
    (D / f'{i}.md').write_text(f'# {i} (tier {r["tier"]})\n\n' + tsv(r, ('id', 'tier')) + '\n\n' + '\n\n'.join(b) + '\n')
if __name__ == '__main__':
    for k, v in sorted(n.items()): print(*k, v)

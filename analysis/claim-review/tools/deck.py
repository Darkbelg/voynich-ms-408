"""Choose the labelled medieval picture deck. Seeded; written fields only. Output design/deck.tsv (key, never shown to describers)."""
import csv, random, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from genera import load, ROOT
from pool import FAMILY, cited, W
from strict_pool import strict, DROP
A = ROOT / 'analysis/claim-review'
RIVALS = '''Solanum;Hieracium Pilosella;Saponaria;Gentiana;Muscari;Tussilago;Aconitum;Smilax;Aster;Tragopogon;Thymus;Anagallis Lysimachia;Cynoglossum;Aloe;Vicia;Doronicum;Scabiosa Knautia;Galium;Nepeta;Ajuga;Alchemilla;Ranunculus;Tanacetum;Onobrychis;Eruca;Asplenium;Convallaria;Sambucus;Chelidonium;Althaea;Arum;Allium;Juniperus;Mandragora;Taraxacum;Iris;Fagus;Physalis;Aristolochia;Salvia;Ruta;Trifolium;Agrimonia;Betonica Stachys;Marrubium;Origanum;Verbascum;Helleborus;Euphorbia;Foeniculum;Chamaemelum Matricaria Anthemis;Valeriana;Malva;Hypericum;Delphinium;Lactuca;Cichorium;Rosa;Cucumis;Crocus;Asphodelus;Polygonum;Senecio;Scrophularia;Satureja;Rosmarinus;Melissa;Parietaria;Portulaca;Atriplex;Sedum;Umbilicus;Equisetum;Violet=Viola'''.split(';')
CITED_ONLY = {9: 'auslasser-200r', 20: 'auslasser-165r', 37: 'auslasser-199r', 47: 'auslasser-193r', 61: 'auslasser-117r'}
BW = ('clm28531', 'baselkii11', 'ham407')            # black-and-white plates
def poor(p): return p['book'] in BW or '-w3-' in p['id'] or '-w4-' in p['id'] or '-w2-' in p['id'] or 'uncolour' in p['note'].lower()
if __name__ == '__main__':
    rng = random.Random(20261221); ctl = {r['picture'] if 'picture' in r else r['id']: r for r in []}
    rows, seen = [], set()
    def pick(name, no, fams, want, per):
        order = sorted(fams); rng.shuffle(order); got = []
        for rnd in range(per):
            for f in order:
                ps = [p for p in fams[f] if p['id'] not in seen]; ps.sort(key=lambda p: p['id']); rng.shuffle(ps); ps.sort(key=poor)
                if ps and len(got) < want: seen.add(ps[0]['id']); got.append((no, name, f, ps[0], 'fresh'))
        rows.extend(got)
    S = strict(); byid = {p['id']: p for p in load()}
    for n, (name, d, used) in S.items():
        if n == 72: name = 'Bugloss group'; d = {f: [p for p in ps if 'orag' not in (p['label'] + p['common']).lower()] for f, ps in d.items()}
        pick(name, n, d, 6 if len(d) > 2 else 4, 1 if len(d) > 4 else 2)
        if n in CITED_ONLY: rows.append((n, name, FAMILY[byid[CITED_ONLY[n]]['book']], byid[CITED_ONLY[n]], 'cited'))
    c = cited()
    for i, g in enumerate(RIVALS):
        name, g = g.split('=') if '=' in g else (g.split()[0], g); s = set(g.split()); d = defaultdict(list)
        for p in load():
            if not p['image'] or p['status'] in ('missing', 'group', 'uncertain') or p['id'] in c or p['id'] in DROP or p['book'] in ('tacuinum', 'tacuinum-paris', 'tacuinum-rome', 'tacuinum-liege', 'chigi', 'chigi158', 'chigi159'): continue
            if p['genera'] & s and not p['genera'] - s: d[FAMILY.get(p['book'], p['book'])].append(p)
        if name == 'Violet': d = {f: [p for p in ps if p['id'] != 'cotton-132-02'] for f, ps in d.items()}
        pick(name, 101 + i, d, 3, 1)
    rng.shuffle(rows)
    with open(A / 'design/deck.tsv', 'w') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow('id name_no name family picture book label common taxon note box image fresh'.split())
        for i, (n, name, fam, p, fr) in enumerate(rows, 1): w.writerow([f'R{i:03d}', n, name, fam, p['id'], p['book'], p['label'], p['common'], p['taxon'], p['note'], p['box'], p['image'], fr])
    k = defaultdict(set)
    for n, name, fam, p, fr in rows: k[n].add(fam)
    print(len(rows), 'pictures', len(k), 'names; names with 2+ families', sum(len(v) > 1 for v in k.values()), '; black-and-white', sum(poor(r[3]) for r in rows))
    print('per family', {f: sum(r[2] == f for r in rows) for f in sorted({r[2] for r in rows})})

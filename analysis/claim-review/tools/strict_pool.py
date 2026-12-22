"""Labelled pictures that fit each claim at the rank the claim states. Decided from written catalogue fields only, before any MS 408 photograph was opened.
KEEP lists what a name may use when the catalogue pool is broader than the claim. DROP gives a reason per picture. Tacuinum pictures are scenes with people and are left out."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pool import pool, W, FAMILY, ROOT
KEEP = {4: 'cotton-132-02', 10: 'jac-0159 nap-0089 m652-0143 jac-0368', 15: 'm873-086-01 rome-217-m well626-208-01 well336-102',
 18: 'belluno-024-03 belluno-045-01 cotton-100-01 m873-128-01 well626-353-01 auslasser-142r jac-0335 nap-0373 m652-0319 m652-0330 well336-100',
 21: 'm873-074-02 marciana-0117', 23: 'belluno-102-01 florence-0148-01 pavia-0128-01 marciana-0909 rome-075-r well626-078-01 well336-049',
 25: 'belluno-111-01 cotton-107-01 m873-144-01 rome-414-m well626-415-01 marciana-0653', 35: 'marciana-0625',
 36: 'pavia-0183-01 m652-0317 rome-405-r well336-108', 39: 'cotton-106-02 florence-0214-01 pavia-0057-01 pavia-0198-01 m873-077-02 rome-190-m well626-182-01 marciana-0757 m652-0092',
 41: 'cotton-108-01 jac-0396 nap-0408 m652-0423', 45: 'belluno-191-01 cotton-139-01 rome-558-m well626-510-01 marciana-0407 jac-0091 m652-0066', 47: '',
 48: 'cotton-085-02 marciana-0563 pavia-0116-01 rome-151-m well626-159-01 well336-014 m652-0312',
 49: 'cotton-143-01 plut7316-057v-01 kassel10-w3-038 vienna93-w3-039 rome-096-m egerton747-w3-040 well626-114-01 marciana-0103 jac-0321 nap-0009 nap-0318 nap-0368 m652-0328 m652-0417 clm28531-w3-041 belluno-101-03 well336-080',
 55: 'egerton747-012r-03 rome-009-l well626-060-01 cotton-072-02 jac-0208 well336-146', 58: 'm873-096-01 rome-242-m rome-432-m m652-0439',
 63: 'belluno-095-01 cotton-097-02 well626-400-01 auslasser-114r jac-0276 nap-0219 m652-0270 well336-145',
 65: 'm873-171-02 well626-491-01 nap-0274 m652-0280 clm28531-w4-003a onb2277-w4-004b', 67: 'm873-105-01 marciana-0557 well336-035',
 70: 'belluno-077-03 cotton-102-02 cotton-118-02 plut7316-115r-01 m873-121-02 rome-331-m rome-332-m well626-319-01 well626-320-01 well626-321-01 marciana-0495 marciana-0503 jac-0122 jac-0125 nap-0165 nap-0166 m652-0113 m652-0114 well336-055 auslasser-259r'}
DROP = {'m873-147-03': 'PALMA CHRISTI: label names an orchid, catalogue says castor', 'carrara-025-03': 'position of the picture inferred; entry is trefoil', 'well626-104-01': 'centaurea normally means centaury',
 'well626-275-01': 'bare root only', 'm652-0359': 'catalogued as a fritillary', 'belluno-042-01': 'label doubtful', 'belluno-042-02': 'label doubtful', 'rome-378-r': 'palma christi is ambiguous',
 'chigi158-fig019-02': 'sketch', 'vienna93-fig039-01': 'scene', 'vienna93-fig039-02': 'later sketch', 'plut7341-w3-093': 'scene with Chiron', 'vienna93-fig027-01': 'scene', 'plut7316-030r-01': 'bunch in a hand',
 'nap-0362': 'scammony', 'm652-0354': 'scammony', 'm873-059-02': 'oak entwined with a vine', 'ma592-074r': 'modern reading differs', 'belluno-025-01': 'uncoloured sketch'}
def strict():
    out = {}
    for n, (name, fresh, used) in pool().items():
        keep = set(KEEP[n].split()) if n in KEEP else None; d = {}
        for f, ps in fresh.items():
            q = [p for p in ps if p['book'] not in ('tacuinum', 'chigi') and p['id'] not in DROP and (keep is None or p['id'] in keep)]
            if q: d[f] = q
        if keep: assert keep <= {p['id'] for ps in fresh.values() for p in ps}, (n, keep - {p['id'] for ps in fresh.values() for p in ps})
        out[n] = (name, d, used)
    return out
if __name__ == '__main__':
    S = strict(); rows = []
    for n, (name, d, used) in S.items():
        print(f"{n:3} {name:24} families {len(d)}  pictures {sum(map(len, d.values())):3}  " + ', '.join(f"{k}:{len(v)}" for k, v in d.items()))
        for f, ps in d.items():
            for p in ps: rows.append((n, name, f, p['id'], p['label'], p['common'], p['taxon']))
    with open(ROOT / 'analysis/claim-review/design/strict-pool.tsv', 'w') as f:
        c = csv.writer(f, delimiter='\t', lineterminator='\n'); c.writerow('name_no name family picture label common taxon'.split()); c.writerows(rows)
    c = [len(d) for _, d, _ in S.values()]
    print('no fresh picture', c.count(0), '| one family', c.count(1), '| two or more', sum(x > 1 for x in c), '| pictures', len(rows))

"""Check a description file. python3 check_gq.py FILE.tsv ID ID ...  Every listed id must have one valid row."""
import csv, sys
V = dict(zip('root stem leaf flower fruit'.split(), ['y n'] * 5)); V |= {'show': 'whole above under organ pieces notplant', 'rootform': 'tap many tuft horiz round lumps fork', 'stems': '0 1 2 3 6', 'join': 'plain line step cut scales',
 'runner': 'none plantlet ext', 'habit': 'unb upper lower fork basal wind', 'branch': 'none opp alt ring repeat irr', 'surface': 'plain hair thorn joint', 'where': 'base stem both top', 'insert': 'opp alt ring mixed unclear',
 'attach': 'stalk sessile clasp centre mixed', 'divide': 'undiv lob cut f3 f4 f5 f6 f8 r3 r7 r8 fine two', 'ringend': 'on end', 'outline': 'thread narrow oval round heart arrow wedge', 'margin': 'smooth fine coarse scallop spine',
 'veins': 'none mid par side rad', 'change': 'same smaller differ', 'pos': 'one ends cluster spike axil basal side', 'count': '1 3 7 20 21', 'form': 'petals rays tube ball brush lip dots cup', 'petals': '3 4 5 6 7 8', 'under': 'none teeth tiles collar ball',
 'form2': 'none round crown pod spiny rib bunch', 'climb': 'none tendril wind hook', 'marks': 'none one dots band', 'extra': 'none animal face vessel'}
COLS = ['id'] + list(V) + ['crootleaf', 'name', 'note']
def rows(f):
    L = [l.rstrip('\n').split('\t') for l in open(f) if l.strip()]
    return [dict(zip(COLS, l)) for l in L if l[0] != 'id'], [l for l in L if len(l) != len(COLS)]
if __name__ == '__main__':
    R, bad = rows(sys.argv[1]); err = [f'{l[0]}: {len(l)} columns, need {len(COLS)}' for l in bad]
    for r in R:
        for c, v in V.items():
            x = r.get(c, '').rstrip('?')
            if x not in v.split() + ['h', 'x']: err.append(f"{r['id']}: {c}={r.get(c)!r} is not one of {v} h x")
    have = [r['id'] for r in R]; want = sys.argv[2:]
    err += [f'missing {w}' for w in want if w not in have] + [f'twice {h}' for h in set(have) if have.count(h) > 1] + [f'not asked for {h}' for h in have if want and h not in want]
    print('\n'.join(err[:40]) if err else f'OK {len(R)} rows'); sys.exit(bool(err))

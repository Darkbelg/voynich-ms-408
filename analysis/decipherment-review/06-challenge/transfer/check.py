"""Read only the preselected development records. No archived code imported."""
from pathlib import Path
import csv
import itertools
import re
from collections import Counter

here = Path(__file__).resolve().parent
bands = list(csv.DictReader((here / '../../05-strategies/bands.csv').open()))
sides = ['upper', 'lower']

def loci(b, field):
    first, last = map(int, b[field].split('-'))
    return [(b['panel'], n) for n in range(first, last+1)]

def load(edition):
    desired = {key for b in bands for field in sides + ['labels'] for key in loci(b, field)}
    result = {}
    with (here / '../../../../handoff/sources' / (edition + '-n.txt')).open(encoding='latin-1') as f:
        for i, line in enumerate(f, 1):
            m = re.match(r'^<(f\w+)\.(\d+),[^>]+>\s+', line)
            if m:
                key = (m[1], int(m[2]))
                if key in desired:
                    assert key not in result
                    source = line[m.end():].strip()
                    s = re.sub(r'^(<%>|<!\d+b?>)|<\$>$', '', source)
                    s = re.sub(r'<[^>]+>|\[[^]]+\]|\{[^}]+\}', '|', s)
                    result[key] = (i, source, re.sub('[^a-z.,]', '|', s))
    assert set(result) == desired
    return result

def matches(label, line, mode):
    if not re.fullmatch('[a-z]+(?:[.,][a-z]+)*', label):
        return False
    label, line = label.replace(',', '.'), line.replace(',', '.')
    if mode == 'cuts':
        return label == line or line.endswith('.' + label)
    if mode == 'joined':
        return line.replace('.', '').endswith(label.replace('.', ''))
    raise ValueError(mode)

def matrix(data, mode, side):
    return [[[(lab, p) for lab in loci(donor, 'labels') for p in loci(target, side)
              if matches(data[lab][2], data[p][2], mode)]
             for donor in bands] for target in bands]

def hits(mat, order):
    return [pair for i, donor in enumerate(order) for pair in mat[i][donor]]

def ref(key):
    return '%s.%d' % key

def classify(label, line, mode):
    if '|' in label:
        return 'blocked'
    if matches(label, line, mode):
        return 'end'
    label, line = label.replace(',', '.'), line.replace(',', '.')
    if mode == 'joined':
        inside = label.replace('.', '') in line.replace('.', '')
    else:
        inside = ('.' + label + '.') in ('.' + line + '.')
    return 'inside' if inside else 'none'

def controls():
    for label, line, cuts, joined in [
        ('chey,s', 'a.chey.s', True, True),
        ('chey.s', 'a.cheys', False, True),
        ('cheys', 'a.chey,s', False, True),
        ('cheys', 'a|bcheys', False, True),
        ('cheys', 'a.chey|s', False, False),
        ('cheys', 'a.cheys|', False, False),
        ('cheys', 'a.cheys.o', False, False),
        ('ch|ys', 'a.cheys', False, False),
        ('cheys', 'cheys', True, True),
    ]:
        assert matches(label, line, 'cuts') == cuts
        assert matches(label, line, 'joined') == joined

def main():
    controls()
    print("Nine synthetic pairs passed both modes.")
    with (here/'trials.csv').open('w', newline='') as out:
        w = csv.writer(out)
        w.writerow(['edition','row','label','file_line_label','raw_label','side','line','file_line_prose','raw_prose','cuts','joined','prose_has_barrier'])
        for edition in ('ZL3b','IT2a'):
            data = load(edition)
            print('\n' + edition)
            for i, b in enumerate(bands, 1):
                for lab in loci(b, 'labels'):
                    il, raw, label = data[lab]
                    if '|' in label:
                        print('blocked', ref(lab), raw)
                    for side in sides:
                        for p in loci(b, side):
                            ip, prose, line = data[p]
                            codes = [classify(label, line, mode) for mode in ('cuts','joined')]
                            w.writerow([edition,i,ref(lab),il,raw,side,ref(p),ip,prose,*codes,'|' in line])
                            if any(x in ('inside','end') for x in codes):
                                print(ref(lab),side,ref(p),*codes)
            for mode, side in itertools.product(('cuts', 'joined'), sides):
                mat = matrix(data, mode, side)
                n = len(bands)
                print(mode, side)
                for i, row in enumerate(mat, 1):
                    for j, cell in enumerate(row, 1):
                        for lab, p in cell:
                            print(' donor',j,'target',i,ref(lab),data[lab][0],ref(p),data[p][0])
                print(' cyclic:',[len(hits(mat,[(i+s)%n for i in range(n)])) for s in range(n)])
                print(' permutations:',sorted(Counter(len(hits(mat,order)) for order in itertools.permutations(range(n))).items()))
                comp = range(1,n)
                print(' comparison-only permutations:',sorted(Counter(
                    sum(len(mat[i][j]) for i,j in zip(comp, order))
                    for order in itertools.permutations(comp)).items()))
            # Inject each eligible comparison caption once on its own row.
            tests = 0
            for b in bands[1:]:
                line = data[loci(b, 'lower')[0]][2]
                for lab in loci(b, 'labels'):
                    q = data[lab][2]
                    if '|' in q:
                        continue
                    direct = line+'.'+q
                    split = line+'.'+q[0]+'.'+q[1:]
                    assert all(matches(q,direct,m) for m in ['cuts','joined'])
                    assert matches(q,split,'joined') and not matches(q,split,'cuts')
                    assert all(not matches(q,direct+'.z',m) for m in ['cuts','joined'])
                    tests += 1
            print(' Synthetic comparison suffix injections, extra cut and interior decoys passed:',tests)
            if edition == 'ZL3b':
                for choice in ['a','y']:
                    for field in sides:
                        assert not any(matches('otor'+choice, data[p][2], 'joined') for p in loci(bands[1], field))
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    for lab in loci(bands[5], 'labels'):
                        for mode in ('cuts','joined'):
                            if matches(data[lab][2],data[('f102v2',22)][2][:-1]+c,mode):
                                print('Hypothetical f102v2.22 final',c,ref(lab),mode)
            else:
                for side in sides:
                    assert not any(data[p][2].endswith('ddy') for p in loci(bands[5], side))

if __name__ == '__main__':
    main()

"""Reproduce the second-stage key for scans 159–206 with disjoint examples."""
import argparse
from hashlib import sha256
import sys

from make_queue import GUIDE, HERE, page_rows, read, save

sys.path.insert(0, str(GUIDE))
from plates import sheet

OUT = HERE / 'late-guide'
REPLACE = {169008002: 91001023, 185034050: 91002039, 200028014: 109008014,
           204019017: 119075001, 131351: 146021032}


def verify(write):
    examples = list(read(GUIDE / 'examples.tsv'))
    labels = {int(r['ink']): r['reading'] for r in read(HERE / 'decisions.tsv')}
    packets = [row for f in HERE.glob('f*/locations.tsv') for row in read(f)
               if int(row['file'][7:10]) >= 159]
    ids = {int(row['ink']) for row in packets}
    assert ids.intersection(int(r['ink']) for r in examples) == REPLACE.keys()
    for r in examples:
        if int(r['ink']) in REPLACE:
            ink = REPLACE[int(r['ink'])]
            scan = ink // 1000000
            mark = next(m for m in page_rows(scan) if m[0] == ink)
            assert r['plate'] == 'key' and r['code'] == labels[ink] and mark[4] == 0
            r.update(ink=str(ink), scan=str(scan))
            r.update(zip(('left','top','right','bottom'), map(str, mark[5:9])))
        l,t,u,b = (int(r[k]) for k in ('left','top','right','bottom'))
        zoom = min(3,196/(u-l),176/(b-t))
        # Check the whole crop plus a pixel for rounding on both edges.
        for loc in packets:
            if int(loc['file'][7:10]) != int(r['scan']):
                continue
            x,y,a,z = (int(loc[k]) for k in ('left','top','right','bottom'))
            assert (max(l+u-2*a,2*x-l-u) > 208/zoom+2 or
                    max(t+b-2*z,2*y-t-b) > 184/zoom+2), (r['ink'], loc['ink'])
    # One old group identifier is an answer to a target. Omit the whole
    # identifier column, retaining the descriptions and comparison prompts.
    definitions = [{k:v for k,v in row.items() if k != 'group'}
                   for row in read(GUIDE / 'definitions.tsv')]
    if write:
        OUT.mkdir(exist_ok=True)
        save(OUT / 'examples.tsv', examples)
        save(OUT / 'definitions.tsv', definitions)
        sheet([r for r in examples if r['plate'] == 'key'], OUT / 'key.png')
    assert examples == list(read(OUT / 'examples.tsv'))
    assert definitions == list(read(OUT / 'definitions.tsv'))
    files = [OUT / 'definitions.tsv', OUT / 'key.png', GUIDE / 'variants.png']
    digests = ''.join(f'{sha256(f.read_bytes()).hexdigest()}  {f.name}\n' for f in files)
    if write:
        (OUT / 'guide.sha256').write_text(digests)
    assert digests == (OUT / 'guide.sha256').read_text()
    print('Checked both keys against', len(ids), 'locations on scans 159–206.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    verify(parser.parse_args().write)

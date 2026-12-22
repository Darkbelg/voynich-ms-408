"""Extend the development catalogue after scoring, preserving the original index."""
import json
from build import HERE, add_controls, write_chunks
from catalogue import catalogue04
from retrieval import exchange, grids
from components import components
from boundaries import boundaries
from validation import combine_layout


def assemble():
    data = combine_layout()
    chunks = {s['scan']:dict(scan=s['scan']) for s in data['scans'] if s['split']=='reserve'}
    components(data,chunks,extension=True)
    add_controls(data,chunks)
    boundaries(data,chunks,extension=True)
    records = {o['id']:o for o in data['occurrences']}
    for r in data['exposures']:
        for key in r['combined_references']:
            if key not in records:
                raise ValueError('Invalid reference '+key)
    runs = [p for c in chunks.values() for r in c['boundaries'].values() for line in r['lines'] for p in line['body']]
    counts = (len(records),len(data['comparisons']),len(runs),sum('occlusion-risk' in p['flags'] for p in runs))
    if counts!=(2681,41,45737,522):
        raise ValueError(counts)
    print('Records, controls, additional runs, runs at risk',counts)
    # Reuse the frozen per-scan traces and guides. The combined files contain
    # their own historical prefixes. Never append a second copy of the panel.
    for s in data['scans']:
        if s['split']=='development':
            path = HERE/s['details']
            chunk = json.loads(path.read_text().split(' = ',1)[1].rstrip(';\n'))
            chunks[s['scan']] = {k:v for k,v in chunk.items() if k not in ('index','joins')}
    catalogue04(data,chunks,combined=True)
    exchange(data,chunks,combined=True)
    totals = (sum(len(c['index']) for c in chunks.values()),
              sum(s['retrieval']['losses']['ranked_pool'] for s in data['scans']))
    if totals!=(1075195,814730):
        raise ValueError(totals)
    print('All measurements and eligible targets',totals)
    # The development chunk files and grids stay untouched.
    for s in data['scans']:
        if s['split']=='development':
            del chunks[s['scan']]
    grids(data,chunks,combined=True)
    write_chunks(data,chunks)
    data['stage'] = 'All scans · visual comparisons'
    (HERE/'records.js').write_text('window.dictionary = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')


if __name__=='__main__':
    assemble()

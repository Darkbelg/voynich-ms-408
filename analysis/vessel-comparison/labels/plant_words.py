"""Cross-reference whole reading-book runs with the large-plant panels."""
import csv
from collections import defaultdict
from pathlib import Path
import plants
from occurrences import BOOK

HERE=Path(__file__).resolve().parent
A=HERE.parents[1]
CUR=A/'dictionary/10-review/visual/symbols/current'


def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def collect(matches, selected):
    panels={(r['scan'],r['panel']):r['folio'] for r in rows(A/'rescan/shared/panels.tsv') if r['section']=='H'}
    assert len(panels)==129
    herbal=defaultdict(list)
    for key,p in plants.pictures.items():
        if key.startswith('H'):
            herbal[p['folio']].append(key)
    assert set(herbal)==set(panels.values())
    words={r['word']:r for r in rows(CUR/'words.tsv')}
    by_ink={}
    for loc in rows(CUR/'locations.tsv'):
        if (loc['scan'],loc['panels']) in panels:
            by_ink[loc['ink']]=loc
    hits=defaultdict(list)
    for w,(mm,fixed,kinds) in matches.items():
        for scan,_,line,kind,ink,part,forms in kinds['whole']:
            loc=by_ink.get(str(ink))
            if not loc:
                continue
            t=words[loc['word']]
            assert t['scan']==str(scan)
            folio=panels.get((str(scan),loc['panels']))
            if not folio:
                continue
            hits[w].append(dict(vessel=selected[w]['vessel'],source=w,
                status='possible' if fixed<len(mm) else 'complete',known=fixed,length=len(mm),
                folio=folio,scan=scan,panel=loc['panels'],pictures=' '.join(herbal[folio]),
                kind=kind,line=line,run=t['word'],ink=t['ink'],box=t['box'],before=t['before'],
                after=t['after'],forms=forms,book=f'{BOOK}{scan}/{ink}/{part}'))
    with (HERE/'plant-words.tsv').open('w') as f:
        out=csv.DictWriter(f, fieldnames=next(iter(hits.values()))[0], delimiter='\t',lineterminator='\n')
        out.writeheader()
        for w in selected:
            out.writerows(hits[w])
    return hits


def section(v, main, hits, matches, photo):
    """Keep ambiguous sources, partial readings and the isolated V18 ending distinct."""
    vid=v['vessel']
    if not main:
        return '', ''
    art=[plants.pictures[plants.pairs[f][0]]['folio'] for f in v['drawings'].split() if f in plants.pairs]
    found=[t for w in main for t in hits[w]]
    if not found:
        text='No whole match on a plant page.'
        if all(matches[w][1]==0 for w in main):
            text='No resolved signs to compare with plant pages.'
        elif any(matches[w][1]<len(matches[w][0]) for w in main):
            text='No whole run on a plant page fits the known signs.'
        return '',f'<div class="plantzero">{text}</div>'
    possible=all(t['status']=='possible' for t in found)
    mode='endplant' if vid=='V18' else 'maybeplant' if possible else 'textplant'
    title={'textplant':'Plant pages','maybeplant':'Possible matches on plant pages','endplant':'Ending alone on plant pages'}[mode]
    count=len(set(t['folio'] for t in found))
    body=[f'<details class="wordplants" id="words-{vid}"><summary>{title} · {len(found)} on {count} '
          +('folio' if count==1 else 'folios')+'</summary>']
    if possible and vid!='V22':
        body.append('<p>Only the known signs agree. Every question mark allows any one sign.</p>')
    if vid=='V44':
        body.append('<p>Three passages have clear gaps on both sides. Compare the upper left tip on f48r and f87r. The ink on f65v is faint. None of these eight folios is the first picture choice for F234–238.</p>')
    if vid=='V22':
        body.append('<p>All seven groups fit the working reading. The closest root comparison for f51r is beside V20, so the shared text alone cannot identify the plant.</p>')
    if vid=='V18':
        body.append('<p>The six opening signs have no match here. These are repeats of the last group alone, G13 with one slant.</p>')
    if vid=='V13':
        body.append('<p>Upper line only. The final G13 has zero separate slants. Both spaces on f5r are uncertain.</p>')
    if art:
        body.append('<p>Reviewed picture comparison · '+', '.join(art)+'.</p>')
    if vid=='V41':
        body.append('<p>Only one or two positions per line are resolved. These are weak candidates.</p>')
    def firm(t):
        return t['before'] in ('clear','start') and t['after'] in ('clear','end')
    body.append('<div class="plantlist">')
    for t in sorted(found,key=lambda r:not firm(r)):
        folio=t['folio']
        ref=f'{folio} · {t["kind"]} {t["line"]}'
        note='Clear gaps' if t['before']==t['after']=='clear' else 'Firm edges' if firm(t) else 'Uncertain spacing'
        if len(main)>1:
            note=f'Run {main.index(t["source"])+1} · '+note
        if possible and vid!='V22':
            note+=f' · {t["known"]}/{t["length"]} known'
        if folio in art:
            note+=' · picture comparison'
        url=t['book']
        link=f'<a target="_blank" rel="noopener" href="{url}" title="{t["forms"]}">{ref}</a>'
        if mode=='textplant' or (possible and t['known']>=3):
            x,y,r,b=map(int,t['box'].split())
            ink=photo(str(t['scan']),[max(x-21,0),max(y-9,0),r+21,b+10],ref,'snippet')
            tiles=''.join(plants.tile(h) for h in t['pictures'].split())
            body.append(f'<div class="passage"><div class="plants">{tiles}</div><div>{link}{ink}<small>{note}</small></div></div>')
        else:
            body.append(f'<p>{link}<br><small>{note}</small></p>')
    body.append('</div></details>')
    return ' '+mode,''.join(body)

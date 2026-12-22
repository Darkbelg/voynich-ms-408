"""Descriptive follow-up after the reserved test, without changing its scores."""
from collections import Counter, defaultdict
from test_wrap import HERE, RESERVE, cuts, json, readable, site_info, table


def windows(pages,reserved):
    for pg in pages:
        if (pg['scan'] in RESERVE) != reserved:
            continue
        for row,kind,ctx in cuts(pg):
            if (kind in ('wrap','join') if reserved else kind in ('clear','possible','unmarked')):
                if all(site and readable(site) for site in ctx):
                    key = tuple(tuple(m[1] for m in g) for g in ctx)
                    yield key,pg,row,kind,ctx


def main():
    pages = json.loads((HERE/'../../readings.js').read_text()[17:-2])['pages']
    targets = list(windows(pages,True))
    selected = {t[0] for t in targets}
    counts = defaultdict(Counter)
    examples = {}
    for key,pg,row,kind,ctx in windows(pages,False):
        if key in selected:
            counts[key][kind] += 1
            examples.setdefault(key,[pg['scan'],pg['label'],row,kind,*site_info(ctx[1][-1]),
                                     *site_info(ctx[2][0]),pg['source'],pg['yale']])
    rows = []
    for key,pg,row,kind,ctx in targets:
        rows.append([pg['scan'],row,kind,*(g[0][0] for g in ctx),
                     *(counts[key][k] for k in ('clear','possible','unmarked')),
                     *examples.get(key,['']*12)])
    table(HERE/'followup.tsv',['scan','row','kind','outer_left','left','right','outer_right',
         'clear','possible','unmarked','example_scan','folio','row_example','gap','left_ink',
         'left_part','left_box','right_ink','right_part','right_box','file','original'],rows)


if __name__=='__main__':
    main()

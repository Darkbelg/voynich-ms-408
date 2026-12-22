from assemble import *
def extent():
 p=read('provenance.csv')
 d=read('coverage.csv')
 rr=read('row-register.csv')
 ss=read('support-totals.csv')
 scope=Counter(t['scope'] for t in p)
 gaps=sum(t['gap_basis']=='visual estimate' for t in p)
 conservative=sum(t['scope']=='intervening' and not any(t[k] for k in ['v1_intersecting_envelopes','exception','reading_limit']) for t in p)
 counts={k:sum(int(r[k]) for r in d if r['scope']=='dense') for k in d[0] if k.endswith(('_rows','_spans'))}
 assert counts['paired_rows']==counts['target_rows']==763
 x={k:sum(int(r[k]) for r in ss) for k in ss[0] if k.endswith('_px')}
 diff=[f"{t['scan']}/{t['row']}" for t in rr if 'different extents' in t['action']]
 assert not any(t['paired_x_px']=='0' for t in ss)
 assert not x['vertically_disjoint_x_px']
 return f"""Both readers reached all **763 target rows** across 19 faces. Each of these rows has some common window coverage. No intervening whole row in this register remains single or unattempted. The register includes {counts['seam_rows']} rows around the earlier middle samples. The other {763-counts['seam_rows']} are outside that seam. The first six and final two on each face are excluded from those counts. The ten readers finished without a replacement.

There are **{len(p):,} records** in the export. Of these, {scope['intervening']:,} describe intervening runs outside the middle seam, {scope['middle seam']:,} are on that seam, {scope['prior boundary']} cover additional boundary overlaps and {scope['separate']} are separate marks or other observations. The conservative filter below retains {conservative:,} records. In all, {gaps:,} records carry reader gap estimates. The remaining {len(p)-gaps:,} gap fields are unmeasured.

Across the target row envelopes, the summed horizontal projections are {x['paired_x_px']:,} pixels with both windows, {x['a_only_x_px']+x['b_only_x_px']:,} with one and {x['neither_x_px']:,} between recorded windows with neither. These are widths added across different rows. They include differences in padding and spacing. They cannot establish how much ink was missed. The two longest interior intervals with no window are on 191, x2012–2173 at row 32 and x2070–2187 at 33, near the pale circular loss. {len(diff)} rows have end differences over 130 pixels. Revisit {', '.join(diff)} (scan/row) first. Exact endpoints and reader IDs are in the [register](row-register.csv)."""
if __name__=='__main__':print(extent())

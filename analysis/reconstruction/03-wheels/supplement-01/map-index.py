from prepare import *
with (work/'maps.md').open('w') as f:
    print('''# Spatial coverage by panel

Open a map to locate observations. Green marks where the two supplement readers’ boxes overlap. Cyan shows the odd-numbered reader alone in this supplement and orange shows the even-numbered reader alone. Grey-violet marks a previous box with no new box over it. The original shows through in unboxed areas. New colors take priority over old ones. An orange or cyan portion can already have been covered by the other reader in version 1. Thin strips often reflect slightly different bounding estimates.

The maps use [native source pixels](sources.md) with a reduced colored overlay and are for navigation only. [Exact rectangular partitions](regions.tsv) retain the old and new states separately. [Panel totals](paired-coverage.csv) · [Map generation](lead/maps.py). All coordinates are on the original scan, even for foldouts.

Scan | Panel | Map | Original x interval | Readers
---|---|---|---|---''',file=f)
    for p,r in zip(navigation,read('paired-coverage.csv')):
        s,n=p['scan'],p['panel']
        assert s==r['scan'] and n==r['panel']
        path=f'lead/{s}-{n}.jpg'
        assert (work/path).is_file()
        print(f"{s} | {n} | [Open]({path}) | {p['left']}–{p['right']} | {r['a']} and {r['b']}",file=f)

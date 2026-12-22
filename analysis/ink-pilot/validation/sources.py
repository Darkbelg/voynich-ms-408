from pathlib import Path
import csv
rows=list(csv.DictReader(open('../reserve.csv')))
with open('sources.md','w') as f:
    print('''# Original images and viewing files

Yale University Library, Beinecke MS 408. [Catalogue](https://collections.library.yale.edu/catalog/2002046) · [local index](../../../index.csv) · [reserve manifest with SHA-256, panel bounds and local file dates](../reserve.csv). Local copy date 17 December 2026 from metadata. Separate retrieval logs and version numbers unavailable. Each complete TIFF checked against the manifest in [preparation](prepare.py). Coordinates of review windows and contextual PNGs in [windows](windows.csv). Derivative hashes in [selection](selection.sha256).

ID | Folio | Original | Overview | Detail | Separate readings
---|---|---|---|---|---''',file=f)
    for n,r in enumerate(rows):
        a=n//2*2+1
        i=r['id']
        print(f"{i} | {r['folio_or_panel']} | [Yale {r['yale_id']}]({r['url']}) · [TIFF](../{r['source']}) | [scan](inputs/{i}.jpg) | [PNG](inputs/{i}.png) | [v{a}](notes/v{a}.md) · [v{a+1}](notes/v{a+1}.md)",file=f)

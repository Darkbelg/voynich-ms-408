"""Generate offline links for this comparison from the existing Beinecke source register."""
from corpus import *
sources={int(x['order']):x for x in read('../sources.tsv')}
with (root/'photographs.md').open('w') as f:
    print('# Ordinary colour photographs\n\nYale University Library, Beinecke MS 408. The [source register](../sources.tsv) records the local files, URLs, retrieval dates, archive references and SHA-256 digests. Positions in [places.tsv](places.tsv) are in original pixels from the top left. The viewer offers a link to each ink mark. Fractional panel names follow the project inventory.\n',file=f)
    print('| Scan | Yale label | Colour TIFF | Original | Retrieved |\n|---|---|---|---|---|',file=f)
    for n,r in sorted(sources.items()):
        assert (root.parent/r['file']).exists()
        print(f"| {n} | {r['yale_label']} | [Offline](../{r['file']}) | [Yale {r['image_id']}]({r['yale_original_url']}) | {r['retrieved']} |",file=f)
with (root/'projection.sha256').open('w') as f:
    for name in ['book.tsv.tmp','../frequency/projection.tmp']:
        if (root/name).exists():print(hashlib.sha256((root/name).read_bytes()).hexdigest(),name,file=f)

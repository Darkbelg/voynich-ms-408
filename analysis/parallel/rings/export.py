"""Export the nine book views from the original Yale TIFF without resampling."""
import csv
import hashlib
import json
from pathlib import Path
from subprocess import run
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NAMES = ['top-left', 'top-centre', 'top-right', 'middle-left', 'centre', 'middle-right',
         'bottom-left', 'bottom-centre', 'bottom-right']


def main():
    with (ROOT / 'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        source = next(row for row in csv.DictReader(f) if row['order'] == '158')
    original = ROOT / source['file']
    with original.open('rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == source['sha256']
    rectangles = json.loads((HERE.parent / 'pages/157-184.json').read_text())['158']['rings']
    paths = []
    with (HERE / 'regions.tsv').open('w') as f:
        table = csv.writer(f, delimiter='\t', lineterminator='\n')
        table.writerow(['ring', 'file', 'left', 'top', 'right', 'bottom', 'scan', 'source',
                        'institution', 'retrieved', 'original_url', 'original_sha256'])
        for i, (name, box) in enumerate(zip(NAMES, rectangles, strict=True), 1):
            l, t, r, b = box
            path = HERE / f'85v-86r-{i}-{name}.png'
            run(['vips', 'crop', original, path, *map(str, (l, t, r-l, b-t))], check=True)
            table.writerow([i, path.name, *box, 158, source['file'], source['institution'],
                            source['retrieved'], source['yale_original_url'], source['sha256']])
            paths.append(path)
    with ZipFile(HERE / '85v-86r.zip', 'w') as archive:
        for path in [*paths, HERE / 'regions.tsv']:
            archive.write(path, path.name)


if __name__ == '__main__':
    main()

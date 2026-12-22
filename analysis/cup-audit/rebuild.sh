set -eu
cd "$(dirname "$0")"
python3 edit.py
cp results/edits.tsv ../parallel/audit-cups.tsv
(cd ../parallel && python3 build.py && sha256sum --quiet -c ../alternation/design/index-baseline.sha256 && python3 review/make_queue.py && python3 check.py && node lines/audit.cjs)
(cd ../alternation && grep -v 'parallel/book.js' design/before-audit.sha256 > design/current.sha256 && sha256sum ../parallel/book.js ../parallel/audit-cups.tsv >> design/current.sha256)
(cd ../alternation/cups && python3 publish.py)
(cd ../alternation && python3 gallery.py && python3 check.py)
(cd ../readings-g7 && python3 gallery.py)
python3 gallery.py
python3 verify.py --files

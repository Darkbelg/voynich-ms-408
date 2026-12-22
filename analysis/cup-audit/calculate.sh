#!/bin/bash
set -eu
cd "$(dirname "$0")"
sha256sum --quiet -c design/tests.sha256 design/readers.sha256
python3 corpus.py
python3 meanings.py
python3 placement.py
python3 repeats.py
python3 compare.py
python3 extended.py
python3 context_test.py
python3 gaps.py
python3 report.py
python3 check_findings.py --files

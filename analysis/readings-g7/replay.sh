#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design/*.sha256
mkdir -p results
for command in frames compare positions labels reuse neighbours concordance extra detach tail gallery; do
    python3 "$command.py"
done
bash details.sh
awk -F '\t' 'NR>1 {print $8"  "$4}' sources.tsv | sha256sum --quiet -c -
sha256sum --quiet -c reference.sha256

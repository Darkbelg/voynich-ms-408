#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
# Install requirements in your chosen Python 3 environment first.
# Frozen reader CSVs are inputs. Do not re-elicit judgments during a rebuild.
for stage in common windows cards register present score sides leads through ghosts follow reverse page offset diagnostics contrast colour lobes run_of_leaves repeats audit input_record display check_links; do
    python3 "$stage.py"
done
# Separate, incremental previews only. No effect on counts.
python3 update.py

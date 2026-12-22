#!/bin/bash
set -eu
cd -- "$(dirname -- "$0")"
# A running copy of the previous service uses the earlier readings. Leave its open tabs intact.
unit=voynich-dictionary-inventory.service
link="$XDG_RUNTIME_DIR/ms408-inventory-editor.html"
if ! systemctl --user is-active --quiet "$unit"; then
    rm -f -- "$link"
    systemd-run --user --quiet --collect --unit="$unit" --working-directory="$PWD" /usr/bin/python3 "$PWD/editor.py"
fi
for ((i=0; i<300; i++)); do
    if [[ -s "$link" ]]; then
        exec /usr/bin/google-chrome-stable "file://$link"
    fi
    sleep 0.1
done
notify-send 'Voynich Dictionary' 'Could not start the editor. Check the user journal for voynich-dictionary-inventory.service.'
exit 1

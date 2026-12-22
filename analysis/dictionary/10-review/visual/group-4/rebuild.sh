#!/usr/bin/env bash
# Reproduce the contact sheets for the saved location list.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p sheets
work=$(mktemp -d)
cat locations.js tiles.js > "$work/make.js"
cat >> "$work/make.js" <<'JS'
const fs = require('node:fs'), dir = __dirname;
for (const [i, sheet] of sheets.entries()) {
  const names = sheet.members.map(r => {
    const name = dir + '/' + r.n + '.png';
    console.log('../../../../../' + sources[r.scan][1], name, r.left, r.topEdge, r.w, r.h);
    return name;
  });
  fs.writeFileSync(dir+'/group'+i, names.join(' '));
}
JS
node "$work/make.js" > "$work/jobs"
xargs -n6 -P4 vips crop < "$work/jobs"
for group in "$work"/group*; do
  vips arrayjoin "$(cat "$group")" "sheets/${group##*group}.png" --across 10 --halign low --valign low
done
rm -f "$work"/*.png "$work/jobs" "$work/group"* "$work/make.js"
rmdir "$work"

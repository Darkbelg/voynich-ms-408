"""Look up consecutive page locations within a line, keeping saved decisions."""
import argparse
import json
from pathlib import Path


def matches(lines, decisions, pattern):
    """Yield (line, matched forms) without skipping gaps or joining rows."""
    if not pattern:
        return
    for line in lines:
        forms = line['forms']
        groups = [decisions.get(f'ink-{n}', {}).get('label') or proposed
                  for n, _, _, proposed, _ in forms]
        for start in range(len(forms) - len(pattern) + 1):
            end = start + len(pattern)
            if groups[start:end] == pattern:
                yield line, forms[start:end]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('groups', nargs='+', help='Group number or label, e.g. 75 3 13 Marked 87')
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    file = here / 'decisions.json'
    decisions = json.loads(file.read_text())['decisions'] if file.exists() else {}
    lines = (json.loads(p.read_text()) for p in sorted((here/'pages').glob('*.json')))
    pattern = [f'Group {g}' if g.isdecimal() else g for g in args.groups]
    for line, forms in matches(lines, decisions, pattern):
        print(f"Scan {line['scan']}  line {line['line']}  {forms[0][0]}–{forms[-1][0]}")

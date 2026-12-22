"""Refresh only the ranked lists in the hand-written section notes."""
import argparse
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGISTER = HERE.parents[1] / 'HYPOTHESES.md'
BLOCK = re.compile(r'^<!-- ranks ([A-Z0-9 ]+) -->\n(?:^- \[\*\*.*?\]\(\.\./\.\./HYPOTHESES\.md#L\d+\).*\n)*', re.M)
RANKS = ('Ruled out', 'Improbable', 'Possible', 'Plausible', 'Probable',
         'Highly probable', 'Established')
RANK_VALUES = {f'{n} · {name}': n for n, name in enumerate(RANKS)}
STATUSES = {'Untested', 'Inconclusive', 'Tested', 'Withdrawn'}


def read_claims():
    claims = {}
    previous = len(RANKS) - 1
    lines = REGISTER.read_text().splitlines()
    start = lines.index('## Ranked assumptions')
    stop = lines.index('## Keeping the list current', start)
    header = next(i for i in range(start, stop) if lines[i].startswith('| Rank | ID | Status |'))
    for line, row in enumerate(lines[header + 2:stop], header + 3):
        if not row.strip():
            continue
        rank, key, status, claim, evidence = (cell.strip() for cell in row.strip('|').split('|'))
        if rank not in RANK_VALUES or status not in STATUSES:
            raise ValueError(f'Check rank or status at line {line}')
        if not re.fullmatch(r'[A-Z]+[0-9]+', key) or not claim or not evidence:
            raise ValueError(f'Check claim and evidence at line {line}')
        if key in claims or RANK_VALUES[rank] > previous:
            raise ValueError(f'Check rank order or duplicate ID at line {line}')
        previous = RANK_VALUES[rank]
        claims[key] = (previous, f'- [**{rank} · {key}**](../../HYPOTHESES.md#L{line}) *{status}.* {claim}\n')
    if not claims:
        raise ValueError('No ranked assumptions found')
    return claims


def refresh(check):
    claims = read_claims()

    def render(match):
        keys = match[1].split()
        if not keys or len(set(keys)) != len(keys) or not claims.keys() >= set(keys):
            raise ValueError(f'Check missing, duplicate or unknown IDs in {keys}')
        ordered = sorted(keys, key=lambda key: -claims[key][0])
        return match[0].splitlines()[0] + '\n' + ''.join(claims[key][1] for key in ordered)

    stale = []
    for path in sorted(HERE.glob('*.md')):
        if path.name == 'README.md':
            continue
        text = path.read_text()
        questions = text.split('\n## ')[1:]
        if not questions or any(len(BLOCK.findall(q)) != 1 for q in questions):
            raise ValueError(f'Expected one ranked list per question in {path.name}')
        updated = BLOCK.sub(render, text)
        if updated != text:
            stale.append(path.name)
            if not check:
                path.write_text(updated)
    if stale and check:
        raise SystemExit('Refresh ' + ', '.join(stale))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    refresh(parser.parse_args().check)

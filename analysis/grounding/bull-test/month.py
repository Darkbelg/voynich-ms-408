"""f67r. Test a calendar by the paint first. Inspect candidate main-script locations separately."""
from collections import defaultdict
from pathlib import Path
import subprocess

# Clockwise from the red face just left of noon, using positions 1 through 12.
paint = 'ROROORRORORO'
days = (31, None, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
scores = []
for jan in range(12):
    for step in (1, -1):
        for long in 'RO':
            errors = [i+1 for i, d in enumerate(days) if d and
                      (paint[(jan+step*i) % 12] == long) != (d == 31)]
            scores.append((len(errors), jan+1, step, long, (jan+4*step) % 12+1, errors))
print('errors, Jan, step, 31-day colour, May, disagreeing months')
for score in sorted(scores):
    if score[0] == min(scores)[0]:
        print(*score)

# Use the book to locate ink, retaining uncertainty. Treat each radial entry
# and each immediately inward face inscription as a separate unit of layout.
base = Path(__file__).resolve().parents[1]
parts = defaultdict(list)
for row in subprocess.check_output(['node', base/'display.cjs', '121'], text=True).splitlines():
    m = row.split('\t')
    parts[int(m[1])].append(m[5] if m[6] == m[11] == '0' else '?')
A, B = '▲■✦▼▼▷', '▲■◆▲◈'
for label, sectors in [('left', range(51,63)), ('right', (85,89,93,97,101,105,109,113,118,123,127,131))]:
    for pos, s in enumerate(sectors, 1):
        runs = [''.join(ms) for k, ms in parts.items() if k//100 == 121000+s]
        assert runs
        joined = ''.join(runs)
        matches = [t for t in (A, B, A+B) if t in joined or t in joined[::-1]]
        print(label, pos, s, ' '.join(runs), len(joined), matches)

"""python3 check_answers.py SET FILE n1 n2 ...  checks an answer file for a question set: columns n, answer, sure, note"""
import csv, sys
name, f, want = sys.argv[1], sys.argv[2], sys.argv[3:]; R = list(csv.DictReader(open(f), delimiter='\t', quoting=csv.QUOTE_NONE)); err = []
if not R or list(R[0]) != ['n', 'answer', 'sure', 'note']: err.append('header must be: n answer sure note, separated by tabs')
else:
    ids = [r['n'] for r in R]; err += [f'missing {x}' for x in want if x not in ids] + [f'not asked or double: {x}' for x in ids if x not in want or ids.count(x) > 1]
    for r in R:
        if None in r or None in r.values(): err.append(r['n'] + ': wrong number of columns'); continue
        if not r['answer'].strip(): err.append(r['n'] + ': answer is empty')
        if r['sure'] not in ('clear', 'doubtful'): err.append(r['n'] + ': sure must be clear or doubtful')
print('\n'.join(err[:40]) if err else f'OK {len(R)} rows')

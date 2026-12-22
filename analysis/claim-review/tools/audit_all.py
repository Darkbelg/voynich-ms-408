"""Which project files did each blind reader touch besides its own? python3 audit_all.py WORKFLOW_DIR...   Reads tool calls in the saved transcripts."""
import json, re, sys, glob, os
from audit import first
ALLOW = ('design/GQ.md', 'design/EXTRA.md', 'design/TRIAL.md', 'design/TRIAL-things.md', 'design/VQ.md', 'design/ANSWER.md')
BAD = ('PLANTS.md', 'HYPOTHESES', 'claims.tsv', 'deck.tsv', '-key.tsv', 'lineups-', 'pairs-', 'necessary', 'profiles/', 'results/', 'questions/objects-final', 'final.tsv', 'journal', 'plants.tsv', 'voynich.tsv', 'BRIEF', 'PLAN', 'AMEND', 'LOCK', 'GOAL')
def calls(f):
    for l in open(f):
        if '"tool_use"' not in l: continue
        c = json.loads(l).get('message', {}).get('content')
        for x in c if isinstance(c, list) else []:
            if isinstance(x, dict) and x.get('type') == 'tool_use' and x['name'] not in ('StructuredOutput',): yield x['name'], json.dumps(x['input'])
if __name__ == '__main__':
    for W in sys.argv[1:]:
        n = bad = 0; print('==', os.path.basename(W))
        for f in sorted(glob.glob(os.path.join(W, 'agent-*.jsonl'))):
            p = first(f); own = re.findall(r'readers/[\w/-]+\.tsv', p); n += 1; hits = []; imgs = 0
            for t, s in calls(f):
                imgs += t == 'Read' and '.jpg' in s; q = s
                for a in ALLOW: q = q.replace(a, '')
                for b in BAD:
                    if b in q: hits.append(b + ' :: ' + s[:220])
                for r in re.findall(r'readers/[\w/*-]+(?:\.tsv)?', q):
                    if not any(r.startswith(o[:-4]) or o.startswith(r) for o in own): hits.append('other readers :: ' + s[:220])
                if re.search(r'\b(ls|find|grep|cat)\b[^"]*(design|readers)', q) and not any(o in q for o in own): hits.append('listing :: ' + s[:220])
            if hits: bad += 1; print(own[:2], 'images', imgs, '|', ' ## '.join(dict.fromkeys(hits))[:700])
        print('agents', n, 'with something to look at', bad)

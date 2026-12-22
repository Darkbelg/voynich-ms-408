"""Which files did each reader open? python3 audit.py WORKFLOW_DIR  Reads the saved transcripts, lists every path outside the allowed set."""
import json, re, sys, glob, os
from collections import defaultdict
W = sys.argv[1]; lab = {}
for l in open(os.path.join(W, 'journal.jsonl')):
    d = json.loads(l)
    if d.get('agentId') and d.get('label'): lab[d['agentId']] = d['label']
def calls(f):
    for l in open(f):
        try: d = json.loads(l)
        except Exception: continue
        c = d.get('message', {}).get('content')
        if isinstance(c, list):
            for x in c:
                if isinstance(x, dict) and x.get('type') == 'tool_use': yield x['name'], x['input']
def first(f):
    for l in open(f):
        d = json.loads(l); c = d.get('message', {}).get('content')
        if d.get('type') == 'user': return c if isinstance(c, str) else ' '.join(x.get('text', '') for x in c if isinstance(x, dict))
    return ''
if __name__ == '__main__':
    for f in sorted(glob.glob(os.path.join(W, 'agent-*.jsonl'))):
        p = first(f); m = re.search(r'readers/deck/([ab]-\d+)\.tsv', p); m2 = re.search(r'design/masks/(\d+)\.tsv', p); who = m.group(1) if m and 'You describe' in p else ('mask-' + m2.group(1) if m2 else os.path.basename(f)[:14])
        if not who.startswith(('a-', 'b-')): continue
        mine = set(re.findall(r'packets/deck/(R\d+)\.jpg', p)); bad = []
        for n, i in calls(f):
            s = json.dumps(i)
            for x in re.findall(r'readers/deck/([ab]-[\d*]+|\*|[ab]-?\*)', s):
                if x != who: bad.append('other reader file: ' + s[:160])
            for x in re.findall(r'packets/deck/(R\d+)', s):
                if x not in mine: bad.append('not my picture ' + x)
            for x in ('deck.tsv', 'design/masks', 'PLANTS.md', 'plants.tsv', 'deckwork/R', 'claims.tsv', 'readers/deck"', 'readers/deck/ ', 'journal', '.claude/projects'):
                if x in s: bad.append(x + ' :: ' + s[:200])
        print(who, 'tools', sum(1 for _ in calls(f)), 'images read', sum(1 for n, i in calls(f) if n == 'Read' and str(i.get('file_path', '')).endswith('.jpg')), 'of', len(mine), '| PROBLEM ' + ' ## '.join(dict.fromkeys(bad))[:600] if bad else '| clean')

"""Did a judge open the other judge's file, and did a judge or attacker write outside this folder?
python3 tools/audit_judges.py WORKFLOW_DIR...   Reads tool calls in the saved transcripts."""
import json, re, sys, glob, os
from audit_all import calls
from audit import first
ROOT = './'; HERE = ROOT + 'analysis/claim-review/'
for W in sys.argv[1:]:
    n = other = out = 0; print('==', os.path.basename(W.rstrip('/')))
    for f in sorted(glob.glob(os.path.join(W, 'agent-*.jsonl'))):
        n += 1; p = first(f); own = set(re.findall(r'(?:judges|challenges)/[\w-]+\.tsv', p)); seen = []; wrote = []
        for t, s in calls(f):
            for r in set(re.findall(r'(?:judges|challenges)/[\w*-]+(?:\.tsv)?', s)):
                if r not in own and not any(o.startswith(r) and r.endswith(('a', 'b')) is False and r == o[:-4] for o in own): seen.append(r + ' :: ' + s[:260])
            for m in re.finditer(r'\b(?:cat|grep|head|tail|sed|awk)\b[^"|;&]*?\s(?:\S*/)?(?:judges|challenges)/?(?=[\s*]|\\n|"|$)', s): seen.append('folder read :: ' + m[0][:200])
            if t in ('Write', 'Edit', 'NotebookEdit'):
                q = json.loads(s).get('file_path', '')
                if not q.startswith((HERE, '/tmp/claude-1000/')): wrote.append(q)
            for q in re.findall(r"(?<![<\d&])>{1,2}\s*'?(/[^\s\"';|&)\\]+)", s):
                if not q.startswith((HERE, '/dev/', '/tmp/claude-1000/')) and re.match(r'/(?:home|tmp|etc|var|usr|opt|mnt)/', q): wrote.append(q)
        if seen: other += 1; print(sorted(own), 'touches', ' ## '.join(dict.fromkeys(seen))[:900])
        if wrote: out += 1; print(sorted(own), 'writes', sorted(set(wrote))[:8])
    print('agents', n, '| other judge or attacker', other, '| writes elsewhere', out)

"""One offline delivery check. Verify local targets and the catalogue search using Node with mock elements."""
import csv, json, re, subprocess
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote,urlsplit
from collections import Counter
import hashlib
root=Path(__file__).resolve().parent
def check_link(base,link):
    url=urlsplit(link.strip('<>'))
    if url.scheme:return
    file=base/unquote(url.path)
    if not file.exists():raise FileNotFoundError(file)
class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.entries=[]
        self.in_entry=False
        self.links=0
    def handle_starttag(self,k,attrs):
        a=dict(attrs)
        if k=='details':
            self.entries.append({'id':a['id'],'dataset':{'section':a['data-section']},'textContent':''})
            self.in_entry=True
        if k=='a':
            check_link(root,a['href'])
            self.links+=1
    def handle_data(self,t):
        if self.in_entry:self.entries[-1]['textContent']+=t+' '
    def handle_endtag(self,k):
        if k=='details':self.in_entry=False
doc=(root/'inventory.html').read_text()
a=Audit()
a.feed(doc)
assert len(a.entries)==len(set(r['id'] for r in a.entries))
print('Catalogue entries',Counter(r['dataset']['section'] for r in a.entries),'links',a.links)
js=doc.split('<script>')[1].split('</script>')[0]
test="""
const assert=require('node:assert/strict');
const entries=JSON.parse(require('node:fs').readFileSync(0,'utf8'));
const ui={};
const document={querySelectorAll:()=>entries,querySelector:k=>ui[k]??={value:'',addEventListener(){}}};
"""+js+"""
const visible=()=>entries.filter(e=>!e.hidden);
assert.equal(visible().length,entries.filter(e=>e.dataset.section!='references').length);
q.value='f99v';filter();assert(visible().length>0);
sel.value='03-plants';filter();assert(visible().length>0&&visible().every(e=>e.dataset.section==='03-plants'&&e.textContent.toLowerCase().includes('f99v')));
sel.value='references';q.value='';filter();assert.equal(visible().length,733);
sel.value='all';filter();assert.equal(entries.length,visible().length);
q.value='unfindable123xyz';filter();assert.equal(visible().length,0);
"""
subprocess.run(['node','-e',test],input=json.dumps(a.entries),text=True,check=True)
print('Filter logic OK')
for f in ['README.md','references/README.md','reassign.md','local.md','experiments.md']:
    path=root/f
    for target in re.findall(r'\]\(([^)]+)\)',path.read_text()):
        check_link(path.parent,target)
    print(f,'links OK')
for f in ['sources.csv','references/sources.csv']:
    path=root/f
    rows=list(csv.reader(path.open()))[1:]
    for row in rows:
        assert hashlib.sha256((path.parent/row[0]).read_bytes()).hexdigest()==row[-1],row[0]
    print(f,len(rows),'digests verified')
groups=json.loads((root/'assignments.json').read_text())
assert len(groups)==6 and sum(g['planned_subagents'] for g in groups)==58
for g in groups:
    base=root/g['team']
    assert (base/'report.md').is_file() and (base/'roles.md').is_file()
    assert any(o['id']=='reasoningEffort' and o['value']=='high' for o in g['launch']['modelSelection']['options'])
print('Six High-effort assignments and six sets of reports and role records present.')
